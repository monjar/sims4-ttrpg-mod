# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\aspirations\aspiration_instance_manager.py
# Compiled at: 2025-06-06 01:13:17
# Size of source mod 2**32: 903 bytes
from __future__ import annotations
from aspirations.aspiration_types import AspriationType
from sims4.tuning.instanced_class_manager import InstancedClassManager
import sims4.log
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
logger = sims4.log.Logger("Aspirations")

class AspirationInstanceManager(InstancedClassManager):

    def all_whim_sets_gen(self) -> "AspriationType":
        for aspiration in self.types.values():
            if aspiration.aspiration_type == AspriationType.WHIM_SET:
                yield aspiration
