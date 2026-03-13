# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\picker\picker_enums.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1049 bytes
import enum

class PickerInteractionDeliveryMethod(enum.Int):
    INVENTORY = 0
    MAILMAN = 1
    SLOT_TO_PARENT = 2
    DELIVERY_SERVICE_NPC = 3


class SimPickerLinkContinuation(enum.Int):
    NEITHER = 0
    ACTOR = 1
    PICKED = 2
    ALL = 3
    TARGET = 4


class DuplicateObjectsSuppressionType(enum.Int):
    BY_DEFINITION_ID = 0
    BY_STACK_ID = 1
    BY_DEFINITION_ID_AND_STACK_ID = 2


class PriceOption(enum.Int):
    USE_CURRENT_VALUE = 0
    USE_RETAIL_VALUE = 1
