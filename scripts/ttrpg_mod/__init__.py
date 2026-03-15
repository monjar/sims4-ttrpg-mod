"""TTRPG Mod for The Sims 4 — Phase 1: Playable Concept."""

from . import debug_log       # first — sets up file logging
from . import enums
from . import campaign
from . import tone
from . import outcomes
from . import notifications
from . import buffs            # real buff/moodlet system
from . import session
from . import interactions     # interaction classes + injection logic (no hooks at load)
from . import commands
