# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\luck\luck_option.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 1904 bytes
from luck.luck_tuning import LuckTuning
from sims4.tuning.tunable import TunableTuple, TunableRange, Tunable

class TunableLuckOptionData(TunableTuple):

    def __init__(self, description='The luck specific data for this option.', **kwargs):
        (super().__init__)(description=description, 
         player_perception=TunableRange(description=f"\n                The player's perception of the option,\n                from {LuckTuning.PERCEPTION_RANGE.lower_bound} to {LuckTuning.PERCEPTION_RANGE.upper_bound}. For example, if a sim\n                is fishing, pulling up a boot would be\n                seen as {LuckTuning.PERCEPTION_RANGE.lower_bound}, while pulling up a treasure\n                chest would be seen as {LuckTuning.PERCEPTION_RANGE.upper_bound}.\n                ",
  tunable_type=float,
  default=0,
  minimum=(LuckTuning.PERCEPTION_RANGE.lower_bound),
  maximum=(LuckTuning.PERCEPTION_RANGE.upper_bound)), 
         show_impacts=Tunable(description='\n                If luck influences the selection process and selects this option,\n                and this bool is True, then we will telegraph that impact to the player.\n                An example of when to turn this off is for "do nothing" options, where\n                we don\'t want the game to say "luck chose something!" but nothing\n                visibly happened for the player.\n                ',
  tunable_type=bool,
  default=True), **kwargs)
