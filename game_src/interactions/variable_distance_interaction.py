# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\interactions\variable_distance_interaction.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 1232 bytes
from animation import animation_constants
from interactions.social.social_super_interaction import SocialSuperInteraction

class VariableDistanceInteraction(SocialSuperInteraction):

    def setup_asm_default(self, asm, *args, **kwargs):
        result = (super().setup_asm_default)(asm, *args, **kwargs)
        if not result:
            return result
        else:
            if not asm.set_actor_parameter("x", self.sim, animation_constants.ASM_INITIAL_TRANSLATION, self.sim.position):
                return False
            elif not asm.set_actor_parameter("x", self.sim, animation_constants.ASM_INITIAL_ORIENTATION, self.sim.orientation):
                return False
            return asm.set_actor_parameter("x", self.sim, animation_constants.ASM_TARGET_TRANSLATION, self.target.position) or False
            return asm.set_actor_parameter("x", self.sim, animation_constants.ASM_TARGET_ORIENTATION, self.target.orientation) or False
        return True
