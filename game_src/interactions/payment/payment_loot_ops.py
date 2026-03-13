# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\payment\payment_loot_ops.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 713 bytes
from interactions.payment.tunable_payment import TunablePaymentSnippet
from interactions.utils.loot_basic_op import BaseLootOperation

class PaymentLoot(BaseLootOperation):
    FACTORY_TUNABLES = {"payment": (TunablePaymentSnippet())}

    def __init__(self, payment, **kwargs):
        (super().__init__)(**kwargs)
        self._payment = payment

    def _apply_to_subject_and_target(self, subject, target, resolver):
        if subject.is_sim:
            self._payment.try_deduct_payment(resolver, subject)
