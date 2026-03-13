"""Session tone definitions and their effect on outcome probabilities."""

from .enums import SessionTone, OutcomeCategory

# Probability weights for each outcome category per tone.
# Higher weight = more likely. Weights are relative, not percentages.
TONE_WEIGHTS = {
    SessionTone.HEROIC: {
        OutcomeCategory.TRIUMPH: 25,
        OutcomeCategory.SUCCESS: 35,
        OutcomeCategory.MIXED: 25,
        OutcomeCategory.FAILURE: 12,
        OutcomeCategory.DISASTER: 3,
    },
    SessionTone.CHAOTIC: {
        OutcomeCategory.TRIUMPH: 20,
        OutcomeCategory.SUCCESS: 15,
        OutcomeCategory.MIXED: 20,
        OutcomeCategory.FAILURE: 20,
        OutcomeCategory.DISASTER: 25,
    },
    SessionTone.HORROR: {
        OutcomeCategory.TRIUMPH: 10,
        OutcomeCategory.SUCCESS: 20,
        OutcomeCategory.MIXED: 35,
        OutcomeCategory.FAILURE: 25,
        OutcomeCategory.DISASTER: 10,
    },
}


def get_weights(tone):
    """Return outcome probability weights for the given tone."""
    return TONE_WEIGHTS.get(tone, TONE_WEIGHTS[SessionTone.HEROIC])
