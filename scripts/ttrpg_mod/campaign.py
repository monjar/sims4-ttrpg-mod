"""Campaign progress tracking — hidden stat that persists per session."""

# In-memory campaign state. In Phase 1, this resets when the game restarts.
# Phase 2+ will persist via save data or hidden commodity tuning.

_campaign_data = {}

MAX_PROGRESS = 100
PROGRESS_PER_OUTCOME = {
    # OutcomeCategory int values -> progress gain
    0: 8,   # TRIUMPH
    1: 5,   # SUCCESS
    2: 3,   # MIXED
    3: 1,   # FAILURE
    4: 0,   # DISASTER
}


def get_progress(sim_id):
    """Get campaign progress for a sim (0-100)."""
    return _campaign_data.get(sim_id, 0)


def add_progress(sim_id, outcome_category):
    """Add campaign progress based on session outcome. Returns new total."""
    gain = PROGRESS_PER_OUTCOME.get(int(outcome_category), 2)
    current = _campaign_data.get(sim_id, 0)
    new_val = min(current + gain, MAX_PROGRESS)
    _campaign_data[sim_id] = new_val
    return new_val


def reset_progress(sim_id):
    """Reset campaign progress for a sim."""
    _campaign_data[sim_id] = 0


def get_experience_bonus(sim_id):
    """Return a bonus multiplier (0.0 - 0.3) based on campaign experience."""
    progress = get_progress(sim_id)
    return (progress / MAX_PROGRESS) * 0.3
