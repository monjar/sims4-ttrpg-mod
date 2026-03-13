# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\relationships\unidirectional_relationship_track.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 853 bytes
from __future__ import annotations
from relationships.relationship_enums import RelationshipTrackType
from relationships.relationship_track import RelationshipTrack
from sims4.utils import classproperty
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
    from protocolbuffers import Commodities_pb2

class UnidirectionalRelationshipTrack(RelationshipTrack):

    @classproperty
    def track_type(cls) -> "RelationshipTrackType":
        return RelationshipTrackType.UNIDIRECTIONAL

    def build_single_relationship_track_proto(self, relationship_track_update):
        super().build_single_relationship_track_proto(relationship_track_update)
        relationship_track_update.track_type = RelationshipTrackType.UNIDIRECTIONAL
