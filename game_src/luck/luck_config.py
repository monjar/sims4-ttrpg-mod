# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\luck\luck_config.py
# Compiled at: 2025-07-01 00:29:16
# Size of source mod 2**32: 1267 bytes
import services, sims4
from interactions import ParticipantTypeSingle
from sims4.tuning.tunable import HasTunableFactory, AutoFactoryInit, TunableEnumEntry, TunableList, TunableReference

class LuckConfig(HasTunableFactory, AutoFactoryInit):
    FACTORY_TUNABLES = {'participant':TunableEnumEntry(description="\n            The participant whose luck we want to\n            check when calculating luck options.\n            ",
       tunable_type=ParticipantTypeSingle,
       default=(ParticipantTypeSingle.Actor)), 
     'loot_actions':TunableList(description="\n            Loots that are applied when luck has an impact in this context.\n            If you want a loot to apply when luck has an impact even outside\n            of this context, use the luck module tuning instead.\n            ",
       tunable=(TunableReference(manager=(services.get_instance_manager(sims4.resources.Types.ACTION)),
       class_restrictions=('LootActions', 'RandomWeightedLoot'),
       pack_safe=True)))}
