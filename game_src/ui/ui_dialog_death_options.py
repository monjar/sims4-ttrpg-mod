# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\ui\ui_dialog_death_options.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 875 bytes
from protocolbuffers import Dialog_pb2
from ui.ui_dialog import UiDialog
import sims4.log
logger = sims4.log.Logger("UI Dialog Death Options", default_owner="myakubek")

class UiDialogDeathOptions(UiDialog):

    def __init__(self, *args, **kwargs):
        (super().__init__)(*args, **kwargs)
        self._dialog_type = Dialog_pb2.UiDialogMessage.DEATH_OPTIONS

    def build_msg(self, **kwargs):
        msg = (super().build_msg)(**kwargs)
        msg.dialog_type = self._dialog_type
        return msg
