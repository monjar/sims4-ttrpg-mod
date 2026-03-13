# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\buffs\buff_telemetry.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 1639 bytes
from __future__ import annotations
import services, sims4.log, telemetry_helper
from sims4.telemetry import TelemetryWriter
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
    from buffs.buff import Buff
    from interactions.utils.loot import Interaction, Loot, LootAction
    from sims.sim_info import SimInfo
TELEMETRY_GROUP_BUFF = "BUFF"
TELEMETRY_HOOK_ADD_BUFF = "BADD"
TELEMETRY_HOOK_REMOVE_BUFF = "BRMV"
TELEMETRY_FIELD_BUFF_ID = "idbf"
TELEMETRY_FIELD_BUFF_SOURCE_ID = "scbf"
buff_telemetry_writer = TelemetryWriter(TELEMETRY_GROUP_BUFF)
logger = sims4.log.Logger("BuffTelemetry", default_owner="jdimailig")

def write_buff_telemetry(hook_tag, buff, sim, buff_source=None):
    if not sim.is_simulating:
        return
    else:
        current_zone = services.current_zone()
        return current_zone is None or current_zone.is_zone_running or None
    logger.debug("{}: buff:{}", hook_tag, buff.buff_type)
    with telemetry_helper.begin_hook(buff_telemetry_writer, hook_tag, sim=sim) as hook:
        hook.write_int(TELEMETRY_FIELD_BUFF_ID, buff.buff_type.guid64)
        if buff_source:
            hook.write_int(TELEMETRY_FIELD_BUFF_SOURCE_ID, buff_source.guid64)
