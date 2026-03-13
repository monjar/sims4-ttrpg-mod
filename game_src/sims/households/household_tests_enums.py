# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\sims\households\household_tests_enums.py
# Compiled at: 2025-06-06 01:13:17
# Size of source mod 2**32: 273 bytes
from __future__ import annotations
import enum

class HouseholdSizeChangeType(enum.Int):
    ADD = 1
    REMOVE = 2
    ALL = 3
