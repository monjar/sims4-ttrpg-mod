# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\wills\will_interactions.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 2287 bytes
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import *
    from scheduling import Timeline
from interactions.base.immediate_interaction import ImmediateSuperInteraction
from ui.ui_dialog_generic import UiDialogTextInputOkCancel
import element_utils, services

class SetWillNoteImmediateInteraction(ImmediateSuperInteraction):
    TEXT_INPUT_NOTE = "text_input_note"
    INSTANCE_TUNABLES = {"note_dialog": (UiDialogTextInputOkCancel.TunableFactory(description="\n            The dialog to enter a note for the Sim's will, to be read by the will\n            recipients upon delivery.\n            ",
                      text_inputs=(
                     TEXT_INPUT_NOTE,)))}

    def process_result(self, dialog: "UiDialogTextInputOkCancel") -> "None":
        note_string = dialog.text_input_responses.get(self.TEXT_INPUT_NOTE)
        will_service = services.get_will_service()
        if will_service is not None:
            sim_will = will_service.get_sim_will(self.sim.sim_id)
            if sim_will is not None:
                note = will_service.SIM_WILL_NOTE_TEXT(note_string)
                sim_will.set_note(note)

    def _run_interaction_gen(self, timeline: "Timeline") -> "None":

        def on_response(dialog):
            if not dialog.accepted:
                return
            self.process_result(dialog)
            sequence = self._build_outcome_sequence()
            services.time_service().sim_timeline.schedule(element_utils.build_element(sequence))

        dialog = self.note_dialog(self.sim, self.get_resolver())
        dialog.show_dialog(on_response=on_response)
        if False:
            yield None
