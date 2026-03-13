# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\utils\clone_sim_info_name_generator.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 2116 bytes
from sims.sim_spawner import SimSpawner
from sims4.tuning.tunable import HasTunableSingletonFactory, TunableVariant
from sims4.tuning.tunable import AutoFactoryInit

class CloneSimInfoNameGeneratorBase(HasTunableSingletonFactory, AutoFactoryInit):

    def get_first_name(self, source_sim_info):
        return

    def get_last_name(self, source_sim_info):
        return


class CloneSimInfoFromSourceNameGenerator(CloneSimInfoNameGeneratorBase):

    def get_first_name(self, source_sim_info):
        return source_sim_info._base.first_name

    def get_last_name(self, source_sim_info):
        return source_sim_info._base.last_name


class CloneSimInfoRandomNameGenerator(CloneSimInfoNameGeneratorBase):

    def get_first_name(self, source_sim_info):
        return SimSpawner.get_random_first_name(source_sim_info.gender, source_sim_info.species)

    def get_last_name(self, source_sim_info):
        return SimSpawner.get_random_last_name(source_sim_info.gender, source_sim_info.species)


class TunableCloneSimInfoNameGeneratorVariant(TunableVariant):

    def __init__(self, *args, **kwargs):
        (super().__init__)(args, random=CloneSimInfoRandomNameGenerator.TunableFactory(), 
         from_source=CloneSimInfoFromSourceNameGenerator.TunableFactory(), **kwargs)
