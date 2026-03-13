# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\social_media\social_media_multi_picker.py
# Compiled at: 2024-09-27 01:59:05
# Size of source mod 2**32: 3458 bytes
from interactions.base.multi_picker_interaction import MultiPickerInteraction
from ui.ui_dialog_multi_picker import UiMultiPicker
from ui.ui_dialog_picker import UiSimPicker
from social_media import SocialMediaPostType, SocialMediaNarrative
from sims4.tuning.tunable import TunableEnumEntry
from sims4.tuning.tunable_base import GroupNames
import services, sims4.log
logger = sims4.log.Logger("SocialMediaMultiPicker", default_owner="mbilello")

class UiSocialMediaMultiPicker(UiMultiPicker):
    FACTORY_TUNABLES = {"post_type": (TunableEnumEntry(description="\n            A SocialMediaPostType enum entry.\n            ",
                    tunable_type=SocialMediaPostType,
                    default=(SocialMediaPostType.DEFAULT),
                    tuning_group=(GroupNames.PICKERTUNING)))}

    def multi_picker_result(self, response_proto):
        social_media_service = services.get_social_media_service()
        if social_media_service is None:
            return
        narrative = SocialMediaNarrative.FRIENDLY
        post_type = self.post_type
        target_sim_id = None
        context_post = None
        for picker_result in response_proto.picker_responses:
            if picker_result.picker_id in self._picker_dialogs:
                dialog = self._picker_dialogs[picker_result.picker_id]
                dialog.pick_results(picked_results=(picker_result.choices), control_ids=(picker_result.control_ids))
            if isinstance(dialog, UiSimPicker):
                target_sim_id = dialog.get_single_result_tag()
                if target_sim_id is None:
                    logger.error("Failed to get sim in UiSocialMediaMultiPicker")
                    return
                else:
                    result_tag = dialog.get_single_result_tag()
                    if result_tag is None:
                        logger.error("Failed to get narrative in UiSocialMediaMultiPicker")
                        return
                        if not hasattr(result_tag, "context_post"):
                            narrative = result_tag.narrative
                    elif hasattr(result_tag, "context_post"):
                        context_post = result_tag.context_post

        sim_id = self.target.sim_info.sim_id if self.target is not None else None
        if sim_id is None:
            sim_id = self.target_sim.id if self.target_sim is not None else None
        if sim_id is not None:
            social_media_service.create_post(post_type, sim_id, target_sim_id, narrative, context_post)


class SocialMediaMultiPickerInteraction(MultiPickerInteraction):
    INSTANCE_TUNABLES = {"picker_dialog": (UiSocialMediaMultiPicker.TunableFactory(description="\n            The Social Media multi picker dialog.\n            ",
                        tuning_group=(GroupNames.PICKERTUNING)))}
