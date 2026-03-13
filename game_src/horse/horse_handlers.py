# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\horse\horse_handlers.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1411 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
    from sims.sim import Sim
    from interactions.base.interaction import Interaction
from gsi_handlers.gameplay_archiver import GameplayArchiver
from sims4.gsi.schema import GsiGridSchema, GsiFieldVisualizers
horse_reins_animation_archive_schema = GsiGridSchema(label="Horse Reins Animation Archive", sim_specific=True)
horse_reins_animation_archive_schema.add_field("sim_id", label="simID", type=(GsiFieldVisualizers.INT), hidden=True)
horse_reins_animation_archive_schema.add_field("reins_state", label="Are Reins Up", width=1)
horse_reins_animation_archive_schema.add_field("source_interaction", label="Source Interaction", width=2)
archiver = GameplayArchiver("horse_reins_animation_archive", horse_reins_animation_archive_schema)

def log_horse_reins_animation_archive_data(sim, reins_state, source_interaction):
    entry = {}
    entry["sim_id"] = sim.id
    entry["reins_state"] = reins_state
    entry["source_interaction"] = str(source_interaction)
    archiver.archive(data=entry, object_id=(sim.id))
