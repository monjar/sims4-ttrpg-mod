# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\situations\situation_phase.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1553 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from date_and_time import TimeSpan
    from typing import *
from date_and_time import create_time_span

class SituationPhase:

    def __init__(self, job_list, exit_conditions, duration: "int") -> "None":
        self._job_list = job_list
        self._exit_conditions = exit_conditions
        self._duration = create_time_span(minutes=duration)

    def jobs_gen(self):
        for job, role in self._job_list.items():
            yield (
             job, role)

    def exit_conditions_gen(self):
        for ec in self._exit_conditions:
            yield ec

    def get_duration(self) -> "TimeSpan":
        return self._duration
