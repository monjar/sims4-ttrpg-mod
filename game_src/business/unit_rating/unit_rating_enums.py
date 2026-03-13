# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\business\unit_rating\unit_rating_enums.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1576 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
import enum

class ModifyDynamicUnitRating(enum.Int):
    SMALL_LOSS = 0
    LARGE_LOSS = 1
    SMALL_GAIN = 2
    LARGE_GAIN = 3
    BONUS_SMALL = 4
    BONUS_LARGE = 5


class RatingSubScore(enum.Int):
    LOW = 0
    MEDIUM = 1
    HIGH = 2


class RatingContributionObject(enum.Int):
    RCO_TOILET = 0
    RCO_BED = 1
    RCO_BATH = 2
    RCO_STOVE = 3
    RCO_FRIDGE = 4
    RCO_AMENITY = 5
    RCO_COUNT = 6
    RCO_INVALID = 255


class UnitRatingCategoryType(enum.Int):
    SIZE = 0
    AMENITY = 1
    ENVIRONMENT = 2
    MAINTENANCE = 3


class UnitRatingAlertState(enum.Int, export=False):
    CLEAR = 0
    INCREASE = 1
    DECREASE = 2
