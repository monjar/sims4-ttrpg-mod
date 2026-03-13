# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\developmental_milestones\developmental_milestone_enums.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 593 bytes
import enum

class DevelopmentalMilestoneStates(enum.Int):
    LOCKED = -1
    ACTIVE = 0
    UNLOCKED = 1


class MilestoneDataClass(enum.Int):
    DEFAULT = 0
    HAD_CHILD = 1
