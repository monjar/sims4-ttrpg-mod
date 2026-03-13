# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\autonomy\autonomy_modifier_enums.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 838 bytes
import enum

class SuperAffordanceSuppression(enum.Int):
    AUTONOMOUS_ONLY = 0
    USER_DIRECTED = 1
    USE_AFFORDANCE_COMPATIBILITY_AND_WHITELIST = 2


class SuppressionCheckOption(enum.Int, export=False):
    AFFORDANCE_ONLY = 0
    PROVIDED_AFFORDANCE_ONLY = 1
    AFFORDANCE_AND_PROVIDED_AFFORDANCE = 2
