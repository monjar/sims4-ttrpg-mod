# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\bucks\bucks_enums.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 591 bytes
from sims4.tuning.dynamic_enum import DynamicEnumLocked
import enum

class BucksType(DynamicEnumLocked, partitioned=True):
    INVALID = 0


class BucksTrackerType(enum.Int):
    HOUSEHOLD = 0
    CLUB = 1
    SIM = 2
    SMALL_BUSINESS = 3
