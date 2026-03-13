# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\traits\attraction_preference.py
# Compiled at: 2024-09-27 01:59:06
# Size of source mod 2**32: 679 bytes
from sims4.utils import constproperty
from traits.preference import Preference
from tunable_multiplier import TestedSum

class AttractionPreference(Preference):
    INSTANCE_TUNABLES = {"attraction_modifier": (TestedSum.TunableFactory(description="\n            A tested sum that will be applied towards the actor sim's attraction\n            towards the target sim.\n            "))}

    @constproperty
    def is_attraction_trait():
        return True
