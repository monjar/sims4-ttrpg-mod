"""Outcome calculation for TTRPG sessions."""

import random

from .enums import SessionTone, OutcomeCategory, MoodletType
from .tone import get_weights
from .campaign import get_experience_bonus


def _weighted_choice(weights_dict):
    """Pick a random key from {key: weight} dict using weighted probability."""
    items = list(weights_dict.keys())
    weights = list(weights_dict.values())
    total = sum(weights)
    r = random.uniform(0, total)
    cumulative = 0
    for item, weight in zip(items, weights):
        cumulative += weight
        if r <= cumulative:
            return item
    return items[-1]


def calculate_outcome(tone, participant_count, dm_sim_id):
    """
    Calculate session outcome.

    Args:
        tone: SessionTone enum
        participant_count: number of sims in the session (including DM)
        dm_sim_id: sim_id of the GM

    Returns:
        OutcomeCategory
    """
    weights = dict(get_weights(tone))

    # More participants slightly improve outcomes (group synergy)
    if participant_count >= 4:
        weights[OutcomeCategory.TRIUMPH] *= 1.15
        weights[OutcomeCategory.SUCCESS] *= 1.1

    # Campaign experience bonus for the DM
    exp_bonus = get_experience_bonus(dm_sim_id)
    if exp_bonus > 0:
        weights[OutcomeCategory.TRIUMPH] *= (1.0 + exp_bonus)
        weights[OutcomeCategory.SUCCESS] *= (1.0 + exp_bonus * 0.5)
        weights[OutcomeCategory.DISASTER] *= max(0.5, 1.0 - exp_bonus)

    return _weighted_choice(weights)


def get_moodlets_for_outcome(outcome, is_dm):
    """
    Return list of (MoodletType, is_positive) tuples for a session outcome.

    Args:
        outcome: OutcomeCategory
        is_dm: whether this sim was the Game Master

    Returns:
        list of MoodletType values to apply
    """
    moodlets = []

    if outcome == OutcomeCategory.TRIUMPH:
        moodlets.append(MoodletType.EPIC_VICTORY)
        # 40% chance of also getting Natural 20
        if random.random() < 0.4:
            moodlets.append(MoodletType.NATURAL_20)

    elif outcome == OutcomeCategory.SUCCESS:
        moodlets.append(MoodletType.IN_CHARACTER)
        if random.random() < 0.25:
            moodlets.append(MoodletType.DEEPLY_IMMERSED)

    elif outcome == OutcomeCategory.MIXED:
        # Could go either way
        if random.random() < 0.5:
            moodlets.append(MoodletType.DEEPLY_IMMERSED)
        else:
            moodlets.append(MoodletType.RULES_ARGUMENT)

    elif outcome == OutcomeCategory.FAILURE:
        moodlets.append(MoodletType.CRITICAL_FAILURE)
        if random.random() < 0.3:
            moodlets.append(MoodletType.RULES_ARGUMENT)

    elif outcome == OutcomeCategory.DISASTER:
        moodlets.append(MoodletType.CRITICAL_FAILURE)
        moodlets.append(MoodletType.SOCIALLY_DRAINED)

    # DM-specific moodlet
    if is_dm and outcome in (OutcomeCategory.TRIUMPH, OutcomeCategory.SUCCESS):
        moodlets.append(MoodletType.PROUD_GAME_MASTER)

    return moodlets
