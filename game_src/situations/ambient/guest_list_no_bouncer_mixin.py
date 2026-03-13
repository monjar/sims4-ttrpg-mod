# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\ambient\guest_list_no_bouncer_mixin.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 3895 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from filters.tunable import TunableAggregateFilter
    from sims4.tuning.tunable import TunableMapping, TunableSet
    from situations.situation_job import SituationJob
    from typing import *
import itertools
from situations.bouncer.bouncer_types import RequestSpawningOption
from situations.situation_guest_list import SituationGuestList, SituationGuestInfo
import services

class AmbientSituationGuestListNoBouncerMixin:

    @staticmethod
    def create_guest_list(jobs, job_mapping, tags, group_filter, gsi_name):
        guest_list = SituationGuestList(invite_only=True)
        situation_manager = services.get_zone_situation_manager()
        instanced_sim_ids = [sim.sim_info.id for sim in services.sim_info_manager().instanced_sims_gen()]
        household_sim_ids = [sim_info.id for sim_info in services.active_household().sim_info_gen()]
        auto_fill_situation_blacklist = set()
        for job in jobs:
            auto_fill_situation_blacklist.update(situation_manager.get_auto_fill_blacklist(sim_job=job))

        situation_sims = set()
        for situation in situation_manager.get_situations_by_tags(tags):
            situation_sims.update(situation.invited_sim_ids)

        blacklist_sim_ids = set(itertools.chain(situation_sims, instanced_sim_ids, household_sim_ids, auto_fill_situation_blacklist))
        filter_results = services.sim_filter_service().submit_matching_filter(sim_filter=group_filter, allow_yielding=False,
          blacklist_sim_ids=blacklist_sim_ids,
          gsi_source_fn=gsi_name)
        if not filter_results:
            return
        if len(filter_results) != group_filter.get_filter_count():
            return
        for result in filter_results:
            job = job_mapping.get(result.tag, None)
            if job is None:
                continue
            guest_list.add_guest_info(SituationGuestInfo(result.sim_info.sim_id, job, RequestSpawningOption.DONT_CARE, job.sim_auto_invite_allow_priority))

        return guest_list
