# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\visiting\keyholder_visiting_situation.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 2728 bytes
import services
from sims4.tuning.instances import lock_instance_tunables
from sims4.tuning.tunable_base import GroupNames
from situations.situation import Situation
from situations.situation_complex import SituationStateData
from situations.situation_types import SituationCreationUIOption
from situations.visiting.visiting_situation_common import VisitingNPCSituation
import role.role_state, sims4.tuning.tunable, situations.bouncer.bouncer_types, situations.situation_complex

class KeyholderVisitSituationState(situations.situation_complex.SituationState):
    return


class KeyholderVisitSituation(VisitingNPCSituation):
    INSTANCE_TUNABLES = {"greeted_keyholder_sims": (sims4.tuning.tunable.TunableTuple(situation_job=sims4.tuning.tunable.TunableReference(description="\n                    The job given to keyholders in the visiting situation.\n                    ",
                                 manager=(services.get_instance_manager(sims4.resources.Types.SITUATION_JOB)),
                                 class_restrictions=('SituationJob', )),
                                 role_state=sims4.tuning.tunable.TunableReference(description="\n                    The role state given to keyholders in the visiting situation.\n                    ",
                                 manager=(services.get_instance_manager(sims4.resources.Types.ROLE_STATE)),
                                 class_restrictions=('RoleState', )),
                                 tuning_group=(GroupNames.ROLES)))}
    REMOVE_INSTANCE_TUNABLES = Situation.NON_USER_FACING_REMOVE_INSTANCE_TUNABLES

    @classmethod
    def _states(cls):
        return (SituationStateData(1, KeyholderVisitSituationState),)

    @classmethod
    def _get_tuned_job_and_default_role_state_tuples(cls):
        return [(cls.greeted_npc_sims.situation_job, cls.greeted_npc_sims.role_state)]

    @classmethod
    def default_job(cls):
        return cls.greeted_npc_sims.situation_job

    def start_situation(self):
        super().start_situation()
        self._change_state(KeyholderVisitSituationState())


lock_instance_tunables(KeyholderVisitSituation, exclusivity=(situations.bouncer.bouncer_types.BouncerExclusivityCategory.VISIT),
  creation_ui_option=(SituationCreationUIOption.NOT_AVAILABLE),
  _implies_greeted_status=True)
