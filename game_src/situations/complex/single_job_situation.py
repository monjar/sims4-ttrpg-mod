# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\complex\single_job_situation.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 2078 bytes
import services, sims4
from sims4.tuning.tunable import TunableTuple, TunableReference
from situations.situation import Situation
from situations.situation_complex import SituationComplexCommon, SituationState, SituationStateData

class SingleJobSituation(SituationComplexCommon):
    INSTANCE_TUNABLES = {"job": (TunableTuple(description="\n            The job and role which the career Sim is placed into.\n            ",
              situation_job=TunableReference(description="\n                A reference to a SituationJob that can be performed at this Situation.\n                ",
              manager=(services.get_instance_manager(sims4.resources.Types.SITUATION_JOB)),
              class_restrictions=('SituationJob', )),
              role_state=TunableReference(description="\n                A role state the Sim assigned to the job will perform.\n                ",
              manager=(services.get_instance_manager(sims4.resources.Types.ROLE_STATE)),
              class_restrictions=('RoleState', ))))}
    REMOVE_INSTANCE_TUNABLES = Situation.NON_USER_FACING_REMOVE_INSTANCE_TUNABLES

    @classmethod
    def _states(cls):
        return (SituationStateData(1, SingleJobSituationState),)

    @classmethod
    def _get_tuned_job_and_default_role_state_tuples(cls):
        return [(cls.job.situation_job, cls.job.role_state)]

    @classmethod
    def default_job(cls):
        return cls.job.situation_job

    def start_situation(self):
        super().start_situation()
        self._change_state(SingleJobSituationState())


class SingleJobSituationState(SituationState):
    return
