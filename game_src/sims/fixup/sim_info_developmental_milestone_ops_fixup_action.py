# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\sims\fixup\sim_info_developmental_milestone_ops_fixup_action.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1066 bytes
from developmental_milestones.developmental_milestone_ops import DevelopmentalMilestoneStateChangeLootOp
from event_testing.resolver import SingleSimResolver
from sims.fixup.sim_info_fixup_action import _SimInfoFixupAction
from sims4.tuning.tunable import TunableList

class _SimInfoDevelopmentalMilestoneOpsFixupAction(_SimInfoFixupAction):
    FACTORY_TUNABLES = {"developmental_milestone_state_change_list": (TunableList(description="\n            A list of Developmental Milestones State Change Ops to run on the Sim.\n            ",
                                                    tunable=(DevelopmentalMilestoneStateChangeLootOp.TunableFactory())))}

    def __call__(self, sim_info):
        resolver = SingleSimResolver(sim_info)
        for developmental_milestone_op in self.developmental_milestone_state_change_list:
            developmental_milestone_op.apply_to_resolver(resolver)
