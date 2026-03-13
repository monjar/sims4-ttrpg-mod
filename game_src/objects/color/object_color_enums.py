# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\color\object_color_enums.py
# Compiled at: 2024-10-16 00:16:16
# Size of source mod 2**32: 691 bytes
import enum

class ObjectColorPickerPalette(enum.Int):
    INVALID = 0
    LIGHTING = 1
    GHOST = 2


class ObjectColorPickerStyle(enum.Int):
    SIMPLE = 0
    SLIDER = 1
