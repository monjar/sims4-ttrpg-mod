# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\live_events\live_event_telemetry.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 1595 bytes
import enum, sims4.telemetry, telemetry_helper
TELEMETRY_GROUP_AB_TESTS = "ABTE"
TELEMETRY_HOOK_AB_TEST_DIALOG = "ABDG"
TELEMETRY_FIELD_AB_TEST_NAME = "test"
TELEMETRY_FIELD_DIALOG_RESPONSE = "dres"
ab_test_telemetry_writer = sims4.telemetry.TelemetryWriter(TELEMETRY_GROUP_AB_TESTS)

class LiveEventSource(enum.Int):
    NONE = 0
    AUTOMATIC = 1
    MAIN_MENU = 2
    NOTIFICATION_DIALOG = 3
    SITUATION_DISPLAY = 4
    TNS = 5


class LiveEventTelemetry:

    @staticmethod
    def send_live_event_dialog_telemetry(test_name, sim_info, dialog_response):
        with telemetry_helper.begin_hook(ab_test_telemetry_writer, TELEMETRY_HOOK_AB_TEST_DIALOG, sim_info=sim_info) as hook:
            hook.write_string(TELEMETRY_FIELD_AB_TEST_NAME, test_name.name)
            hook.write_enum(TELEMETRY_FIELD_DIALOG_RESPONSE, dialog_response)
