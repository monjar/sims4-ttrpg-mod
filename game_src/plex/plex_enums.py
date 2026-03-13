# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\plex\plex_enums.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 716 bytes
import enum
INVALID_PLEX_ID = 0

class PlexBuildingType(enum.Int):
    DEFAULT = 0
    FULLY_CONTAINED_PLEX = 1
    PENTHOUSE_PLEX = 2
    INVALID = 3
    EXPLORABLE = 4
    COASTAL = 5
    BT_MULTI_UNIT = 6
    BT_PENTHOUSE_RENTAL = 7
