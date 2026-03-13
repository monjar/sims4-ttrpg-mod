# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\jewelry_crafting\jewelry_elements.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 2460 bytes
from interactions import ParticipantType
from interactions.utils.interaction_elements import XevtTriggeredElement
from objects.components.types import JEWELRY_COMPONENT
from sims4.tuning.tunable import TunableEnumEntry, Tunable

class JewelryWearElement(XevtTriggeredElement):
    FACTORY_TUNABLES = {'subject':TunableEnumEntry(description="\n            The participant that will equip the jewel\n            ",
       tunable_type=ParticipantType,
       default=(ParticipantType.Actor)), 
     'target':TunableEnumEntry(description="\n            The jewel that will be equipped.\n            ",
       tunable_type=ParticipantType,
       default=(ParticipantType.Object)), 
     'apply_to_all_outfits':Tunable(description="\n            Bool to define if the jewel should be applied to all outfits or not\n            ",
       tunable_type=bool,
       default=False)}

    def _do_behavior(self, *args, **kwargs):
        subject = self.interaction.get_participant(self.subject)
        target = self.interaction.get_participant(self.target)
        subject.sim_info.jewelry_tracker.track_jewel(target, self.apply_to_all_outfits)


class JewelryRemoveElement(XevtTriggeredElement):
    FACTORY_TUNABLES = {'subject':TunableEnumEntry(description="\n            The participant where the jewel will be removed.\n            ",
       tunable_type=ParticipantType,
       default=(ParticipantType.Actor)), 
     'target':TunableEnumEntry(description="\n            The jewel that will be removed.\n            ",
       tunable_type=ParticipantType,
       default=(ParticipantType.Object)), 
     'apply_to_all_outfits':Tunable(description="\n            Bool to define if the jewel removal should be applied to all outfits or not\n            ",
       tunable_type=bool,
       default=False)}

    def _do_behavior(self, *args, **kwargs):
        subject = self.interaction.get_participant(self.subject)
        target = self.interaction.get_participant(self.target)
        subject.sim_info.jewelry_tracker.untrack_jewel(target, self.apply_to_all_outfits)
