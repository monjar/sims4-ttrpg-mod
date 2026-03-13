# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\carry\be_carried_posture.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 1378 bytes
from postures.posture import Posture
from postures.posture_animation_data import AnimationDataByActorAndTargetSpecies
from sims4.tuning.instances import lock_instance_tunables
from sims4.tuning.tunable_base import GroupNames
from sims4.utils import classproperty
import sims4.log
logger = sims4.log.Logger("Carry", default_owner="amwu")

class BeCarriedPosture(Posture):
    INSTANCE_TUNABLES = {"_animation_data": (AnimationDataByActorAndTargetSpecies.TunableFactory(tuning_group=(GroupNames.ANIMATION)))}

    @classmethod
    def get_animation_target_species(cls, species):
        return cls._animation_data.get_animation_target_species(species)

    @classproperty
    def is_be_carried_posture(cls):
        return True


lock_instance_tunables(BeCarriedPosture, _supports_carry=False)
