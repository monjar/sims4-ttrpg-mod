# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\account_rewards\account_reward_enums.py
# Compiled at: 2025-08-15 00:17:11
# Size of source mod 2**32: 560 bytes
import enum

class AccountRewardType(enum.Int, export=False):
    UNKNOWN = 0
    CAS = 1
    BUILDBUY = 2
    TRAIT = 3
    LOTTRAIT = 4
    CONSUMABLE = 5
    RECIPE = 6
    ASPIRATIONTRACK = 7
    RADIOSONG = 8
    CATALOGPRODUCT_FLOORPATTERN = 9
    CATALOGPRODUCT_WALLPATTERN = 10
    RADIOSTATION = 11
