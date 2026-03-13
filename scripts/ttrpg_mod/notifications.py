"""Game notification helpers — shows results via in-game popup notifications."""


def show_notification(title_str, body_str):
    """Show a notification popup to the active player."""
    try:
        import services
        from sims4.localization import LocalizationHelperTuning
        from ui.ui_dialog_notification import UiDialogNotification

        client = services.client_manager().get_first_client()
        if client is None:
            return
        sim_info = client.active_sim_info
        if sim_info is None:
            return

        notification = UiDialogNotification.TunableFactory().default(
            sim_info,
            text=lambda **_: LocalizationHelperTuning.get_raw_text(body_str),
            title=lambda **_: LocalizationHelperTuning.get_raw_text(title_str),
        )
        notification.show_dialog()
    except Exception:
        pass


def show_session_results(tone_name, outcome_name, dm_name, moodlets_by_name, progress_updates):
    """
    Show a full session results notification.

    Args:
        tone_name: string name of the session tone
        outcome_name: string name of the outcome
        dm_name: name of the Game Master
        moodlets_by_name: dict of {sim_name: [moodlet_description_strings]}
        progress_updates: dict of {sim_name: new_progress_value}
    """
    lines = []
    lines.append('Tone: {}  |  Outcome: {}'.format(tone_name, outcome_name))
    lines.append('Game Master: {}'.format(dm_name))
    lines.append('')

    for sim_name, moodlet_list in moodlets_by_name.items():
        if moodlet_list:
            lines.append('{}: {}'.format(sim_name, ', '.join(moodlet_list)))

    lines.append('')
    for sim_name, progress in progress_updates.items():
        lines.append('{} campaign progress: {}/100'.format(sim_name, progress))

    body = '\n'.join(lines)
    show_notification('TTRPG Session Complete!', body)
