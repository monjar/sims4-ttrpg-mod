# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\custom_states\ambient_sim_specific_custom_state_situation.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1103 bytes
from situations.base_situation import _RequestUserData
from situations.bouncer.bouncer_types import BouncerRequestPriority
from situations.bouncer.specific_sim_request_factory import SpecificSimRequestFactory
from situations.custom_states.custom_states_situation import CustomStatesSituation

class AmbientSimSpecificCustomStatesSituation(CustomStatesSituation):

    def _issue_requests(self):
        request = SpecificSimRequestFactory(self, _RequestUserData(), self.default_job(), BouncerRequestPriority.EVENT_DEFAULT_JOB, self.exclusivity, self._guest_list.host_sim_id)
        self.manager.bouncer.submit_request(request)
