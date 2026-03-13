"""Debug cheat-console commands for the TTRPG mod."""

import sims4.commands

from .campaign import get_progress, reset_progress
from .session import get_sim_name
from .debug_log import LOG_FILE, log


@sims4.commands.Command('ttrpg.help', command_type=sims4.commands.CommandType.Live)
def cmd_help(_connection=None):
    """Show available TTRPG debug commands."""
    output = sims4.commands.CheatOutput(_connection)
    output('=== TTRPG Mod Debug Commands ===')
    output('  ttrpg.status   - Campaign progress for household')
    output('  ttrpg.reset    - Reset all campaign progress')
    output('  ttrpg.inject   - Force-patch super_affordances')
    output('  ttrpg.debug    - Dump diagnostics')
    output('  ttrpg.log      - Show debug log path + last lines')
    output('  ttrpg.help     - Show this help')
    output('  hello          - Verify mod is loaded')
    output('')
    output('Interactions auto-patch on zone load.')
    output('Click a dining table for TTRPG options.')
    output('================================')
    return True


@sims4.commands.Command('ttrpg.status', command_type=sims4.commands.CommandType.Live)
def cmd_status(_connection=None):
    """Show campaign progress for household Sims."""
    import services
    output = sims4.commands.CheatOutput(_connection)
    output('=== Campaign Progress ===')

    household = services.active_household()
    if household is None:
        output('  No active household.')
        output('=========================')
        return True

    any_progress = False
    for sim_info in household.sim_info_gen():
        progress = get_progress(sim_info.sim_id)
        if progress > 0:
            name = get_sim_name(sim_info)
            output('  {}: {}/100'.format(name, progress))
            any_progress = True

    if not any_progress:
        output('  No campaign data yet. Click a dining table to start!')

    output('=========================')
    return True


@sims4.commands.Command('ttrpg.reset', command_type=sims4.commands.CommandType.Live)
def cmd_reset(_connection=None):
    """Reset all campaign progress."""
    import services
    output = sims4.commands.CheatOutput(_connection)

    household = services.active_household()
    if household is not None:
        for sim_info in household.sim_info_gen():
            reset_progress(sim_info.sim_id)

    output('Campaign progress reset for all household Sims.')
    return True


@sims4.commands.Command('hello', command_type=sims4.commands.CommandType.Live)
def cmd_hello(_connection=None):
    """Test command to verify the mod is loaded."""
    output = sims4.commands.CheatOutput(_connection)
    output('TTRPG Mod is loaded and ready! Type ttrpg.help for commands.')
    return True


@sims4.commands.Command('ttrpg.inject', command_type=sims4.commands.CommandType.Live)
def cmd_inject(_connection=None):
    """Force-patch super_affordances to include TTRPG interactions."""
    output = sims4.commands.CheatOutput(_connection)
    try:
        from .interactions import force_inject
        result = force_inject()
        if result:
            output('super_affordances() patched successfully!')
            output('Click a dining table to see TTRPG options.')
        else:
            output('Patch FAILED. Check the log: {}'.format(LOG_FILE))
    except Exception as exc:
        output('Injection error: {}'.format(exc))
        log('ttrpg.inject error: {}'.format(exc))
    return True


@sims4.commands.Command('ttrpg.debug', command_type=sims4.commands.CommandType.Live)
def cmd_debug(_connection=None):
    """Dump diagnostic info about the OBJECT instance manager."""
    import services
    import sims4.resources
    output = sims4.commands.CheatOutput(_connection)
    try:
        manager = services.get_instance_manager(sims4.resources.Types.OBJECT)
        output('Manager: {}'.format(type(manager).__name__ if manager else 'None'))
        if manager is None:
            return True
        types_dict = getattr(manager, 'types', None)
        output('manager.types: type={}, len={}'.format(
            type(types_dict).__name__ if types_dict is not None else 'None',
            len(types_dict) if types_dict else 0))
        # Show a few sample entries
        if types_dict:
            items = list(types_dict.items())[:5]
            for key, obj_cls in items:
                sa = getattr(obj_cls, 'super_affordances', 'MISSING')
                output('  key={} cls={} sa_type={}'.format(
                    key, getattr(obj_cls, '__name__', '?'),
                    type(sa).__name__))
        # Also check live objects on the lot
        obj_mgr = services.object_manager()
        if obj_mgr:
            output('Live objects on lot: {}'.format(len(obj_mgr)))
            count = 0
            for obj in obj_mgr.values():
                tags = set()
                try:
                    tags = obj.get_tags()
                except Exception:
                    pass
                tag_names = []
                for t in tags:
                    name = getattr(t, 'name', None) or str(t)
                    if 'dining' in str(name).lower() or 'table' in str(name).lower():
                        tag_names.append(name)
                if tag_names:
                    output('  DINING OBJ: {} tags={}'.format(
                        obj.__class__.__name__, tag_names))
                    count += 1
            output('Dining-tagged objects found: {}'.format(count))
        else:
            output('Object manager: None')
    except Exception as exc:
        output('Debug error: {}'.format(exc))
        log('ttrpg.debug error: {}'.format(exc))
    return True


@sims4.commands.Command('ttrpg.log', command_type=sims4.commands.CommandType.Live)
def cmd_log(_connection=None):
    """Show the path to the debug log file."""
    output = sims4.commands.CheatOutput(_connection)
    output('Debug log: {}'.format(LOG_FILE))
    try:
        import os
        if os.path.isfile(LOG_FILE):
            size = os.path.getsize(LOG_FILE)
            output('Log size: {} bytes'.format(size))
            # Show last 10 lines
            with open(LOG_FILE, 'r') as f:
                lines = f.readlines()
            tail = lines[-10:] if len(lines) > 10 else lines
            output('--- Last {} lines ---'.format(len(tail)))
            for line in tail:
                output(line.rstrip())
        else:
            output('Log file does not exist yet.')
    except Exception as exc:
        output('Error reading log: {}'.format(exc))
    return True
