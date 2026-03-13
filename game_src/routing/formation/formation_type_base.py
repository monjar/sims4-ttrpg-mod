# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\routing\formation\formation_type_base.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 3656 bytes
from interactions.constraints import ANYWHERE
from sims4.tuning.tunable import HasTunableFactory, AutoFactoryInit
from sims4.utils import classproperty
import enum, sims4.math

class FormationRoutingType(enum.Int, export=False):
    NONE = 0
    FOLLOW = ...
    PAIRED = ...
    PAIRED_HORSE = ...


class FormationTypeBase(HasTunableFactory, AutoFactoryInit):

    def __init__(self, master, slave, formation_cls, *args, **kwargs):
        (super().__init__)(*args, **kwargs)
        self._master = master
        self._slave = slave
        self._formation_cls = formation_cls

    def set_formation_offset_index(self, index):
        raise NotImplementedError

    @classproperty
    def routing_type():
        return FormationRoutingType.NONE

    @property
    def master(self):
        return self._master

    @property
    def slave(self):
        return self._slave

    @property
    def slave_attachment_type(self):
        return Routing_pb2.SlaveData.SLAVE_NONE

    @staticmethod
    def get_max_slave_count(tuned_factory):
        return sims4.math.MAX_INT32

    @property
    def offset(self):
        return sims4.math.Vector3.ZERO()

    @property
    def route_length_minimum(self):
        return 0

    def attachment_info_gen(self):
        return
        if False:
            yield None

    def on_add(self):
        return

    def on_release(self, sim):
        return

    def on_master_route_start(self):
        return

    def on_master_route_end(self):
        return

    def get_routing_slave_constraint(self):
        return ANYWHERE

    def should_slave_for_path(self, path):
        return True

    def build_routing_slave_pb(self, slave_pb, path=None):
        return

    def update_slave_position(self, master_transform, master_orientation, routing_surface, distribute=True, path=None, canceled=False):
        return
