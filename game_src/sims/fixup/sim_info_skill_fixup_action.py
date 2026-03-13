# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\sims\fixup\sim_info_skill_fixup_action.py
# Compiled at: 2024-10-16 00:16:16
# Size of source mod 2**32: 1122 bytes
import services, sims4
from sims.fixup.sim_info_fixup_action import _SimInfoFixupAction
from sims4.tuning.tunable import Tunable, TunableReference

class _SimInfoSkillFixupAction(_SimInfoFixupAction):
    FACTORY_TUNABLES = {'skill':TunableReference(description="\n            The skill which will be assigned to the sim_info.\n            ",
       manager=(services.get_instance_manager(sims4.resources.Types.STATISTIC)),
       class_restrictions=('Skill', )), 
     'initial_level':Tunable(description="\n            The initial level at which to assign the skill.\n            ",
       tunable_type=int,
       default=1)}

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)

    def __call__(self, sim_info):
        sim_info.commodity_tracker.set_user_value(self.skill, self.initial_level)
