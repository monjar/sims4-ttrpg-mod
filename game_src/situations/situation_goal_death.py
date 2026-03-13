# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\situation_goal_death.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 2147 bytes
import sims, services
from event_testing.resolver import DataResolver
from interactions import ParticipantType
from sims4.tuning.tunable_base import GroupNames
from situations.situation_goal import SituationGoal

class SituationGoalDeath(SituationGoal):
    DEATH_TYPE = "death_type"
    INSTANCE_TUNABLES = {"_goal_test": (sims.sim_info_tests.DeadTest.TunableFactory(locked_args={'subject':ParticipantType.Actor, 
                    'tooltip':None},
                     tuning_group=(GroupNames.TESTS)))}

    def __init__(self, *args, reader=None, **kwargs):
        (super().__init__)(args, reader=reader, **kwargs)
        self._death_type = None
        if reader is not None:
            self._death_type = reader.read_uint64(self.DEATH_TYPE, None)

    def setup(self):
        super().setup()
        services.get_event_manager().register(self, self._goal_test.test_events)

    def _decommision(self):
        services.get_event_manager().unregister(self, self._goal_test.test_events)
        super()._decommision()

    def create_seedling(self):
        seedling = super().create_seedling()
        writer = seedling.writer
        if self._death_type is not None:
            writer.write_uint64(self.DEATH_TYPE, self._death_type)
        return seedling

    def get_death_type_info(self):
        return self._death_type

    def _run_goal_completion_tests(self, sim_info, event, resolver):
        if not resolver(self._goal_test):
            return False
        self._death_type = sim_info.death_type
        return super()._run_goal_completion_tests(sim_info, event, resolver)
