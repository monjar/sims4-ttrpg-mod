# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\server\online_tests.py
# Compiled at: 2025-02-19 17:27:16
# Size of source mod 2**32: 6329 bytes
from cas.cas import is_online_entitled
from event_testing.results import TestResult
from event_testing.test_base import BaseTest
from caches import cached_test
from sims4.tuning.tunable import HasTunableSingletonFactory, AutoFactoryInit, Tunable, TunableEnumEntry, TunableEntitlement, TunableVariant
import mtx, server.config_service, services

class IsLiveEventActive(HasTunableSingletonFactory, AutoFactoryInit, BaseTest):
    FACTORY_TUNABLES = {"event_id": (Tunable(description="\n            The string associated with the live event to be tested. If that\n            live event is active, this test will return True.\n            ",
                   tunable_type=str,
                   default="Undefined"))}

    def get_expected_args(self):
        return {}

    @cached_test
    def __call__(self):
        if not services.is_event_enabled(self.event_id):
            return TestResult(False, "Event is not active.", tooltip=(self.tooltip))
        return TestResult.TRUE


class IsOnlineTest(HasTunableSingletonFactory, AutoFactoryInit, BaseTest):
    FACTORY_TUNABLES = {"negate": (Tunable(description="\n            If checked the test will pass if the user is not online.\n            ",
                 tunable_type=bool,
                 default=False))}

    def get_expected_args(self):
        return {}

    @cached_test
    def __call__(self):
        if is_online_entitled():
            if self.negate:
                return TestResult(False, "IsOnlineTest is looking for the user to be not online, but they are.",
                  tooltip=(self.tooltip))
            return TestResult.TRUE
        else:
            if self.negate:
                return TestResult.TRUE
            return TestResult(False, "IsOnlineTest is looking for the user to be online, but they are.",
              tooltip=(self.tooltip))


class IsEntitledTest(HasTunableSingletonFactory, AutoFactoryInit, BaseTest):
    FACTORY_TUNABLES = {'negate':Tunable(description="\n            If checked the test will pass if the user is not entitled.\n            ",
       tunable_type=bool,
       default=False), 
     'entitlement':TunableEntitlement(description="\n            Entitlement to check against.\n            ")}

    def get_expected_args(self):
        return {}

    @cached_test
    def __call__(self):
        if mtx.has_entitlement(self.entitlement):
            if self.negate:
                return TestResult(False, "IsOnlineTest is looking for the user to be not online, but they are.",
                  tooltip=(self.tooltip))
        elif self.negate:
            return TestResult.TRUE
        return TestResult(False, "IsOnlineTest is looking for the user to be online, but they are.",
          tooltip=(self.tooltip))
        return TestResult.TRUE


class ContentModeTest(HasTunableSingletonFactory, AutoFactoryInit, BaseTest):
    FACTORY_TUNABLES = {"mode": (TunableEnumEntry(description="\n            Test returns true if the mode matches this enum.\n            ",
               tunable_type=(server.config_service.ContentModes),
               default=(server.config_service.ContentModes.PRODUCTION)))}

    def get_expected_args(self):
        return {}

    @cached_test
    def __call__(self):
        current_mode = services.config_service().content_mode
        if current_mode != self.mode:
            return TestResult(False, "Current content mode in the ConfigService does not allow this interaction.", tooltip=(self.tooltip))
        return TestResult.TRUE


class AccountGameplayDataTest(HasTunableSingletonFactory, AutoFactoryInit, BaseTest):
    FACTORY_TUNABLES = {'negate':Tunable(description="\n            If checked the test will pass if the value doesn't match.\n            ",
       tunable_type=bool,
       default=False), 
     'name':Tunable(description="\n            The variable name.\n            ",
       tunable_type=str,
       default=None), 
     'value':Tunable(tunable_type=str,
       default=None)}

    def get_expected_args(self):
        return {}

    @cached_test
    def __call__(self):
        account = services.account_service().get_current_account()
        if account is None:
            return TestResult(False, "Account data not loaded yet.", tooltip=(self.tooltip))
        value = account.get_gameplay_value(self.name)
        if value is None:
            if self.negate:
                return TestResult.TRUE
            return TestResult(False, "No matching value saved in account data.", tooltip=(self.tooltip))
        if self.negate:
            if self.value != value:
                return TestResult.TRUE
            return TestResult(False, "The value matches account data.", tooltip=(self.tooltip))
        if self.value == value:
            return TestResult.TRUE
        return TestResult(False, "The value doesn't match account data.", tooltip=(self.tooltip))
