# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\aspirations\childhood_inspiration_tuning.py
# Compiled at: 2025-09-17 22:18:00
# Size of source mod 2**32: 1234 bytes
import sims4
from sims4.tuning.tunable import TunableEnumSet

class ChildhoodInspirationTuning:
    REFRESH_TIME = sims4.tuning.tunable.Tunable(description="\n        Duration in sim hours to refresh the suggested challenge.\n        ",
      tunable_type=int,
      default=90)
    MAX_NUM_OF_VISIBLE_SUGGESTED_INSPIRATION = sims4.tuning.tunable.Tunable(description="\n        Number of suggested inspirations displayed in the childhood inspiration panel.\n        ",
      tunable_type=int,
      default=5)
    COOLDOWN_TIME = sims4.tuning.tunable.Tunable(description="\n        cool down time in sim hour for the active challenge that is removed by player, or removed from suggested list\n        that can be suggested again.\n        ",
      tunable_type=int,
      default=90)
    MAX_NUM_OF_ACTIVE_CHILDHOOD_INSPIRATION = sims4.tuning.tunable.Tunable(description="\n        Max number of active childhood inspirations displayed in the childhood inspiration panel.\n        ",
      tunable_type=int,
      default=5)
