# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\payment\payment_info.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 1697 bytes
import enum

class PaymentInfo:

    def __init__(self, amount, resolver):
        self.amount = amount
        self.resolver = resolver
        self.revenue_type = PaymentBusinessRevenueType.INVALID


class BusinessPaymentInfo(PaymentInfo):

    def __init__(self, *args, revenue_type, **kwargs):
        (super().__init__)(*args, **kwargs)
        self.revenue_type = revenue_type


class PaymentBusinessRevenueType(enum.Int):
    INVALID = -1
    ITEM_SOLD = 0
    SEED_MONEY = 1
    SMALL_BUSINESS_ATTENDANCE_HOURLY_FEE = 2
    SMALL_BUSINESS_ATTENDANCE_ENTRY_FEE = 3
    SMALL_BUSINESS_LIGHT_RETAIL_FEE = 4
    SMALL_BUSINESS_INTERACTION_FEE = 5
    SMALL_BUSINESS_OPENING_FEE = 6
    EMPLOYEE_WAGES = 7
    SMALL_BUSINESS_TIP_JAR_FEE = 8
