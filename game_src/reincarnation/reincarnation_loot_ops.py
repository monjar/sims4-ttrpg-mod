# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\reincarnation\reincarnation_loot_ops.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 837 bytes
import services, sims4
from interactions.utils.loot_basic_op import BaseLootOperation
logger = sims4.log.Logger("LootOperations")

class ReincarnationLootOp(BaseLootOperation):

    def _apply_to_subject_and_target(self, subject, target, resolver):
        if subject is None:
            logger.error("Attempting to reincarnate a None subject for participant {}. Loot: {}", self.subject, self)
            return
        else:
            subject.is_sim or logger.error("Attempting to reincarnate subject {} that is not a Sim. Loot: {}", self.subject, self)
            return
        services.get_reincarnation_service().reincarnation(subject.sim_info)
