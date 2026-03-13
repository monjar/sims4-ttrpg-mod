# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\zone_modifier\zone_modifier_tuning.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 1300 bytes
import services, sims4
from sims4.tuning.tunable import TunableMapping, TunableHouseDescription, TunableList, TunableReference
from sims4.tuning.tunable_base import ExportModes
from zone_modifier.zone_modifier import ZoneModifier

class ZoneModifierTuning:
    INITIAL_ZONE_MODIFIERS = TunableMapping(description="\n        A mapping of HouseDescription to zone modifiers the lot with that\n        HouseDescription should have.\n        ",
      key_type=TunableHouseDescription(description="\n            The lot with this HouseDescription will have the tuned ZoneModifiers.\n            ",
      pack_safe=True),
      value_type=TunableList(description="\n            The list of ZoneModifiers to give to the lot with the corresponding\n            HouseDescription.\n            ",
      tunable=TunableReference(manager=(services.get_instance_manager(sims4.resources.Types.ZONE_MODIFIER)),
      class_restrictions=('ZoneModifier', ),
      pack_safe=True)),
      tuple_name="InitialZoneModifiersMapping",
      export_modes=(ExportModes.All))
