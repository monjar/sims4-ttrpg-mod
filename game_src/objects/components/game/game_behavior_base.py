# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\components\game\game_behavior_base.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 2044 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
    from animation.animation_utils import AnimationOverrides
    from objects.components.game_component import GameTeam
    from objects.game_object import GameObject
    from sims.sim import Sim
from sims4.tuning.tunable import AutoFactoryInit, HasTunableFactory
import sims4
logger = sims4.log.Logger("GameBehavior", default_owner="rpang")

class GameBehaviorBase(HasTunableFactory, AutoFactoryInit):

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)

    def on_setup_game(self, game_object: "GameObject") -> "None":
        return

    def on_player_added(self, sim: "Sim", target: "GameObject") -> "None":
        return

    def on_player_removed(self, sim: "Sim", from_game_ended: "bool"=False) -> "None":
        return

    def on_winner_picked(self, winning_team: "GameTeam") -> "None":
        return

    def on_game_ended(self, winning_team: "GameTeam", game_object: "GameObject") -> "None":
        return

    def additional_anim_overrides_gen(self) -> "Iterator[AnimationOverrides]":
        return
        if False:
            yield None
