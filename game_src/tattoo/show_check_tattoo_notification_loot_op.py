# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\tattoo\show_check_tattoo_notification_loot_op.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 1887 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
    from sims.sim_info import SimInfo
    from event_testing.resolver import Resolver
from interactions import ParticipantType
from interactions.utils.loot_basic_op import BaseLootOperation
from sims4.tuning.tunable import TunableEnumEntry, Tunable

class ShowCheckTattooNotification(BaseLootOperation):
    DESIGN_FROM_CATALOG = 0
    DESIGN_FROM_PARTICIPANT = 1
    NONE = 2
    FACTORY_TUNABLES = {'subject':TunableEnumEntry(description="\n            The participant that will equip the tattoo\n            ",
       tunable_type=ParticipantType,
       default=(ParticipantType.Actor)), 
     'allow_autonomous':Tunable(description="\n            If checked, then this notification will be displayed even if its\n            owning interaction was initiated by autonomy. If unchecked, then the\n            notification is suppressed if the interaction is autonomous.\n            ",
       tunable_type=bool,
       default=False)}

    def __init__(self, subject, allow_autonomous, **kwargs):
        (super().__init__)(**kwargs)
        self._subject = subject
        self._allow_autonomous = allow_autonomous

    def _apply_to_subject_and_target(self, subject, target, resolver):
        if not self._allow_autonomous:
            interaction = resolver.interaction
            if interaction is not None:
                if interaction.is_autonomous:
                    return
        subject.sim_info.tattoo_tracker.show_check_tattoo_notification()
