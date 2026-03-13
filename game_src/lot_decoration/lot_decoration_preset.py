# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\lot_decoration\lot_decoration_preset.py
# Compiled at: 2024-10-16 00:16:16
# Size of source mod 2**32: 2299 bytes
from interactions.utils.display_mixin import get_display_mixin
from lot_decoration.lot_decoration_enums import DecorationLocation
from sims4.tuning.instances import HashedTunedInstanceMetaclass
from sims4.tuning.tunable import TunableMapping, TunableEnumEntry, TunableDecoTrim, Tunable
from sims4.tuning.tunable_base import ExportModes
import services, sims4

class LotDecorationPreset(get_display_mixin(has_icon=True, has_description=True, has_tooltip=True, has_secondary_icon=True,
  export_modes=(ExportModes.All)), metaclass=HashedTunedInstanceMetaclass, manager=services.get_instance_manager(sims4.resources.Types.LOT_DECORATION_PRESET)):
    INSTANCE_TUNABLES = {"location_content": (TunableMapping(description="\n            A mapping of location to the content available for that location.\n            ",
                           key_type=TunableEnumEntry(description="\n                Location with available content.\n                ",
                           tunable_type=DecorationLocation,
                           default=(DecorationLocation.FOUNDATIONS)),
                           value_type=TunableMapping(description="\n                A mapping of decoration trim to the weight of that trim\n                versus other trims available for this location.\n                ",
                           key_type=(TunableDecoTrim()),
                           value_type=Tunable(description="\n                    The weight of the respective trim versus other trims\n                    in the same location.\n                    ",
                           default=1.0,
                           tunable_type=float),
                           tuple_name="TrimWeightKeyValue"),
                           tuple_name="LocationContentKeyValue",
                           export_modes=(ExportModes.All)))}
