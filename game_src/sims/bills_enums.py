# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\sims\bills_enums.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1392 bytes
import enum
from sims4.tuning.dynamic_enum import DynamicEnum

class AdditionalBillSource(DynamicEnum):
    Miscellaneous = 0


class UtilityEndOfBillAction(enum.Int, export=False):
    SELL = 0
    STORE = 1


class BillTypes(enum.Int):
    ALL_BILLS = 0
    HOUSING_BILLS = 1
    NON_HOUSING_BILLS = 2


class BillDueType(enum.Int):
    IS_DUE = 0
    IS_NOT_DUE = 1
    HAS_POSITIVE_CREDITS = 2


class DebtSource(enum.Int):
    SCHOOL_LOAN = ...
    BILLS = ...
    HOUSING_BILLS = ...
