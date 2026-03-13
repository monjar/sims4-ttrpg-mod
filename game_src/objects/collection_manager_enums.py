# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\collection_manager_enums.py
# Compiled at: 2024-10-16 00:16:16
# Size of source mod 2**32: 569 bytes
import enum
from sims4.tuning.dynamic_enum import DynamicEnumLocked

class ObjectCollectionRarity(enum.Int):
    COMMON = 1
    UNCOMMON = 2
    RARE = 3


class CollectionIdentifier(DynamicEnumLocked):
    Unindentified = 0
    Gardening = 1
    Frogs = 2
    MySims = 3
    Metals = 4
    Crystals = 5
    NatureElements = 6
    Postcards = 7
    Fossils = 8
    Microscope = 9
    Telescope = 10
    Aliens = 11
    SpaceRocks = 12
    Fish = 13
