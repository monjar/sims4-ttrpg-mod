# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\weather\weather_picker_tuning.py
# Compiled at: 2024-09-27 01:59:06
# Size of source mod 2**32: 521 bytes
import services, sims4.resources
from sims4.tuning.tunable import TunablePackSafeReference

class WeatherPickerTuning:
    WEATHER_AFFORDANCE = TunablePackSafeReference(description="\n        The weather affordance to run \n        ",
      manager=(services.get_instance_manager(sims4.resources.Types.INTERACTION)),
      class_restrictions="SuperInteraction")
