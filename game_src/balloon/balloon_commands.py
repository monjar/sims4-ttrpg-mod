# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\balloon\balloon_commands.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 674 bytes
import services
from balloon.passive_balloons import PassiveBalloons
from server_commands.argument_helpers import OptionalSimInfoParam, get_optional_target
from sims4.commands import Command
from typing import Optional

@Command("balloons.trigger_passive_balloon")
def trigger_passive_balloon(opt_sim: OptionalSimInfoParam=None, _connection=None) -> Optional[bool]:
    sim_info = get_optional_target(opt_sim, target_type=OptionalSimInfoParam, _connection=_connection)
    PassiveBalloons.request_passive_balloon(sim_info.get_sim_instance(), services.time_service().sim_now)
