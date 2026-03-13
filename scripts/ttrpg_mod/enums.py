import enum


class SessionTone(enum.IntEnum):
    HEROIC = 0
    CHAOTIC = 1
    HORROR = 2


class OutcomeCategory(enum.IntEnum):
    TRIUMPH = 0
    SUCCESS = 1
    MIXED = 2
    FAILURE = 3
    DISASTER = 4


class MoodletType(enum.IntEnum):
    EPIC_VICTORY = 0
    NATURAL_20 = 1
    CRITICAL_FAILURE = 2
    DEEPLY_IMMERSED = 3
    RULES_ARGUMENT = 4
    SOCIALLY_DRAINED = 5
    IN_CHARACTER = 6
    PROUD_GAME_MASTER = 7


# Display names for UI/notifications
TONE_NAMES = {
    SessionTone.HEROIC: 'Heroic',
    SessionTone.CHAOTIC: 'Chaotic',
    SessionTone.HORROR: 'Horror',
}

OUTCOME_NAMES = {
    OutcomeCategory.TRIUMPH: 'Triumph',
    OutcomeCategory.SUCCESS: 'Success',
    OutcomeCategory.MIXED: 'Mixed Results',
    OutcomeCategory.FAILURE: 'Failure',
    OutcomeCategory.DISASTER: 'Disaster',
}

MOODLET_NAMES = {
    MoodletType.EPIC_VICTORY: 'Epic Victory',
    MoodletType.NATURAL_20: 'Natural 20!',
    MoodletType.CRITICAL_FAILURE: 'Critical Failure',
    MoodletType.DEEPLY_IMMERSED: 'Deeply Immersed',
    MoodletType.RULES_ARGUMENT: 'Rules Argument',
    MoodletType.SOCIALLY_DRAINED: 'Socially Drained',
    MoodletType.IN_CHARACTER: 'In Character',
    MoodletType.PROUD_GAME_MASTER: 'Proud Game Master',
}

MOODLET_DESCRIPTIONS = {
    MoodletType.EPIC_VICTORY: 'The party triumphed against all odds! What a session!',
    MoodletType.NATURAL_20: 'Rolled a natural 20 at the perfect moment. Legendary!',
    MoodletType.CRITICAL_FAILURE: 'Rolled a 1 at the worst possible time... classic.',
    MoodletType.DEEPLY_IMMERSED: 'Completely lost in the story. The real world feels far away.',
    MoodletType.RULES_ARGUMENT: 'Spent way too long arguing about whether that counts as a bonus action.',
    MoodletType.SOCIALLY_DRAINED: 'That session was intense. Need some alone time.',
    MoodletType.IN_CHARACTER: 'Still thinking in-character. Method roleplaying at its finest.',
    MoodletType.PROUD_GAME_MASTER: 'The players loved the session. Being a GM is an art.',
}

MOODLET_MOODS = {
    MoodletType.EPIC_VICTORY: 'Happy',
    MoodletType.NATURAL_20: 'Energized',
    MoodletType.CRITICAL_FAILURE: 'Embarrassed',
    MoodletType.DEEPLY_IMMERSED: 'Focused',
    MoodletType.RULES_ARGUMENT: 'Angry',
    MoodletType.SOCIALLY_DRAINED: 'Sad',
    MoodletType.IN_CHARACTER: 'Inspired',
    MoodletType.PROUD_GAME_MASTER: 'Confident',
}
