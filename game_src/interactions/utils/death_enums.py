# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\utils\death_enums.py
# Compiled at: 2024-10-16 00:16:16
# Size of source mod 2**32: 412 bytes
from sims4.tuning.dynamic_enum import DynamicEnumLocked
import random

class DeathType(DynamicEnumLocked, partitioned=True):
    NONE = 0

    @classmethod
    def get_random_death_type(cls):
        death_types = list(cls)[1[:None]]
        return random.choice(death_types)
