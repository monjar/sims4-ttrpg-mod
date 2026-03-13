# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\laundry\laundry_tests.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1723 bytes
import event_testing.test_base, services
from event_testing.results import TestResult
from sims4.tuning.tunable import Tunable, AutoFactoryInit, HasTunableSingletonFactory

class LaundryHeroObjectTest(HasTunableSingletonFactory, AutoFactoryInit, event_testing.test_base.BaseTest):
    FACTORY_TUNABLES = {"invert": (Tunable(description="\n            If unchecked, test will pass if we have SP13 and hero object exists.\n            If checked, test will pass if we don't have SP13 or hero object doesn't exist.\n            ",
                 tunable_type=bool,
                 default=False))}

    def get_expected_args(self):
        return {}

    def __call__(self):
        laundry_service = services.get_laundry_service()
        if laundry_service is None:
            if self.invert:
                return TestResult.TRUE
            return TestResult(False, "Laundry service not available.", tooltip=(self.tooltip))
        if laundry_service.hero_object_exist:
            if self.invert:
                return TestResult(False, "Laundry hero object exists, but test has Invert checked.", tooltip=(self.tooltip))
            return TestResult.TRUE
        else:
            if self.invert:
                return TestResult.TRUE
            return TestResult(False, "Laundry hero object doesn't exist.", tooltip=(self.tooltip))
