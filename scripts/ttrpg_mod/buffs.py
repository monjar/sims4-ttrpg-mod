"""Real moodlet/buff application using the game's buff system.

Discovers mood-appropriate buffs at runtime from the game's instance manager
and applies them to sims with timed removal via alarms.
"""

from .debug_log import log, log_exc
from .enums import MoodletType, MOODLET_MOODS

# Maps MoodletType → game buff class (populated on first use)
_buff_cache = None

# Duration in sim-hours for each moodlet
MOODLET_DURATIONS = {
    MoodletType.EPIC_VICTORY: 4,
    MoodletType.NATURAL_20: 3,
    MoodletType.CRITICAL_FAILURE: 2,
    MoodletType.DEEPLY_IMMERSED: 4,
    MoodletType.RULES_ARGUMENT: 2,
    MoodletType.SOCIALLY_DRAINED: 3,
    MoodletType.IN_CHARACTER: 3,
    MoodletType.PROUD_GAME_MASTER: 4,
}


def _build_buff_cache():
    """Discover game buffs for each moodlet's target mood.

    Looks up the BUFF instance manager, finds buffs matching each mood,
    and picks the best candidate (non-commodity, visible, moderate weight).
    """
    global _buff_cache
    if _buff_cache is not None:
        return _buff_cache

    _buff_cache = {}

    try:
        import services
        import sims4.resources

        mood_mgr = services.get_instance_manager(sims4.resources.Types.MOOD)
        buff_mgr = services.get_instance_manager(sims4.resources.Types.BUFF)

        if mood_mgr is None or buff_mgr is None:
            log('_build_buff_cache: managers not available yet')
            _buff_cache = None
            return {}

        # Build mood name → mood object mapping
        # Prefer human moods (no horse/dog/cat prefix)
        mood_map = {}
        for mood in mood_mgr.get_ordered_types():
            name = getattr(mood, '__name__', '').lower()
            for keyword in ('happy', 'sad', 'angry', 'confident', 'focused',
                            'inspired', 'energized', 'embarrassed', 'playful',
                            'tense', 'bored', 'uncomfortable'):
                if keyword in name:
                    is_animal = any(a in name for a in ('horse', 'dog', 'cat', 'pet'))
                    if keyword.capitalize() not in mood_map or not is_animal:
                        mood_map[keyword.capitalize()] = mood
                    break
        log('Mood map: {}'.format(
            {k: v.__name__ for k, v in mood_map.items()}))

        # Words that indicate non-human or overly specific buffs
        _BUFF_EXCLUDE = ('horse', 'dog', 'cat', 'pet', 'mechanical',
                         'suit', 'helmet', 'animal', 'puppy', 'kitten',
                         'foal', 'hamster', 'rabbit')

        # For each moodlet, find a matching buff
        for moodlet_type, mood_name in MOODLET_MOODS.items():
            mood_obj = mood_map.get(mood_name)
            if mood_obj is None:
                log('  No mood found for {}'.format(mood_name))
                continue

            # Find buffs for this mood — prefer non-commodity, visible, human
            best = None
            for buff in buff_mgr.get_ordered_types():
                buff_mood = getattr(buff, 'mood_type', None)
                if buff_mood is not mood_obj:
                    continue
                is_visible = getattr(buff, 'visible', False)
                has_commodity = getattr(buff, 'commodity', None) is not None
                if not is_visible:
                    continue
                buff_name = getattr(buff, '__name__', '').lower()
                if any(ex in buff_name for ex in _BUFF_EXCLUDE):
                    continue
                # Prefer non-commodity buffs (easier to add/remove cleanly)
                if not has_commodity:
                    best = buff
                    break
                if best is None:
                    best = buff

            if best is not None:
                _buff_cache[moodlet_type] = best
                log('  {} → {} (guid64={})'.format(
                    moodlet_type.name, best.__name__,
                    getattr(best, 'guid64', '?')))
            else:
                log('  {} → no buff found for mood {}'.format(
                    moodlet_type.name, mood_name))

    except Exception:
        log_exc('_build_buff_cache')
        _buff_cache = None
        return {}

    log('Buff cache: {}/{} moodlets mapped'.format(
        len(_buff_cache), len(MOODLET_MOODS)))
    return _buff_cache


def apply_moodlet(sim_info, moodlet_type):
    """Apply a real game buff for the given moodlet to a sim.

    Returns True if buff was applied, False otherwise.
    """
    cache = _build_buff_cache()
    if not cache:
        log('apply_moodlet: buff cache empty')
        return False

    buff_type = cache.get(moodlet_type)
    if buff_type is None:
        log('apply_moodlet: no buff for {}'.format(moodlet_type.name))
        return False

    try:
        # We need the instanced Sim object — buff methods live on the
        # BuffComponent, not on SimInfo directly.
        sim = sim_info.get_sim_instance()
        if sim is None:
            log('apply_moodlet: sim not instanced for {}'.format(
                sim_info.first_name))
            return False

        # Try debug_add_buff_by_type (handles commodity-based buffs)
        if hasattr(sim, 'debug_add_buff_by_type'):
            result = sim.debug_add_buff_by_type(buff_type)
            if result:
                _schedule_removal(sim, buff_type, moodlet_type)
                log('Applied buff {} to {} via debug_add'.format(
                    buff_type.__name__, sim_info.first_name))
                return True

        # Fallback to add_buff on the Sim
        if hasattr(sim, 'add_buff'):
            handle = sim.add_buff(buff_type)
            if handle is not None:
                _schedule_removal_by_handle(sim, handle, moodlet_type)
                log('Applied buff {} to {} via add_buff'.format(
                    buff_type.__name__, sim_info.first_name))
                return True

        log('apply_moodlet: failed to add {} to {}'.format(
            buff_type.__name__, sim_info.first_name))
        return False

    except Exception:
        log_exc('apply_moodlet {} on {}'.format(
            moodlet_type.name, sim_info.first_name))
        return False


def _schedule_removal(sim, buff_type, moodlet_type):
    """Schedule buff removal after the moodlet's duration."""
    hours = MOODLET_DURATIONS.get(moodlet_type, 3)
    try:
        import alarms
        import clock

        time_span = clock.interval_in_sim_hours(hours)
        alarms.add_alarm(
            sim, time_span,
            lambda _: _remove_buff_safe(sim, buff_type),
        )
    except Exception:
        log_exc('_schedule_removal')


def _schedule_removal_by_handle(sim, handle, moodlet_type):
    """Schedule buff removal by handle after the moodlet's duration."""
    hours = MOODLET_DURATIONS.get(moodlet_type, 3)
    try:
        import alarms
        import clock

        time_span = clock.interval_in_sim_hours(hours)
        alarms.add_alarm(
            sim, time_span,
            lambda _: _remove_handle_safe(sim, handle),
        )
    except Exception:
        log_exc('_schedule_removal_by_handle')


def _remove_buff_safe(sim, buff_type):
    """Safely remove a buff by type."""
    try:
        if hasattr(sim, 'remove_buff_by_type'):
            sim.remove_buff_by_type(buff_type)
        elif hasattr(sim, 'Buffs') and hasattr(sim.Buffs, 'remove_buff_by_type'):
            sim.Buffs.remove_buff_by_type(buff_type)
    except Exception:
        log_exc('_remove_buff_safe')


def _remove_handle_safe(sim, handle):
    """Safely remove a buff by handle ID."""
    try:
        sim.remove_buff(handle)
    except Exception:
        log_exc('_remove_handle_safe')
