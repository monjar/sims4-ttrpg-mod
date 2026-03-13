# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\small_business\small_business_debug.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 1017 bytes
import services
from objects.components import sim_visualizer_component
from objects.components.sim_visualizer_enum import SimVisualizerFlag

def update_small_business_situation_debug_visualizer(sim):
    if False:
        if sim_visualizer_component.is_enabled(SimVisualizerFlag.SMALL_BUSINESS_SATISFACTION):
            if sim:
                sim.update_visualizer_for_flag(SimVisualizerFlag.SMALL_BUSINESS_SATISFACTION)


def update_small_business_reviews_debug_visualizer(sim_id):
    if False:
        if sim_visualizer_component.is_enabled(SimVisualizerFlag.SMALL_BUSINESS_REVIEWS):
            owner_sim_info = services.sim_info_manager().get(sim_id)
            sim = owner_sim_info.get_sim_instance()
            if sim:
                sim.update_visualizer_for_flag(SimVisualizerFlag.SMALL_BUSINESS_REVIEWS)
