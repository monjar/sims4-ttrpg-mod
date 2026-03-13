# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\matchmaking\matchmaking_enum.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 456 bytes
import enum

class ProfileType(enum.Int, export=False):
    WORLD_NPC = 0
    GENERATED_NPC = 1
    GALLERY_NPC = 2
