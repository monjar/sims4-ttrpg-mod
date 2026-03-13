# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\business\business_enums.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 3312 bytes
from sims4.tuning.dynamic_enum import DynamicEnum
import enum

class BusinessType(enum.Int):
    INVALID = 0
    RETAIL = 1
    RESTAURANT = 2
    VET = 3
    RENTAL_UNIT = 4
    SMALL_BUSINESS = 5


class BusinessEmployeeType(DynamicEnum):
    INVALID = 0


class BusinessCustomerStarRatingBuffBuckets(DynamicEnum):
    INVALID = 0


class BusinessAdvertisingType(DynamicEnum):
    INVALID = 0


class BusinessQualityType(DynamicEnum):
    INVALID = 0


class FirstTimeMessageType(enum.Int):
    INVALID = 0
    STAR_RATING_CHANGE = 1
    GRACE_PERIOD_TENANT = 2
    GRACE_PERIOD_OWNER = 3
    ANY_RATING_CHANGE = 4
    ANY_RATING_CHANGE_TENANT = 5


class BusinessOriginTelemetryContext(enum.Int):
    NONE = 0
    XEVT = 1
    BB = 2
    PREMADE = 3


class SmallBusinessAttendanceSaleMode(enum.Int):
    DISABLED = 0
    HOURLY_FEE = 1
    ENTRY_FEE = 2


class SmallBusinessSalary(enum.Int):
    LOW = 0
    AVERAGE = 1
    HIGH = 2
