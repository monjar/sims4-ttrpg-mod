# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\server_commands\dynamic_area_commands.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 837 bytes
import build_buy, sims4.commands, services
from dynamic_areas.dynamic_area_enums import DynamicAreaType

@sims4.commands.Command("debug.force_block_dynamic_area", command_type=(sims4.commands.CommandType.DebugOnly))
def force_block_area_type(block_id: int=0, area_type: int=0, _connection=None):
    services.dynamic_area_service().cheat_force_type_for_block(block_id, DynamicAreaType(area_type))
    for obj in list(services.object_manager(services.current_zone_id()).objects):
        obj_block_id = build_buy.get_block_id(services.current_zone_id(), obj.position, obj.level)
        if obj_block_id == block_id:
            services.dynamic_area_service().add_object(obj)
