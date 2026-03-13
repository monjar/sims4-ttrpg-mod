# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\components\state_references.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1675 bytes
from services import get_instance_manager
from sims4.tuning.tunable import TunableReference, TunablePackSafeReference
from singletons import DEFAULT
from sims4.resources import Types

class TunableStateValueReference(TunableReference):

    def __init__(self, class_restrictions=DEFAULT, **kwargs):
        if class_restrictions is DEFAULT:
            class_restrictions = "ObjectStateValue"
        (super().__init__)(manager=get_instance_manager(Types.OBJECT_STATE), class_restrictions=class_restrictions, **kwargs)


class TunablePackSafeStateValueReference(TunablePackSafeReference):

    def __init__(self, class_restrictions=DEFAULT, **kwargs):
        if class_restrictions is DEFAULT:
            class_restrictions = "ObjectStateValue"
        (super().__init__)(manager=get_instance_manager(Types.OBJECT_STATE), class_restrictions=class_restrictions, **kwargs)


class TunableStateTypeReference(TunableReference):

    def __init__(self, class_restrictions=DEFAULT, **kwargs):
        if class_restrictions is DEFAULT:
            class_restrictions = "ObjectState"
        (super().__init__)(manager=get_instance_manager(Types.OBJECT_STATE), class_restrictions=class_restrictions, **kwargs)
