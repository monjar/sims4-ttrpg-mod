# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\components\canvas_component_enums.py
# Compiled at: 2024-10-16 00:16:16
# Size of source mod 2**32: 279 bytes
import enum

class DedicationType(enum.Int):
    UNDEDICATED = 0
    FAMILY = 1
    HUMAN = 2
    DOG = 3
    CAT = 4
    HORSE = 5
    OTHER = 6
