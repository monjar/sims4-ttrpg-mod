"""File-based debug logger for TTRPG mod.

Writes to Documents/Electronic Arts/The Sims 4/ttrpg_mod_debug.log
so you can tail the file while the game runs.
"""

import os
import traceback
from datetime import datetime

_SIMS4_DIR = os.path.join(
    os.path.expanduser('~'), 'Documents', 'Electronic Arts', 'The Sims 4')
LOG_FILE = os.path.join(_SIMS4_DIR, 'ttrpg_mod_debug.log')


def log(msg):
    """Append a timestamped line to the debug log."""
    try:
        with open(LOG_FILE, 'a') as f:
            f.write('[{}] {}\n'.format(
                datetime.now().strftime('%H:%M:%S'), msg))
    except Exception:
        pass


def log_exc(context=''):
    """Log the current exception with full traceback."""
    try:
        with open(LOG_FILE, 'a') as f:
            f.write('[{}] EXCEPTION ({}): {}\n'.format(
                datetime.now().strftime('%H:%M:%S'), context,
                traceback.format_exc()))
    except Exception:
        pass


def clear():
    """Overwrite the log file with a fresh header."""
    try:
        with open(LOG_FILE, 'w') as f:
            f.write('=== TTRPG Mod Debug Log  {} ===\n'.format(
                datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
    except Exception:
        pass


# Fresh log every game launch
clear()
log('debug_log module loaded')
