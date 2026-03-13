# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\cheat_sheet\cheat_sheet_enums.py
# Compiled at: 2025-06-06 01:13:17
# Size of source mod 2**32: 620 bytes
import enum

class CheatSheetMode(enum.IntFlags):
    IN_LIVE_MODE = 0
    IN_BB_MODE = 1
    TS3_CAMERA_ACTIVE = 2
    TS4_CAMERA_ACTIVE = 3
    INVALID = 4294967295


class CheatSheetElementType(enum.IntFlags):
    KEYFRAME = 0
    LOCALIZED_STRING = 1
    INVALID = 4294967295
