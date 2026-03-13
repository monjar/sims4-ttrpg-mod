# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\small_business_satisfaction_liability.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 1397 bytes
from interactions.liability import Liability
from sims4.callback_utils import CallableList

class SmallBusinessSatisfactionLiability(Liability):
    LIABILITY_TOKEN = "SmallBusinessSatisfactionLiability"

    def __init__(self, interaction, callback, **kwargs):
        (super().__init__)(**kwargs)
        self._interaction = interaction
        self._release_liability_callback = CallableList()
        if callback not in self._release_liability_callback:
            self._release_liability_callback.append(callback)

    def release(self):
        self._release_liability_callback()
        self._release_liability_callback = None

    def should_transfer(self, continuation):
        return True

    def transfer(self, continuation):
        self._interaction = continuation
