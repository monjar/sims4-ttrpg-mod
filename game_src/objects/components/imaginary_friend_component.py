# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\objects\components\imaginary_friend_component.py
# Compiled at: 2025-09-17 22:18:00
# Size of source mod 2**32: 1953 bytes
from __future__ import annotations
import services
from objects.components import Component, types
from sims4.tuning.tunable import HasTunableFactory

class ImaginaryFriendComponent(Component, HasTunableFactory, component_name=types.IMAGINARY_FRIEND_COMPONENT):

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)

    def on_remove(self) -> "None":
        imaginary_friend_service = services.get_imaginary_friend_service()
        if imaginary_friend_service is not None:
            doll_obj = self.owner
            if doll_obj is not None:
                ownable_component = doll_obj.get_component(types.OWNABLE_COMPONENT)
                if ownable_component is not None:
                    child_owner_id = ownable_component.get_sim_owner_id()
                    if child_owner_id is not None:
                        imaginary_friend_sim_info = doll_obj.get_stored_sim_info()
                        if imaginary_friend_sim_info is not None:
                            if imaginary_friend_sim_info.get_sim_instance() is not None:
                                imaginary_friend_service.dismiss_imaginary_friend(child_owner_id, immediate=True)
                            imaginary_friend_service.remove_imaginary_friend(imaginary_friend_sim_info.sim_id)
