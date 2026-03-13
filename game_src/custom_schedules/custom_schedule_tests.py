# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\custom_schedules\custom_schedule_tests.py
# Compiled at: 2025-09-17 22:18:00
# Size of source mod 2**32: 2059 bytes
import services
from event_testing.test_base import BaseTest
from event_testing.results import TestResult
from interactions import ParticipantType
from sims4.tuning.tunable import HasTunableSingletonFactory, AutoFactoryInit

class GetawayIsAffordanceEncouragedTest(HasTunableSingletonFactory, AutoFactoryInit, BaseTest):
    FACTORY_TUNABLES = {}

    def get_expected_args(self):
        return {'subjects':ParticipantType.Actor, 
         'affordance':ParticipantType.Affordance}

    def __call__(self, subjects=(), affordance=None) -> TestResult:
        subject = next(iter(subjects), None)
        if subject is None:
            return TestResult(False, "Subject not found for getaway encouragement test.", tooltip=(self.tooltip))
        elif affordance is None:
            return TestResult(False, "No affordance to test.", tooltip=(self.tooltip))
        custom_schedule_service = services.custom_schedule_service()
        if custom_schedule_service is None:
            return TestResult(False, "Custom schedule service is inactive.", tooltip=(self.tooltip))
        schedule = custom_schedule_service.get_active_schedule()
        if schedule is None:
            return TestResult(False, "No schedule is active.", tooltip=(self.tooltip))
        return schedule.get_sim_assignment_from_time_slot(subject.id) or TestResult(False, "Subject not participating in active schedule.", tooltip=(self.tooltip))
        affordance_set = set(affordance.affordances)
        if all((not affordance_set.intersection(affordance_list) for affordance_list in schedule.get_sim_assignment_affordances_gen(subject.id))):
            return TestResult(False, "Affordance not in assignment's list of affordances.", tooltip=(self.tooltip))
        return TestResult.TRUE
