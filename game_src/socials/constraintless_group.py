# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\socials\constraintless_group.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 589 bytes
from interactions.constraints import Anywhere
from socials.group import SocialGroup

class ConstraintlessGroup(SocialGroup):

    @classmethod
    def make_constraint_default(cls, *args, **kwargs):
        return Anywhere()

    def _make_constraint(self, *args, **kwargs):
        return Anywhere()

    def _get_constraint(self, *args, **kwargs):
        return Anywhere()
