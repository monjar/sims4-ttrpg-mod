# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\game_effect_modifier\game_effect_type.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 692 bytes
import enum

class GameEffectType(enum.Int, export=False):
    AFFORDANCE_MODIFIER = 0
    EFFECTIVE_SKILL_MODIFIER = 1
    CONTINUOUS_STATISTIC_MODIFIER = 3
    RELATIONSHIP_TRACK_DECAY_LOCKER = 4
    MOOD_EFFECT_MODIFIER = 5
    STATISTIC_STATIC_MODIFIER = 6
    AUTONOMY_MODIFIER = 7
    WHIM_MODIFIER = 8
    PIE_MENU_MODIFIER = 9
    AFFORDANCE_FILTER_MODIFIER = 10
    RELATIONSHIP_TRACK_DECAY_MODIFIER = 11
    ADVENTURE_MOMENTS_SUCCESS_MODIFIER = 12
    FORBID_BY_OBJECT_TAGS_PIE_MENU_MODIFIER = 13
    SIM_OVERRIDE_PUT_DOWN_STRATEGY_MODIFIER = 14
