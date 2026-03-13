# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\payment\payment_altering_service.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 11447 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Optional, Callable, Dict, List, Set
    from event_testing.resolver import InteractionResolver
    from interactions.payment.payment_dest import _PaymentDest
    from interactions.base.interaction import Interaction
    from sims.sim import Sim
    from tag import Tag
import sims4
from dataclasses import dataclass
from sims4.service_manager import Service
logger = sims4.log.Logger("Payment", default_owner="sersanchez")

@dataclass
class PaymentModifierEntry:
    payment_extra_test = None
    payment_extra_test: "Optional[Callable[[List[_PaymentDest], InteractionResolver, int], bool]]"
    money_loot_test = None
    money_loot_test: "Optional[Callable[[Sim, int, Optional[Interaction], Optional[Set[Tag]]], bool]]"
    crafting_process_test = None
    crafting_process_test: "Optional[Callable[[Sim, Sim], bool]]"
    picker_test = None
    picker_test: "Optional[Callable[[Sim, Sim], bool]]"
    get_modifier_value = None
    get_modifier_value: "Optional[Callable[[], float]]"


class PaymentAlteringService(Service):

    def __init__(self):
        super().__init__()
        self.sim_id_to_payment_modifier_entry_dictionary = {}
        self.default_modifier = 1.0

    def remove_sim_entry(self, sim_id: "int") -> "None":
        if sim_id in self.sim_id_to_payment_modifier_entry_dictionary:
            entry = self.sim_id_to_payment_modifier_entry_dictionary[sim_id]
            entry.payment_extra_test = None
            entry.money_loot_test = None
            entry.crafting_process_test = None
            entry.picker_test = None
            entry.get_modifier_value = None
            del entry

    def add_sim_entry(self, sim_id, payment_extra_tester=None, money_loot_tester=None, crafting_process_tester=None, picker_tester=None, get_modifier_value=None):
        self.sim_id_to_payment_modifier_entry_dictionary.update({sim_id: (PaymentModifierEntry(payment_extra_tester, money_loot_tester, crafting_process_tester, picker_tester, get_modifier_value))})

    def clear_all_entries(self) -> "None":
        self.sim_id_to_payment_modifier_entry_dictionary.clear()

    def get_payment_extra_modifier(self, sim_id, payment_dest, interaction_resolver, amount):
        payment_modifier_data = self.sim_id_to_payment_modifier_entry_dictionary.get(sim_id)
        if payment_modifier_data is not None:
            if payment_modifier_data.get_modifier_value is not None:
                if payment_modifier_data.payment_extra_test is None or payment_modifier_data.payment_extra_test(payment_dest, interaction_resolver, amount):
                    return payment_modifier_data.get_modifier_value()
        return self.default_modifier

    def get_money_loot_modifier(self, sim_id, sim, amount, interaction, tags):
        payment_modifier_data = self.sim_id_to_payment_modifier_entry_dictionary.get(sim_id)
        if payment_modifier_data is not None:
            if payment_modifier_data.get_modifier_value is not None:
                if payment_modifier_data.money_loot_test is None or payment_modifier_data.money_loot_test(sim, amount, interaction, tags):
                    return payment_modifier_data.get_modifier_value()
        return self.default_modifier

    def get_crafting_process_modifier(self, sim_id, payer_sim, crafting_sim):
        payment_modifier_data = self.sim_id_to_payment_modifier_entry_dictionary.get(sim_id)
        if payment_modifier_data is not None:
            if payment_modifier_data.get_modifier_value is not None:
                if payment_modifier_data.crafting_process_test is None or payment_modifier_data.crafting_process_test(payer_sim, crafting_sim):
                    return payment_modifier_data.get_modifier_value()
        return self.default_modifier

    def get_picker_payment_modifier(self, sim_id, payer_sim, crafting_sim):
        payment_modifier_data = self.sim_id_to_payment_modifier_entry_dictionary.get(sim_id)
        if payment_modifier_data is not None:
            if payment_modifier_data.get_modifier_value is not None:
                if payment_modifier_data.picker_test is None or payment_modifier_data.picker_test(payer_sim, crafting_sim):
                    return payment_modifier_data.get_modifier_value()
        return self.default_modifier
