# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\world\rentable_lot_tuning.py
# Compiled at: 2025-09-17 22:18:00
# Size of source mod 2**32: 2609 bytes
from sims4.tuning.tunable import TunableTuple, Tunable
from sims4.tuning.tunable_base import ExportModes

class RentableZoneTuning:
    PRICE_MODIFIERS = TunableTuple(description="\n        Global price modifiers for all rentable zones.\n        ",
      add=Tunable(description="\n            Add modifier for the price to rent a lot.\n            ",
      tunable_type=float,
      default=0.0),
      multiply=Tunable(description="\n            Multiplier for the price to rent a lot.\n            ",
      tunable_type=float,
      default=1.0),
      export_class_name="TunablePriceModifiers",
      export_modes=(ExportModes.All))
    GETAWAY_MODIFIERS = TunableTuple(description="\n        Global pricing modifiers for all getaway rentable zones.\n        ",
      rent_add=Tunable(description="\n            Add modifier for the price to rent a lot.\n            ",
      tunable_type=float,
      default=0.0),
      rent_multiply=Tunable(description="\n            Multiplier for the price to rent a lot.\n            ",
      tunable_type=float,
      default=0.004),
      profit_add=Tunable(description="\n            Add modifier for the earnings from a lot.\n            ",
      tunable_type=float,
      default=0.0),
      profit_multiply=Tunable(description="\n            Multiplier for the earnings from a lot.\n            ",
      tunable_type=float,
      default=0.004),
      sim_count_multiplier=Tunable(description="\n            The profit multiplier we apply based on all participating npc sims.\n            ",
      tunable_type=float,
      default=0.2),
      household_sim_count_multiplier=Tunable(description="\n            The cost multiplier we apply based on all participating household sims.\n            ",
      tunable_type=float,
      default=0.1),
      npc_sim_count_multiplier=Tunable(description="\n            The cost multiplier we apply based on all participating npc sims.\n            ",
      tunable_type=float,
      default=0.1),
      export_class_name="TunableGetawayPriceModifiers",
      export_modes=(ExportModes.All))
