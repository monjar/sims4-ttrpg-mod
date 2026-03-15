"""Pie-menu TTRPG interactions — added via monkey-patching super_affordances().

Instead of trying to modify the class-level tuning (which uses unresolved
functools.partial descriptors), we wrap the *instance method*
GameObject.super_affordances() to yield our custom interactions alongside
the originals. Each interaction's _test() filters at runtime so they only
show on dining tables.
"""

from .debug_log import log, log_exc
from .enums import SessionTone
from . import session as session_module

log('interactions.py: module loading')


# ── Dining-table detection (runtime, on actual game objects) ──────────

_dining_tag_ids = None


def _build_dining_tag_set():
    """Find Tag enum members with 'dining' in the name. Cached."""
    global _dining_tag_ids
    if _dining_tag_ids is not None:
        return _dining_tag_ids

    _dining_tag_ids = set()
    try:
        from tag import Tag
        for member in Tag:
            name = getattr(member, 'name', '')
            if name and 'dining' in name.lower():
                _dining_tag_ids.add(member)
                log('  dining tag: {} = {}'.format(name, int(member)))
    except Exception:
        log_exc('_build_dining_tag_set (Tag enum)')

    log('Found {} dining-related tag IDs'.format(len(_dining_tag_ids)))
    return _dining_tag_ids


def _target_is_dining_table(target):
    """Check at runtime whether a clicked object is a dining table."""
    if target is None:
        return False

    # Strategy 1: build/buy tags
    dining_tags = _build_dining_tag_set()
    if dining_tags:
        try:
            obj_tags = set()
            if hasattr(target, 'get_tags'):
                obj_tags = target.get_tags()
            elif hasattr(target, 'definition'):
                obj_tags = set(getattr(target.definition, 'build_buy_tags', ()))
            if obj_tags & dining_tags:
                return True
        except Exception:
            pass

    # Strategy 2: check definition/class name
    try:
        for name_source in (
            getattr(target, 'definition', None),
            target,
        ):
            if name_source is not None:
                name = getattr(name_source, '__name__', '') or ''
                if not name:
                    name = type(name_source).__name__
                lower = name.lower()
                if 'dining' in lower and 'table' in lower:
                    return True
                if 'diningtable' in lower:
                    return True
    except Exception:
        pass

    return False


# ── Interaction classes (one per tone) ────────────────────────────────
_interaction_classes = None


def _get_interaction_classes():
    """Build the interaction classes on first use (after game is loaded)."""
    global _interaction_classes
    if _interaction_classes is not None:
        return _interaction_classes

    try:
        from event_testing.results import TestResult
        from interactions.base.super_interaction import SuperInteraction
        from interactions.constraints import Circle
        from interactions.context import InteractionContext, QueueInsertStrategy
        from interactions.priority import Priority
        from sims4.collections import frozendict
        from sims4.localization import LocalizationHelperTuning
        from sims4.utils import flexmethod
        import alarms
        import clock
        import element_utils

        SESSION_DURATION_HOURS = 2

        class _JoinTTRPGAtTable(SuperInteraction):
            """Pushed onto other sims to make them walk to the table and idle."""
            INSTANCE_SUBCLASSES_ONLY = False
            guid64 = 0x74747270674A6F69  # ttrpgJoi
            _constraints = frozendict()

            @flexmethod
            def _constraint_gen(cls, inst, sim, target, **kwargs):
                t = target if target is not None else (inst.target if inst is not None else None)
                if t is not None and hasattr(t, 'position') and hasattr(t, 'routing_surface'):
                    yield Circle(t.position, 2.0, t.routing_surface)

            @classmethod
            def _test(cls, target, context, **kwargs):
                return TestResult.TRUE

            @classmethod
            def get_name(cls, *args, **kwargs):
                return LocalizationHelperTuning.get_raw_text('Join TTRPG Session')

            def _run_interaction_gen(self, timeline):
                # Just idle at the table until cancelled by the lead interaction
                self._ttrpg_sleep = element_utils.soft_sleep_forever()
                yield from element_utils.run_child(timeline, self._ttrpg_sleep)
                return True

        class _PlayTTRPGBase(SuperInteraction):
            """Base class for all TTRPG session interactions.

            Sim routes to the dining table (Circle constraint), idles
            for SESSION_DURATION_HOURS, then the session resolves.
            Other household sims are pushed to join at the table.
            """
            INSTANCE_SUBCLASSES_ONLY = False
            TTRPG_TONE = None
            _constraints = frozendict()

            @flexmethod
            def _constraint_gen(cls, inst, sim, target, **kwargs):
                t = target if target is not None else (inst.target if inst is not None else None)
                if t is not None and hasattr(t, 'position') and hasattr(t, 'routing_surface'):
                    yield Circle(t.position, 2.0, t.routing_surface)

            @classmethod
            def _test(cls, target, context, **kwargs):
                if _target_is_dining_table(target):
                    return TestResult.TRUE
                return TestResult(False, 'Not a dining table')

            def _push_other_sims(self):
                """Push all other household sims on the lot to come to the table."""
                try:
                    from .session import get_household_sims_on_lot
                    participants = get_household_sims_on_lot()
                    target = self.target
                    for sim_info in participants:
                        if sim_info is self.sim.sim_info:
                            continue
                        sim = sim_info.get_sim_instance()
                        if sim is None:
                            continue
                        context = InteractionContext(
                            sim,
                            InteractionContext.SOURCE_SCRIPT,
                            Priority.High,
                            insert_strategy=QueueInsertStrategy.NEXT
                        )
                        result = sim.push_super_affordance(
                            _JoinTTRPGAtTable, target, context
                        )
                        if result:
                            # Track so we can cancel them later
                            self._ttrpg_join_interactions.append(result.interaction)
                            log('Pushed join on {}'.format(sim_info.first_name))
                        else:
                            log('Failed to push join on {}'.format(sim_info.first_name))
                except Exception:
                    log_exc('_push_other_sims')

            def _run_interaction_gen(self, timeline):
                try:
                    from .notifications import show_notification
                    from .session import get_household_sims_on_lot, get_sim_name

                    tone = self.TTRPG_TONE
                    sim_info = self.sim.sim_info
                    participants = get_household_sims_on_lot()

                    if len(participants) < 2:
                        show_notification(
                            'Not Enough Players',
                            'You need at least 2 Sims on the lot to play!'
                        )
                        return True

                    self._ttrpg_join_interactions = []
                    self._push_other_sims()

                    player_names = ', '.join(get_sim_name(s) for s in participants)
                    from .enums import TONE_NAMES
                    show_notification(
                        'TTRPG Session Starting!',
                        'Tone: {}\\nPlayers: {}\\n\\nThe session will last a couple of hours...'.format(
                            TONE_NAMES.get(tone, '???'), player_names
                        )
                    )
                    log('Session started: tone={}, participants={}'.format(
                        tone.name, len(participants)))

                    # Create sleep element and store it so the alarm can wake us
                    self._ttrpg_sleep = element_utils.soft_sleep_forever()

                    # Schedule session completion
                    self._ttrpg_alarm = alarms.add_alarm(
                        self, clock.interval_in_sim_hours(SESSION_DURATION_HOURS),
                        lambda _: self._finish_ttrpg_session()
                    )
                    log('Alarm set for {} sim-hours'.format(SESSION_DURATION_HOURS))

                    # Keep the sim busy until alarm wakes us via trigger_soft_stop
                    yield from element_utils.run_child(timeline, self._ttrpg_sleep)
                except Exception:
                    log_exc('{}._run_interaction_gen'.format(type(self).__name__))
                return True

            def _finish_ttrpg_session(self):
                """Called by the alarm when session time is up."""
                try:
                    tone = self.TTRPG_TONE
                    sim_info = self.sim.sim_info
                    session_module.run_session(sim_info, tone)
                    log('Session completed: tone={}'.format(tone.name))
                except Exception:
                    log_exc('_finish_ttrpg_session')
                # Cancel the join interactions on other sims
                try:
                    from interactions.interaction_finisher import FinishingType
                    for join_si in getattr(self, '_ttrpg_join_interactions', []):
                        try:
                            join_si.cancel(FinishingType.NATURAL, 'TTRPG session ended')
                        except Exception:
                            pass
                except Exception:
                    log_exc('_finish cancel joins')
                # Wake up the sleep element so this interaction can finish
                try:
                    sleep = getattr(self, '_ttrpg_sleep', None)
                    if sleep is not None:
                        sleep.trigger_soft_stop()
                except Exception:
                    log_exc('_finish_ttrpg_session trigger_soft_stop')

            def on_removed_from_queue(self):
                """Clean up alarm if interaction is cancelled early."""
                try:
                    alarm = getattr(self, '_ttrpg_alarm', None)
                    if alarm is not None:
                        alarms.cancel_alarm(alarm)
                        self._ttrpg_alarm = None
                except Exception:
                    log_exc('on_removed_from_queue alarm cleanup')
                return super().on_removed_from_queue()

        class PlayTTRPGHeroic(_PlayTTRPGBase):
            guid64 = 0x747270674865726F  # ttrpgHero
            TTRPG_TONE = SessionTone.HEROIC

            @classmethod
            def get_name(cls, *args, **kwargs):
                return LocalizationHelperTuning.get_raw_text('Play TTRPG - Heroic')

        class PlayTTRPGChaotic(_PlayTTRPGBase):
            guid64 = 0x7472706743686F73  # ttrpgChos
            TTRPG_TONE = SessionTone.CHAOTIC

            @classmethod
            def get_name(cls, *args, **kwargs):
                return LocalizationHelperTuning.get_raw_text('Play TTRPG - Chaotic')

        class PlayTTRPGHorror(_PlayTTRPGBase):
            guid64 = 0x7474727067487272  # ttrpgHrr
            TTRPG_TONE = SessionTone.HORROR

            @classmethod
            def get_name(cls, *args, **kwargs):
                return LocalizationHelperTuning.get_raw_text('Play TTRPG - Horror')

        _interaction_classes = (PlayTTRPGHeroic, PlayTTRPGChaotic, PlayTTRPGHorror)
        log('Interaction classes created successfully')
    except Exception:
        log_exc('_get_interaction_classes')
        _interaction_classes = ()

    return _interaction_classes


# ── Injection: wrap super_affordances() on the live object class ──────

_patched = False


def _patch_super_affordances():
    """Monkey-patch GameObject.super_affordances to include our interactions."""
    global _patched
    if _patched:
        return True

    interactions = _get_interaction_classes()
    if not interactions:
        log('_patch_super_affordances: no interaction classes')
        return False

    try:
        from objects.game_object import GameObject
    except Exception:
        log_exc('_patch_super_affordances: import GameObject')
        return False

    # Find the original super_affordances method
    original = None
    for cls in GameObject.__mro__:
        if 'super_affordances' in cls.__dict__:
            original = cls.__dict__['super_affordances']
            log('Found super_affordances on {}'.format(cls.__name__))
            break

    if original is None:
        log('WARNING: super_affordances not found on any base class, '
            'trying getattr on GameObject')
        original = getattr(GameObject, 'super_affordances', None)

    if original is None:
        log('ERROR: Cannot find super_affordances on GameObject at all')
        return False

    log('Original super_affordances: type={}'.format(type(original).__name__))

    # For flexmethod/descriptor: use __get__ to bind to instance, then call.
    # Return a tuple (not a generator) so the game can do membership tests, etc.
    _owner_cls = None
    for cls in GameObject.__mro__:
        if 'super_affordances' in cls.__dict__:
            _owner_cls = cls
            break

    def _hooked_super_affordances(self, *args, **kwargs):
        try:
            # Bind the descriptor properly via __get__
            if hasattr(original, '__get__'):
                bound = original.__get__(self, type(self))
                result = bound(*args, **kwargs)
            elif callable(original):
                result = original(self, *args, **kwargs)
            else:
                result = original
            # Build a tuple: original affordances + ours
            orig_tuple = tuple(result) if hasattr(result, '__iter__') else ()
            return orig_tuple + tuple(interactions)
        except Exception:
            log_exc('_hooked_super_affordances')
            return tuple(interactions)

    # Patch it on the class where we found the original
    for cls in GameObject.__mro__:
        if 'super_affordances' in cls.__dict__:
            cls.super_affordances = _hooked_super_affordances
            log('Patched super_affordances on {}'.format(cls.__name__))
            break
    else:
        # Fallback: patch on GameObject directly
        GameObject.super_affordances = _hooked_super_affordances
        log('Patched super_affordances on GameObject (fallback)')

    _patched = True
    _build_dining_tag_set()
    return True


def force_inject():
    """Force re-patch (for ttrpg.inject command)."""
    global _patched
    _patched = False
    if _patch_super_affordances():
        return 1
    return 0


# ── Automatic hook: patch after each zone load ────────────────────────

def _install_zone_hook():
    """Wrap Zone.on_loading_screen_animation_finished to auto-patch."""
    try:
        from zone import Zone

        _original = Zone.on_loading_screen_animation_finished

        def _hooked(zone_self, *args, **kwargs):
            try:
                result = _original(zone_self, *args, **kwargs)
            except Exception:
                log_exc('Zone.on_loading_screen_animation_finished original')
                raise
            try:
                if not _patched:
                    log('Zone loaded — patching super_affordances')
                    _patch_super_affordances()
            except Exception:
                log_exc('auto-patch in zone hook')
            return result

        Zone.on_loading_screen_animation_finished = _hooked
        log('Hook installed: Zone.on_loading_screen_animation_finished')
    except Exception:
        log_exc('_install_zone_hook')
        log('WARNING: Auto-patch not available. Use ttrpg.inject manually.')


_install_zone_hook()
log('interactions.py: module loaded')
