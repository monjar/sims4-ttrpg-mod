# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\traits\preference_enums.py
# Compiled at: 2024-09-27 01:59:06
# Size of source mod 2**32: 1039 bytes
from traits.trait_type import TraitType
import enum

class PreferenceTypes(enum.Int):
    LIKE = TraitType.LIKE
    DISLIKE = TraitType.DISLIKE


class GameplayObjectPreferenceTypes(enum.Int):
    NONE = 0
    UNSURE = 1
    DISLIKE = 2
    LIKE = 3
    LOVE = 4


class PreferenceSubject(enum.Int):
    OBJECT = 0
    DECOR = 1
    CHARACTERISTIC = 2
    CONVERSATION = 3
