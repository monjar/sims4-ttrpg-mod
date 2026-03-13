# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\custom_states\multi_unit_event_situation.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1335 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
from drama_scheduler.drama_node_types import DramaNodeType
from drama_scheduler.multi_unit_drama_node import MultiUnitEventDramaNode
from sims4.utils import classproperty
from situations.custom_states.custom_states_situation import CustomStatesSituation
import services

class MultiUnitEventSituation(CustomStatesSituation):

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)
        self._drama_node_id = self._seed.extra_kwargs.get("drama_node_id", None)
        self._start_time = self._seed.extra_kwargs.get("start_time_override", None)

    @classproperty
    def allow_non_prestige_events(cls) -> "bool":
        return True
