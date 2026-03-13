# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\custom_states\temporary_clone_situation.py
# Compiled at: 2025-06-06 01:13:17
# Size of source mod 2**32: 4195 bytes
import services
from event_testing.test_events import TestEvent
from sims4.tuning.instances import lock_instance_tunables
from situations.custom_states.custom_states_situation import CustomStatesSituation
from situations.situation import Situation
from situations.situation_time_jump import SituationTimeJumpSimulate

class TemporaryCloneSituation(CustomStatesSituation):
    REMOVE_INSTANCE_TUNABLES = Situation.NON_USER_FACING_REMOVE_INSTANCE_TUNABLES

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)
        self._register_test_event(TestEvent.HouseholdChanged)

    def load_situation(self):
        clone_guest_info = next(iter(self._guest_list.get_persisted_sim_guest_infos()))
        if clone_guest_info is None:
            return False
        else:
            clone_sim_info = services.sim_info_manager().get(clone_guest_info.sim_id)
            if clone_sim_info is None:
                return False
            return clone_sim_info.household.hidden or False
        if clone_sim_info.zone_id != services.current_zone_id():
            self._remove_clone_sim_info(clone_sim_info)
            return False
        return super().load_situation()

    def _destroy(self):
        zone = services.current_zone()
        if zone is not None:
            if not zone.is_zone_shutting_down:
                clone_sim = self.get_clone()
                self._remove_clone_sim_info(clone_sim)
        super()._destroy()

    def get_clone(self):
        for sim in self._situation_sims:
            return sim

        return

    def sim_left_lot(self):
        self._register_test_event(TestEvent.ObjectDestroyed)

    def handle_event(self, sim_info, event, resolver):
        if event == TestEvent.ObjectDestroyed:
            destroyed_obj = resolver.get_resolved_arg("obj")
            if destroyed_obj is self.get_clone():
                self._self_destruct()
        if event == TestEvent.HouseholdChanged:
            if resolver.event_kwargs.get("sim_removed"):
                return
            elif not self.is_sim_info_in_situation(sim_info):
                return
            sim_info.household.hidden or self._self_destruct()

    @classmethod
    def _remove_clone_sim_info(cls, clone_sim):
        if clone_sim is not None:
            if clone_sim.household.hidden:
                services.sim_info_manager().remove_permanently(clone_sim.sim_info)


lock_instance_tunables(TemporaryCloneSituation, duration=0,
  time_jump=(SituationTimeJumpSimulate()))
