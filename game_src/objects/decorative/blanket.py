# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\decorative\blanket.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 814 bytes
from objects.game_object import GameObject
from sims4.tuning.tunable import Tunable

class Blanket(GameObject):
    INSTANCE_TUNABLES = {"_allow_different_multi_sim_idles": (Tunable(description="\n            If True, multi-Sim postures that target this object will allow the Sim and the linked Sim to use different\n            idle animations. If False, then block idles if the Sims in the multi-Sim posture are trying to do different\n            idles.\n            ",
                                           tunable_type=bool,
                                           default=True))}

    @property
    def allow_different_multi_sim_idles(self):
        return self._allow_different_multi_sim_idles
