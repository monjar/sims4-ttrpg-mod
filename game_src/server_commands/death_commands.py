# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\server_commands\death_commands.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 2812 bytes
from interactions.utils.death_enums import DeathType
from server_commands.argument_helpers import SimInfoParam
import interactions.utils.death, services, sims4.commands
from objects import ALL_HIDDEN_REASONS

@sims4.commands.Command("death.toggle", command_type=(sims4.commands.CommandType.Cheat))
def death_toggle(enabled: bool=None, _connection=None):
    output = sims4.commands.CheatOutput(_connection)
    interactions.utils.death.toggle_death(enabled=enabled)
    output("Toggling death, Enabled: {}".format(interactions.utils.death._is_death_enabled))


@sims4.commands.Command("death.kill_many_npcs")
def death_kill_npcs(_connection=None):
    household_manager = services.household_manager()
    for household in tuple(household_manager.get_all()):
        if not household.home_zone_id:
            continue
        if household is services.active_household():
            continue
        for sim_info in household:
            if sim_info.can_live_alone:
                if len(tuple(household.can_live_alone_info_gen())) <= 1:
                    break
            if sim_info.is_instanced(allow_hidden_flags=ALL_HIDDEN_REASONS):
                continue
            if sim_info.is_toddler_or_younger:
                continue
            if sim_info.death_type:
                continue
            death_type = DeathType.get_random_death_type()
            sim_info.death_tracker.set_death_type(death_type, is_off_lot_death=True)

    return True


@sims4.commands.Command("death.kill_offlot_npc")
def kill_offlot_npc(sim_info: SimInfoParam, _connection=None):
    output = sims4.commands.CheatOutput(_connection)
    if sim_info is None:
        output("Failed to find specified sim")
        return False
    if sim_info.is_instanced(allow_hidden_flags=ALL_HIDDEN_REASONS):
        output("Sim {} can't be instanced".format(sim_info))
        return False
    if not sim_info.is_npc:
        output("Sim {} must be an NPC".format(sim_info))
        return False
    household = sim_info.household
    death_type = DeathType.get_random_death_type()
    sim_info.death_tracker.set_death_type(death_type, is_off_lot_death=True)
    household.handle_adultless_household()
    return True
