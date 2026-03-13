# Phase 1 — Design Document: TTRPG Mod for The Sims 4

## Concept
A Sims 4 mod that lets Sims play tabletop roleplaying game sessions together.
Phase 1 is the **playable concept**: one core interaction loop with moodlets,
a hidden campaign progress stat, and a session tone picker.

## Phase 1 Scope

### Interaction: "Play TTRPG Session"
- Requires initiating Sim + 1-5 other Sims (2-6 total)
- Triggered via cheat command in Phase 1 (tuning/objects come later)
- Picks a **session tone** (heroic / chaotic / horror)
- Runs outcome calculation
- Awards moodlets and campaign progress

### Session Tones
| Tone     | Bias                              |
|----------|-----------------------------------|
| Heroic   | Higher chance of triumph outcomes  |
| Chaotic  | Wild swings — great highs, low lows |
| Horror   | Tension-heavy, draining but immersive |

### Moodlets (simulated via notifications in Phase 1)
| Moodlet             | Mood     | Duration | Trigger                  |
|---------------------|----------|----------|--------------------------|
| Epic Victory        | Happy    | 4h       | Great session outcome    |
| Natural 20!         | Energized| 3h       | Lucky roll               |
| Critical Failure    | Embarrassed | 2h    | Bad roll                 |
| Deeply Immersed     | Focused  | 4h       | Good roleplay            |
| Rules Argument      | Angry    | 2h       | Chaotic/bad session      |
| Socially Drained    | Sad      | 3h       | Horror tone + low outcome|
| In Character        | Inspired | 3h       | Mid-high outcome         |
| Proud Game Master   | Confident| 4h       | DM after good session    |

### Hidden Stat: Campaign Progress
- Starts at 0, increments per session based on outcome quality
- Range: 0–100
- Affects future session quality (experience bonus)

### DM Role
- One participant is randomly chosen as Game Master
- GM gets different moodlet outcomes
- GM role affects session quality calculation

### Commands (cheat console)
| Command                  | Purpose                          |
|--------------------------|----------------------------------|
| `ttrpg.session`          | Run a TTRPG session for active Sim |
| `ttrpg.status`           | Show campaign progress           |
| `ttrpg.reset`            | Reset campaign progress          |
| `ttrpg.help`             | List all commands                |

## Architecture
All Phase 1 logic is in Python scripts. Tuning/XML packages come in Phase 2.

```
scripts/ttrpg_mod/
  __init__.py       — package init, wires up all modules
  commands.py       — cheat console commands
  session.py        — session orchestration (run_session, choose_dm, etc.)
  outcomes.py       — outcome calculation and result generation
  moodlets.py       — moodlet/buff definitions and application
  campaign.py       — campaign progress tracking (hidden stat)
  tone.py           — session tone definitions and effects
  notifications.py  — in-game notification helpers
  enums.py          — shared enums (tones, moodlet types, outcomes)
```

## Future Phases (out of scope for Phase 1)
- Phase 2: Tuning-based interactions, pie menu, table object requirement
- Phase 3: Visible TTRPG skill, traits, aspirations
- Phase 4: Custom objects (dice, DM screen, battlemat)
- Phase 5: Custom animations
- Phase 6: Campaign tracker UI
