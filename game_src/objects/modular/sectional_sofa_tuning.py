# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\modular\sectional_sofa_tuning.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 488 bytes
import services
from sims4.resources import Types
from sims4.tuning.tunable import TunableReference

class SectionalSofaTuning:
    SECTIONAL_SOFA_OBJECT_DEF = TunableReference(description="\n        Catalog definition for the sectional sofa object.\n        ",
      manager=(services.get_instance_manager(Types.OBJECT)))
