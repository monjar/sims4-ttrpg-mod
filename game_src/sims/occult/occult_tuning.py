# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\sims\occult\occult_tuning.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 562 bytes
import services, sims4
from sims4.tuning.tunable import TunableReference

class OccultTuning:
    NO_OCCULT_TRAIT = TunableReference(description="\n        The trait that indicates a sim has no occult type.\n        ",
      manager=(services.get_instance_manager(sims4.resources.Types.TRAIT)),
      class_restrictions=('Trait', ))
