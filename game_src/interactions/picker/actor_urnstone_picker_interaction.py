# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\picker\actor_urnstone_picker_interaction.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1099 bytes
from interactions.base.picker_interaction import ObjectPickerInteraction
from sims.ghost import Ghost
from sims4.utils import flexmethod

class ActorsUrnstonePickerMixin:

    @flexmethod
    def _get_objects_gen(cls, inst, target, context, **kwargs):
        yield Ghost.get_urnstone_for_sim_id(context.sim.sim_id)


class ActorUrnstonePickerInteraction(ActorsUrnstonePickerMixin, ObjectPickerInteraction):
    return
