# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\relationships\attraction_ops.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 877 bytes
from __future__ import annotations
import services
from interactions.utils.loot_basic_op import BaseTargetedLootOperation
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from event_testing.resolver import Resolver
    from sims.sim_info import SimInfo
    from typing import *

class RefreshAttractionLootOp(BaseTargetedLootOperation):

    def _apply_to_subject_and_target(self, subject, target, resolver):
        if subject is None:
            return
        if target is None:
            return
        attraction_service = services.get_attraction_service()
        if attraction_service is not None:
            attraction_service.refresh_attraction(subject.sim_id, target.sim_id)
