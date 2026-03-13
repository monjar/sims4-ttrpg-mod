# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\balloon\balloon_loot_ops.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1877 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from event_testing.resolver import Resolver
    from sims.sim_info import SimInfo
    from typing import *
from balloon.tunable_balloon import TunableBalloon
from interactions.utils.loot_basic_op import BaseLootOperation
import sims4.resources
logger = sims4.log.Logger("BalloonLootOps", default_owner="cseraphim")

class ShowBalloonOp(BaseLootOperation):
    FACTORY_TUNABLES = {"balloon": (TunableBalloon(description="\n            The balloon to show when this loot op fires.\n            "))}

    def __init__(self, balloon, **kwargs):
        (super().__init__)(**kwargs)
        self.balloon = balloon

    def _apply_to_subject_and_target(self, subject: "SimInfo", target: "SimInfo", resolver: "Resolver"):
        requests = TunableBalloon.build_balloon_requests(resolver=resolver, balloon_target=(self.balloon.balloon_target),
          balloon_choices=(self.balloon.balloon_choices),
          balloon_delay=(self.balloon.balloon_delay),
          balloon_delay_random_offset=(self.balloon.balloon_delay_random_offset),
          balloon_chance=(self.balloon.balloon_chance),
          balloon_view_offset=(self.balloon.balloon_view_offset),
          source=resolver)
        for request in requests:
            request.distribute()
