# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\world\lot_utils.py
# Compiled at: 2024-10-16 00:16:17
# Size of source mod 2**32: 2466 bytes
import services
from audio.primitive import play_tunable_audio
from world.travel_tuning import TravelTuning
from world.lot_tuning import LotTuningMaps

def play_lot_entry_audio_sting():
    if services.narrative_service().should_suppress_travel_sting():
        return
    lot_tuning = LotTuningMaps.get_lot_tuning()
    lot_tuning_audio_sting = None
    tunable_audio_sting = None
    if services.sim_info_manager().has_any_traveled_sims:
        if lot_tuning is not None:
            lot_tuning_audio_sting = lot_tuning.travel_audio_sting or lot_tuning.audio_sting
        tunable_audio_sting = lot_tuning_audio_sting or TravelTuning.TRAVEL_SUCCESS_AUDIO_STING
    else:
        if lot_tuning is not None and lot_tuning.audio_sting is not None:
            tunable_audio_sting = lot_tuning.audio_sting
        else:
            for sim_info in services.active_household():
                sim_reincarnation_data = sim_info.reincarnation_data
                if sim_reincarnation_data is not None and not sim_reincarnation_data.has_shown_reincarnation_animation:
                    break
            else:
                tunable_audio_sting = TravelTuning.NEW_GAME_AUDIO_STING

            if tunable_audio_sting:
                play_tunable_audio(tunable_audio_sting)
