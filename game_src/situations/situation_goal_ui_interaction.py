# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\situation_goal_ui_interaction.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 2313 bytes
from __future__ import annotations
import services
from event_testing.test_events import TestEvent
from sims4.tuning.tunable import TunableEnumEntry
from situations.situation_goal import SituationGoal
from tutorials.tutorial_tip_enums import TutorialTipUiElement
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from event_testing.resolver import DataResolver
    from protocolbuffers import Situations_pb2
    from sims.sim_info import SimInfo
    from typing import *

class SituationGoalUiInteraction(SituationGoal):
    INSTANCE_TUNABLES = {"_ui_element": (TunableEnumEntry(description="\n                The UI element that when clicked will satisfy this goal.\n                ",
                      tunable_type=TutorialTipUiElement,
                      default=(TutorialTipUiElement.UI_INVALID),
                      invalid_enums=(
                     TutorialTipUiElement.UI_INVALID,)))}

    def setup(self):
        super().setup()
        services.get_event_manager().register(self, (TestEvent.UiElementInteracted,))

    def _run_goal_completion_tests(self, sim_info, event, resolver):
        result = super()._run_goal_completion_tests(sim_info, event, resolver)
        if not result:
            return False
        if "ui_element" not in resolver.event_kwargs:
            return False
        ui_element = resolver.event_kwargs.get("ui_element")
        if int(ui_element) == int(self._ui_element):
            return True
        return False

    def build_goal_message(self, goal_msg):
        super().build_goal_message(goal_msg)
        goal_msg.ui_element = self._ui_element

    def _decommision(self):
        services.get_event_manager().unregister(self, (TestEvent.UiElementInteracted,))
        super()._decommision()
