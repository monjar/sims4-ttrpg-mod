# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\live_events\live_event_dialogs.py
# Compiled at: 2025-06-06 01:13:17
# Size of source mod 2**32: 1164 bytes
import sims4.resources
from sims4.tuning.tunable import TunableMapping, Tunable
from ui.ui_dialog_notification import UiDialogNotification
logger = sims4.log.Logger("Live Event Dialogs", default_owner="dplourde")

class LiveEventDialogs:
    REWARD_NOTIFICATIONS = TunableMapping(description="\n        Mapping of LiveEvent Ids to the TNS dialog to display when a new reward has become available.\n        To find Live Event Id:\n            1. Check AMP.\n            2. Run `liveevents.list_events` console command.\n            3. Open LiveEventUI and run `ui.liveEvents.current_event_details` console command.\n        ",
      key_type=Tunable(description="\n            LiveEventId.\n            ",
      tunable_type=str,
      default=""),
      value_type=UiDialogNotification.TunableFactory(description="\n            TNS dialog to display when a new reward has become available.\n            "),
      key_name="event_id",
      value_name="notification")
