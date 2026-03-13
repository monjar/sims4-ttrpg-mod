# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\imaginary_friends\imaginary_friend_elements.py
# Compiled at: 2025-09-17 22:18:00
# Size of source mod 2**32: 2877 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
from interactions import ParticipantTypeSingle
from interactions.utils.interaction_elements import XevtTriggeredElement
from objects.client_object_mixin import ClientObjectMixin
from sims4.tuning.tunable import TunableEnumEntry, OptionalTunable, TunableSimMinute
import services, sims4.log
logger = sims4.log.Logger("ImaginaryFriendElements", default_owner="madang")

class DismissImaginaryFriendElement(XevtTriggeredElement):
    FACTORY_TUNABLES = {'participant':TunableEnumEntry(description="\n            The participant whose Imaginary Friend will be dismissed.\n            ",
       tunable_type=ParticipantTypeSingle,
       default=(ParticipantTypeSingle.Actor)), 
     'fade_duration':OptionalTunable(tunable=(TunableSimMinute(description="\n                The number of sim minutes it should take for the Imaginary Friend Sim to\n                fade out when getting destroyed.\n                ",
       default=1.2)),
       disabled_name="use_default_fade_duration",
       enabled_name="use_custom_fade_duration")}

    def _do_behavior(self) -> "None":
        imaginary_friend_service = services.get_imaginary_friend_service()
        if imaginary_friend_service is not None:
            fade_duration = self.fade_duration if self.fade_duration is not None else ClientObjectMixin.FADE_DURATION
            child_sim = self.interaction.get_participant(self.participant)
            if child_sim is not None:
                if child_sim.is_sim:
                    imaginary_friend_service.dismiss_imaginary_friend((child_sim.sim_id), fade_duration=fade_duration)


class RemoveImaginaryFriendElement(XevtTriggeredElement):
    FACTORY_TUNABLES = {"participant": (TunableEnumEntry(description="\n            The participant whose Imaginary Friends will be permanently removed.\n            ",
                      tunable_type=ParticipantTypeSingle,
                      default=(ParticipantTypeSingle.Actor)))}

    def _do_behavior(self) -> "None":
        imaginary_friend_service = services.get_imaginary_friend_service()
        if imaginary_friend_service is not None:
            child_sim = self.interaction.get_participant(self.participant)
            if child_sim is not None:
                if child_sim.is_sim:
                    imaginary_friend_service.remove_imaginary_friends(child_sim.sim_id)
