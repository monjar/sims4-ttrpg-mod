# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\visiting\stay_the_night_situation.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 3375 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from date_and_time import TimeSpan
    from typing import *
from situations.situation_complex import SituationState, SituationStateData
from situations.visiting.visiting_situation_common import VisitingNPCSituation
import services, sims4.tuning.instances, sims4.tuning.tunable, situations.bouncer, tunable_time

class StayTheNightSituation(VisitingNPCSituation):
    INSTANCE_TUNABLES = {'invited_job':sims4.tuning.tunable.TunableTuple(situation_job=(sims4.tuning.tunable.TunableReference(description="\n                        The situation job for the sim spending the night.\n                        ",
       manager=(services.get_instance_manager(sims4.resources.Types.SITUATION_JOB)),
       class_restrictions=('SituationJob', ))),
       staying_role_state=(sims4.tuning.tunable.TunableReference(description="\n                        The role state for the sim spending the night.\n                        ",
       manager=(services.get_instance_manager(sims4.resources.Types.ROLE_STATE)),
       class_restrictions=('RoleState', )))), 
     'when_to_leave':tunable_time.TunableTimeOfDay(description="\n            The time of day for the invited sim to leave.\n            ",
       default_hour=7)}

    @classmethod
    def _states(cls):
        return (SituationStateData(1, _StayState),)

    @classmethod
    def _get_tuned_job_and_default_role_state_tuples(cls):
        return [(cls.invited_job.situation_job, cls.invited_job.staying_role_state)]

    @classmethod
    def default_job(cls):
        return cls.invited_job.situation_job

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)
        self._start_time = None

    def start_situation(self):
        super().start_situation()
        self._start_time = services.time_service().sim_now
        self._change_state(_StayState())

    def _get_duration(self) -> "TimeSpan":
        if self._seed.duration_override is not None:
            return self._seed.duration_override
        time_span = self._start_time.time_till_next_day_time(self.when_to_leave)
        return time_span


sims4.tuning.instances.lock_instance_tunables(StayTheNightSituation, exclusivity=(situations.bouncer.bouncer_types.BouncerExclusivityCategory.VISIT),
  creation_ui_option=(situations.situation_types.SituationCreationUIOption.NOT_AVAILABLE),
  duration=0,
  _implies_greeted_status=True)

class _StayState(SituationState):
    return
