# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\story_progression\story_progression_actions\story_progression_action_relationship.py
# Compiled at: 2025-10-28 19:46:59
# Size of source mod 2**32: 5927 bytes
from __future__ import annotations
import services, sims4.log
from interactions import ParticipantTypeSavedStoryProgressionSim, ParticipantTypeSavedStoryProgressionString
from sims.global_gender_preference_tuning import GenderPreferenceType
from sims4.resources import Types
from sims4.tuning.tunable import TunableReference, OptionalTunable, TunableEnumEntry, TunableTuple, Tunable
from story_progression.story_progression_actions.story_progression_action_base import BaseSimStoryProgressionAction
from story_progression.story_progression_enums import StoryType
from story_progression.story_progression_result import StoryProgressionResult, StoryProgressionResultType
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
logger = sims4.log.Logger("Story Progression Actions")

class RelationshipModifiedStoryProgressionAction(BaseSimStoryProgressionAction):
    FACTORY_TUNABLES = {'store_relationship_bit_name':TunableTuple(description="\n            Store the bit name of the tuned relationship track between\n            the Sims in this Chapter.\n            ",
       track=(TunableReference(description="\n                The relationship track to look for the bit name of.\n                ",
       manager=(services.get_instance_manager(Types.STATISTIC)),
       class_restrictions=('RelationshipTrack', ))),
       participant_type=(TunableEnumEntry(description="\n                Participant type to store the track bit name as.\n                ",
       tunable_type=ParticipantTypeSavedStoryProgressionString,
       default=(ParticipantTypeSavedStoryProgressionString.SavedStoryProgressionString1)))), 
     'store_partner_sim':OptionalTunable(description="\n            If tuned, stores the partner Sim as the tuned participant.\n            ",
       tunable=(TunableEnumEntry(tunable_type=ParticipantTypeSavedStoryProgressionSim,
       default=(ParticipantTypeSavedStoryProgressionSim.SavedStoryProgressionSim1)))), 
     'ensure_romantic_compatibility':Tunable(description='\n            If enabled, we will test that the sim\'s "attracted genders" are compatible with each other.\n            ',
       tunable_type=bool,
       default=False)}

    def _run_story_progression_action(self) -> "StoryProgressionResult":
        if self._owner_arc.arc_type != StoryType.MULTI_SIM_BASED:
            return StoryProgressionResult(StoryProgressionResultType.FAILED_ACTION, "RelationshipModifiedStoryProgressionAction requires a Multi-Sim Arc.")
        else:
            sim_info_a = self._owner_arc.sim_info
            sim_id_b = self._owner_arc.retrieve_participant(ParticipantTypeSavedStoryProgressionSim.SavedStoryProgressionSim1)
            if sim_id_b is None:
                return StoryProgressionResult(StoryProgressionResultType.FAILED_ACTION, "RelationshipModified Action does not have enough Sims to run.")
            sim_info_b = services.sim_info_manager().get(sim_id_b)
            if not services.relationship_service().has_relationship_track(sim_info_a.id, sim_info_b.id, self.store_relationship_bit_name.track):
                return StoryProgressionResult(StoryProgressionResultType.FAILED_ACTION, "RelTrack {} not found between {} and {}.", self.store_relationship_bit_name.track, sim_info_a, sim_info_b)
            if not self.ensure_romantic_compatibility or sim_info_b.gender not in sim_info_a.get_attracted_genders(GenderPreferenceType.ROMANTIC) or sim_info_a.gender not in sim_info_b.get_attracted_genders(GenderPreferenceType.ROMANTIC):
                return StoryProgressionResult(StoryProgressionResultType.FAILED_ACTION, "Romantic preference missmatch between {} and {}", sim_info_a, sim_info_b)
        return StoryProgressionResult(StoryProgressionResultType.SUCCESS_MAKE_HISTORICAL)

    def _save_participants(self):
        super()._save_participants()
        sim_id_a = self._owner_arc.sim_info.id
        sim_id_b = self._owner_arc.retrieve_participant(ParticipantTypeSavedStoryProgressionSim.SavedStoryProgressionSim1)
        if sim_id_b is None:
            logger.error("RelationshipModified Action does not have enough Sims to run.")
        track = services.relationship_service().get_relationship_track(sim_id_a, sim_id_b, self.store_relationship_bit_name.track)
        self._owner_arc.store_participant(self.store_relationship_bit_name.participant_type, track.get_active_bit_by_value().display_name())
        if self.store_partner_sim:
            if not self._owner_arc.has_participant(self.store_partner_sim, sim_id_b):
                self._owner_arc.store_participant(self.store_partner_sim, sim_id_b)
