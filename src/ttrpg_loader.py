"""
TTRPG Mod Dev Loader
Loads mod source files from disk so you can reload changes without restarting the game.
Use the cheat command 'ttrpg.reload' in-game to hot-reload after editing source files.
"""
import sys
import os
import importlib
import sims4.commands

DEBUG_LOG = os.path.join(os.path.expanduser('~'), 'Desktop', 'ttrpg_debug.log')

# Points to the src/ folder in your project — edit files there during development
DEV_SOURCE_PATH = r'C:\Users\Amiralis\Projects\sims-4-ttrpg-mod\src'

# All mod modules to load/reload (add new modules here as you create them)
MOD_MODULES = [
    'hello_world',
]


def _debug(msg):
    with open(DEBUG_LOG, 'a') as f:
        f.write(msg + '\n')


def _load_all():
    """Import or reload all mod modules from the dev source path."""
    if DEV_SOURCE_PATH not in sys.path:
        sys.path.insert(0, DEV_SOURCE_PATH)

    loaded = []
    errors = []
    for name in MOD_MODULES:
        try:
            if name in sys.modules:
                # Remove old module so decorators re-register
                del sys.modules[name]
            importlib.import_module(name)
            loaded.append(name)
        except Exception as e:
            errors.append(f'{name}: {e}')
            _debug(f'ERROR loading {name}: {e}')
    return loaded, errors


@sims4.commands.Command('ttrpg.reload', command_type=sims4.commands.CommandType.Live)
def reload_command(_connection=None):
    output = sims4.commands.CheatOutput(_connection)
    output('[TTRPG] Reloading modules...')
    loaded, errors = _load_all()
    for name in loaded:
        output(f'  Reloaded: {name}')
    for err in errors:
        output(f'  ERROR: {err}')
    output(f'[TTRPG] Done. {len(loaded)} loaded, {len(errors)} errors.')
    return True


# Auto-load on game start
_debug('ttrpg_loader.py starting...')
try:
    loaded, errors = _load_all()
    _debug(f'Auto-load done: loaded={loaded}, errors={errors}')
except Exception as e:
    _debug(f'Auto-load FAILED: {e}')
