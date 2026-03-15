"""Session orchestration — runs a TTRPG session with real household Sims."""

import random

from .enums import SessionTone, TONE_NAMES, OUTCOME_NAMES, MOODLET_NAMES, MOODLET_MOODS
from .outcomes import calculate_outcome, get_moodlets_for_outcome
from .campaign import add_progress, get_progress
from .notifications import show_notification, show_session_results
from .buffs import apply_moodlet
from .debug_log import log, log_exc


def get_household_sims_on_lot():
    """Get all household Sims currently on the active lot."""
    import services
    household = services.active_household()
    if household is None:
        return []

    sims_on_lot = []
    for sim_info in household.sim_info_gen():
        if sim_info.is_instanced(allow_hidden_flags=0):
            sims_on_lot.append(sim_info)
    return sims_on_lot


def get_sim_name(sim_info):
    """Get a Sim's display name."""
    first = sim_info.first_name or ''
    last = sim_info.last_name or ''
    return '{} {}'.format(first, last).strip() or 'Unknown Sim'


def choose_dm(sim_info_list):
    """Randomly select a Game Master from the participants."""
    return random.choice(sim_info_list)


def run_session(initiating_sim_info, tone):
    """
    Run a full TTRPG session using actual household Sims on the lot.

    Args:
        initiating_sim_info: SimInfo of the Sim who started the session
        tone: SessionTone enum value
    """
    participants = get_household_sims_on_lot()

    if len(participants) < 2:
        show_notification(
            'Not Enough Players',
            'You need at least 2 Sims on the lot to play a TTRPG session!'
        )
        return None

    # Choose a DM (prefer the initiating sim)
    dm = initiating_sim_info if initiating_sim_info in participants else choose_dm(participants)
    dm_name = get_sim_name(dm)

    # Show start notification
    player_names = ', '.join(get_sim_name(s) for s in participants)
    show_notification(
        'TTRPG Session Starting!',
        'Tone: {}\nGame Master: {}\nPlayers: {}'.format(
            TONE_NAMES.get(tone, '???'), dm_name, player_names
        )
    )

    # Calculate outcome
    outcome = calculate_outcome(tone, len(participants), dm.sim_id)

    # Get moodlets and build results
    moodlets_by_name = {}
    progress_updates = {}

    for sim_info in participants:
        name = get_sim_name(sim_info)
        is_dm = (sim_info is dm)
        moodlets = get_moodlets_for_outcome(outcome, is_dm)

        moodlet_strs = []
        for m in moodlets:
            moodlet_name = MOODLET_NAMES.get(m, '???')
            mood = MOODLET_MOODS.get(m, '???')
            moodlet_strs.append('{} ({})'.format(moodlet_name, mood))

            # Apply real game buff
            try:
                applied = apply_moodlet(sim_info, m)
                if applied:
                    log('Buff applied: {} → {}'.format(name, moodlet_name))
                else:
                    log('Buff not applied (fallback to notification): {} → {}'.format(
                        name, moodlet_name))
            except Exception:
                log_exc('apply_moodlet for {} {}'.format(name, moodlet_name))

        moodlets_by_name[name] = moodlet_strs

        # Update campaign progress
        new_progress = add_progress(sim_info.sim_id, outcome)
        progress_updates[name] = new_progress

    # Show results notification
    show_session_results(
        tone_name=TONE_NAMES.get(tone, '???'),
        outcome_name=OUTCOME_NAMES.get(outcome, '???'),
        dm_name=dm_name,
        moodlets_by_name=moodlets_by_name,
        progress_updates=progress_updates,
    )

    return outcome
