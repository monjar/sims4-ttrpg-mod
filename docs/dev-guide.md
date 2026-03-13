# Sims 4 Modding — Developer Guide

Hard-won knowledge from building the TTRPG mod. This documents where things
live in the game, what works, what doesn't, and how to add new features.

---

## Table of Contents

1. [Build Pipeline](#build-pipeline)
2. [Game Architecture Overview](#game-architecture-overview)
3. [Module Loading & Import Rules](#module-loading--import-rules)
4. [How Pie Menu Interactions Work](#how-pie-menu-interactions-work)
5. [Adding a New Interaction (Step-by-Step)](#adding-a-new-interaction-step-by-step)
6. [Object Detection & Filtering](#object-detection--filtering)
7. [The Injection Problem (What NOT to Do)](#the-injection-problem-what-not-to-do)
8. [Cheat Console Commands](#cheat-console-commands)
9. [Notifications & UI](#notifications--ui)
10. [Game Services & Managers](#game-services--managers)
11. [Decompiling Game Source](#decompiling-game-source)
12. [Key Game Classes Reference](#key-game-classes-reference)
13. [Debugging](#debugging)
14. [Common Pitfalls](#common-pitfalls)

---

## Build Pipeline

### How .ts4script Files Work

The Sims 4 loads Python mods from `.ts4script` files, which are just **renamed
`.zip` archives** containing compiled `.pyc` bytecode.

```
sims4_ttrpg_mod.ts4script (zip)
└── ttrpg_mod/            ← Python package name
    ├── __init__.pyc
    ├── interactions.pyc
    ├── commands.pyc
    └── ...
```

The game imports the top-level package (`ttrpg_mod`) automatically on startup.
The package name = the subfolder name inside the zip.

### Compilation Requirements

**The game runs Python 3.7.** All bytecode must be compiled with Python 3.7 or
it won't load. We use the `py -3.7` launcher on Windows.

```python
# In build_mod.py — compile a single file:
py -3.7 -c "import py_compile; py_compile.compile('source.py', cfile='output.pyc')"
```

### Build Command

```
python build_mod.py
```

This compiles all `.py` files in `scripts/ttrpg_mod/` → `.pyc` via Python 3.7,
packages them into a `.ts4script`, and copies it to the Mods folder.

### File Locations

| What | Path |
|------|------|
| Source code | `scripts/ttrpg_mod/*.py` |
| Build output | `build/sims4_ttrpg_mod.ts4script` |
| Mods folder | `C:\Users\<USER>\Documents\Electronic Arts\The Sims 4\Mods\` |
| Game install | `D:\Games\The Sims 4` (varies) |
| Debug log | `Documents\Electronic Arts\The Sims 4\ttrpg_mod_debug.log` |

---

## Game Architecture Overview

The Sims 4 Python codebase is split across several zip archives in the game
installation folder:

| Archive | Location | Contents |
|---------|----------|----------|
| `base.zip` | `Data/Simulation/Gameplay/` | Core gameplay: interactions, objects, sims, services, buffs, traits |
| `simulation.zip` | `Data/Simulation/Gameplay/` | Higher-level systems: careers, situations, restaurants, seasons |
| `core.zip` | `Data/Simulation/Gameplay/` | Low-level: sims4.*, tuning, localization, telemetry |
| `generated.zip` | `Game/Bin/Python/` | Protobuf definitions |

### Key Directories in Game Source

```
objects/              ← All game objects (furniture, appliances, etc.)
  game_object.py      ← GameObject class (the main object class)
  script_object.py    ← ScriptObject (base of GameObject, has super_affordances)
  definition.py       ← Object definition (build_buy_tags live here at runtime)
interactions/         ← All interaction types
  base/
    interaction.py    ← Base Interaction class
    super_interaction.py ← SuperInteraction (what pie menu items subclass)
    immediate_super_interaction.py ← DO NOT USE for pie menu (visible=False locked)
event_testing/
  results.py          ← TestResult (used in _test() for interaction visibility)
sims4/
  commands.py         ← Cheat console command registration
  localization.py     ← LocalizationHelperTuning for text strings
  resources.py        ← Types enum (OBJECT, SIM, INTERACTION, etc.)
  utils.py            ← classproperty, flexmethod, etc.
tag.py                ← Tag(DynamicEnumLocked) — all build/buy tags
zone.py               ← Zone class (lifecycle hooks)
services/             ← Game services (object_manager, sim_info_manager, etc.)
server_commands/
  interaction_commands.py ← generate_choices(), create_pie_menu_message()
distributor/
  rollback.py         ← ProtocolBufferRollback (where guid64 errors show up)
```

---

## Module Loading & Import Rules

### CRITICAL: Defer All Game Imports

When your mod's `__init__.py` is loaded, most game systems **have not
initialized yet**. Importing game modules at the top of your files will crash
the game.

**Rule: Only use game imports inside functions, never at module level.**

```python
# ✅ CORRECT — import inside the function
def do_something():
    import services
    from sims4.localization import LocalizationHelperTuning
    household = services.active_household()

# ❌ WRONG — will crash the game on startup
import services
from sims4.localization import LocalizationHelperTuning
```

**Exception:** `sims4.commands` can be imported at module level (it's available
early for command registration).

### Safe Module-Level Imports

These are safe to import at the top of your files:

- Standard library (`os`, `random`, `traceback`, `functools`, etc.)
- Your own mod modules (`from .debug_log import log`)
- `sims4.commands` (for command registration)

### Load Order

1. Game starts → Python interpreter initializes
2. `.ts4script` packages are extracted and imported (your `__init__.py` runs)
3. Tuning XML is loaded and processed (InstanceManagers populate)
4. Zone loads → `Zone.on_loading_screen_animation_finished` fires
5. Game is now fully ready — all managers, services, and objects are live

---

## How Pie Menu Interactions Work

When a player clicks an object, the game builds a pie menu:

1. Game calls `generate_choices()` (in `server_commands/interaction_commands.py`)
2. For each potential target object, collects **affordances** (interaction classes)
3. Affordances come from `obj.super_affordances()` — a method on ScriptObject
4. Each affordance's `_test()` classmethod is called to check visibility
5. Passing tests → `get_name()` is called for display text
6. The result is serialized into a protobuf message → sent to the UI
7. Serialization requires each interaction class to have a **`guid64`** attribute

### The Interaction Class

Every pie menu item is a subclass of `SuperInteraction`:

```python
from interactions.base.super_interaction import SuperInteraction
from event_testing.results import TestResult
from sims4.localization import LocalizationHelperTuning
from sims4.utils import classproperty

class MyInteraction(SuperInteraction):
    INSTANCE_SUBCLASSES_ONLY = False          # Required for non-tuned classes
    guid64 = 0x<unique_hex_id>                # Required for protobuf serialization

    @classproperty
    def immediate(cls):
        return True                           # Runs instantly, no posture/route

    @classmethod
    def get_name(cls, *args, **kwargs):
        return LocalizationHelperTuning.get_raw_text('Menu Text Here')

    @classmethod
    def _test(cls, target, context, **kwargs):
        # Return TestResult.TRUE to show, or TestResult(False, 'reason') to hide
        if my_condition(target):
            return TestResult.TRUE
        return TestResult(False, 'Condition not met')

    def _run_interaction_gen(self, timeline):
        # This runs when the player clicks the interaction
        # self.sim = the Sim performing it
        # self.target = the object clicked
        do_your_thing(self.sim.sim_info)
        return True
```

### Required Attributes

| Attribute | Purpose | What Happens Without It |
|-----------|---------|------------------------|
| `guid64` | Unique 64-bit int for protobuf serialization | `AttributeError: has no attribute 'guid64'` — pie menu crashes |
| `INSTANCE_SUBCLASSES_ONLY = False` | Allows non-tuned classes to be instantiated | Game may refuse to create the interaction |
| `get_name()` | Display text in pie menu | Blank or missing entry |
| `_test()` | Visibility filter | Interaction shows on every object |

### DON'T Use ImmediateSuperInteraction

`ImmediateSuperInteraction` has `visible = False` **locked** — interations based
on it will **never** appear in the pie menu. Always use `SuperInteraction`.

---

## Adding a New Interaction (Step-by-Step)

### 1. Define the Interaction Class

In `interactions.py` inside `_get_interaction_classes()`, add a new class:

```python
class MyNewInteraction(SuperInteraction):
    INSTANCE_SUBCLASSES_ONLY = False
    guid64 = 0xYOUR_UNIQUE_HEX_HERE    # Must not collide with any other

    @classproperty
    def immediate(cls):
        return True

    @classmethod
    def get_name(cls, *args, **kwargs):
        return LocalizationHelperTuning.get_raw_text('My New Action')

    @classmethod
    def _test(cls, target, context, **kwargs):
        # Add your filtering logic here
        if should_show_on(target):
            return TestResult.TRUE
        return TestResult(False, 'Not applicable')

    def _run_interaction_gen(self, timeline):
        # Your logic here
        return True
```

### 2. Add to the Interactions Tuple

At the bottom of `_get_interaction_classes()`:

```python
_interaction_classes = (PlayTTRPGHeroic, PlayTTRPGChaotic, PlayTTRPGHorror, MyNewInteraction)
```

### 3. Pick a Unique guid64

The `guid64` just needs to be a unique 64-bit integer that doesn't collide with
any game tuning ID. Use a hex encoding of a short text string:

```python
>>> ''.join(hex(ord(c))[2:] for c in 'myModAct')
'6d794d6f6441637473'
```

Or just pick a random large number: `guid64 = 0x1234567890ABCDEF`.

### 4. Build and Test

```
python build_mod.py
```

Restart game, load lot, click the target object.

---

## Object Detection & Filtering

### Build/Buy Tags (Best Method)

Every placed object has **tags** — enum members from `tag.Tag`. At runtime,
you can check them via:

```python
from tag import Tag

# On a live game object:
obj_tags = target.get_tags()         # Returns frozenset of Tag members
# OR via the definition:
def_tags = target.definition.build_buy_tags  # Same data, different path
```

#### Useful Dining Table Tags (as of 2026)

| Tag Name | Value | Notes |
|----------|-------|-------|
| `BuyCatSS_DiningTable` | 212 | Main dining table category |
| `BuyCatSS_DiningTableShort` | 962 | Short dining tables |
| `BuyCatSS_DiningTableLong` | 963 | Long dining tables |
| `Func_TableDining` | 2769 | Functional tag for dining tables |
| `Func_Dining` | 1124 | General dining function |
| `BuyCatSS_DiningChair` | 217 | Dining chairs |
| `Func_DiningChair` | 1006 | Functional dining chair |

#### Discovering Tags for Other Object Types

Tags are a `DynamicEnumLocked` — you can enumerate all members:

```python
from tag import Tag
for member in Tag:
    if 'keyword' in member.name.lower():
        print(f'{member.name} = {int(member)}')
```

Common tag prefixes:
- `BuyCatSS_` — Buy mode subcategories
- `Func_` — Functional purpose
- `Style_` — Aesthetic style
- `Situation_` — Situation-related

### Definition Name Fallback

If tags don't cover your case, check the object's definition or class name:

```python
def_name = target.definition.__name__  # e.g. 'object_tableDining_1x1'
cls_name = type(target).__name__        # similar
```

### IMPORTANT: Tags Live on Live Objects, NOT Tuning Classes

`build_buy_tags` exist on `Definition` objects at runtime, accessible through
live game objects. They do **not** exist on tuning classes in
`InstanceManager.types`. This is a critical distinction — see the
[injection pitfalls](#the-injection-problem-what-not-to-do) section.

---

## The Injection Problem (What NOT to Do)

Getting custom interactions into the pie menu was the hardest part. Here's
what we tried and why each approach failed, so future developers don't repeat
these mistakes.

### ❌ Approach 1: Patch InstanceManager.load_data_into_class_instances

Monkey-patching `InstanceManager.load_data_into_class_instances` at import
time. **Result: game crash.** The manager doesn't exist yet when your module
loads.

### ❌ Approach 2: Modify class-level super_affordances on tuning classes

Iterating `InstanceManager.types` and trying to modify
`obj_cls.super_affordances` (e.g. `obj_cls.super_affordances = existing + (MyInteraction,)`).

**Result: 0 objects patched.** On every single tuning class in the manager,
`super_affordances` is a `functools.partial` — an unresolved tuning descriptor.
It's never a plain frozenset/tuple at the class level. The tuning system uses
deferred evaluation, and the attribute only resolves to real values when
accessed on **live instances**.

```python
# This is what you see on EVERY tuning class:
type(obj_cls.super_affordances)  # → functools.partial
# Not a frozenset, not iterable, can't be patched
```

### ❌ Approach 3: Heuristic filtering on tuning classes

Trying to detect dining tables from tuning classes by checking `build_buy_tags`
or class names on `InstanceManager.types` entries.

**Result: 0 matches.** `build_buy_tags` don't exist on tuning classes — they
only exist on `Definition` objects accessible through live game objects at
runtime.

### ✅ Approach 4: Monkey-patch the super_affordances() METHOD (What Works)

`super_affordances` is a **`flexmethod`** on `ScriptObject` (the base class of
`GameObject`). It's a descriptor that returns the resolved affordances when
called on a live object instance.

**The working approach:**

1. Find the original `super_affordances` in `GameObject.__mro__`
2. Wrap it: call the original via `descriptor.__get__(self, type(self))`
3. Return the original tuple + our custom interactions
4. Patch it back onto the class where it was found

```python
# Find original
for cls in GameObject.__mro__:
    if 'super_affordances' in cls.__dict__:
        original = cls.__dict__['super_affordances']
        break

# Create wrapper that returns a tuple (NOT a generator!)
def _hooked(self, *args, **kwargs):
    bound = original.__get__(self, type(self))
    result = bound(*args, **kwargs)
    return tuple(result) + my_interactions

# Patch it
cls.super_affordances = _hooked
```

#### Key Details

- **Must use `__get__` to bind the flexmethod** — calling
  `original(self)` directly doesn't work because `flexmethod` is a custom
  descriptor.
- **Must return a tuple, not a generator** — the game does membership tests
  (`in`) and iterates multiple times on the result.
- **Patch once after zone load** — use the `Zone.on_loading_screen_animation_finished` hook.
- **Let `_test()` do the filtering** — inject onto ALL objects, let each
  interaction's `_test()` method decide whether to show (e.g. check for dining
  table tags at runtime). This is much simpler and more reliable than trying to
  target specific object types during injection.

---

## Cheat Console Commands

Register commands via `sims4.commands`:

```python
import sims4.commands

@sims4.commands.Command('mymod.mycommand', command_type=sims4.commands.CommandType.Live)
def my_command(_connection=None):
    output = sims4.commands.CheatOutput(_connection)
    output('Hello from my command!')
    return True
```

### Command Types

| Type | When Available |
|------|---------------|
| `CommandType.Live` | In live mode (playing a household) |
| `CommandType.Cheat` | Always (even in menus?) |
| `CommandType.Automation` | For automation testing |

### Arguments

Commands can take typed arguments:

```python
@sims4.commands.Command('mymod.setvalue', command_type=sims4.commands.CommandType.Live)
def set_value(value:int=0, _connection=None):
    output = sims4.commands.CheatOutput(_connection)
    output('Value set to {}'.format(value))
```

---

## Notifications & UI

### In-Game Popup Notifications

```python
import services
from sims4.localization import LocalizationHelperTuning
from ui.ui_dialog_notification import UiDialogNotification

client = services.client_manager().get_first_client()
sim_info = client.active_sim_info

notification = UiDialogNotification.TunableFactory().default(
    sim_info,
    text=lambda **_: LocalizationHelperTuning.get_raw_text('Body text here'),
    title=lambda **_: LocalizationHelperTuning.get_raw_text('Title here'),
)
notification.show_dialog()
```

**Remember:** All imports here must be deferred (inside a function).

### Localized Strings

For simple mod text, `LocalizationHelperTuning.get_raw_text('plain string')`
works. For proper localization you'd need string tables in a `.package` file
(Phase 2+).

---

## Game Services & Managers

Access game systems through the `services` module (imported at runtime):

```python
import services
import sims4.resources

# Active household
household = services.active_household()
for sim_info in household.sim_info_gen():
    print(sim_info.first_name, sim_info.last_name)

# Object manager (all objects on the current lot)
obj_mgr = services.object_manager()
for obj in obj_mgr.values():
    print(type(obj).__name__, obj.get_tags())

# Instance managers (tuning databases)
manager = services.get_instance_manager(sims4.resources.Types.OBJECT)
# manager.types = dict of {tuning_id: tuning_class}

# Zone
zone = services.current_zone()

# Client
client = services.client_manager().get_first_client()
active_sim = client.active_sim_info
```

### Types Enum (sims4.resources.Types)

| Type | What It Manages |
|------|----------------|
| `Types.OBJECT` | All object tuning definitions |
| `Types.INTERACTION` | All interaction tuning definitions |
| `Types.SIM_INFO` | Sim info manager |
| `Types.BUFF` | Buff tuning definitions |
| `Types.TRAIT` | Trait tuning definitions |

### Checking If a Sim Is on the Lot

```python
sim_info.is_instanced(allow_hidden_flags=0)  # True if Sim is on the active lot
```

---

## Decompiling Game Source

We maintain a `decompile_game.py` script that extracts and decompiles the
game's Python bytecode.

### How to Run

```
python decompile_game.py "D:\Games\The Sims 4"
```

Output goes to `game_src/`. Not every file decompiles successfully (about 60%
success rate). `ScriptObject` notably failed to decompile — which is why we had
to discover `super_affordances` behavior through experimentation.

### Requirements

- Python 3.7 (via `py -3.7`)
- `uncompyle6` package installed under Python 3.7:
  ```
  py -3.7 -m pip install uncompyle6
  ```

### Important: core.zip Caveat

When extracting `core.zip`, it contains an `enum.py` that shadows Python's
stdlib `enum` module. The decompile script handles this by extracting to a
subdirectory to avoid the conflict.

### Game File Locations

```
D:\Games\The Sims 4\
├── Data\Simulation\Gameplay\
│   ├── base.zip          ← Core gameplay (~2000+ .pyc files)
│   ├── simulation.zip    ← Higher-level systems
│   └── core.zip          ← Low-level utilities (sims4.*)
└── Game\Bin\Python\
    └── generated.zip     ← Protobuf definitions
```

---

## Key Game Classes Reference

### Object Hierarchy

```
ScriptObject                     ← Defines super_affordances() [flexmethod]
  └── GameObject                 ← Main class for all placed objects
      └── (specific objects)     ← e.g. dining tables, beds, etc.
```

`ScriptObject` is defined in `objects/script_object.py` (failed to decompile).
`GameObject` is defined in `objects/game_object.py`:

```python
class GameObject(ClientObjectMixin, ReservationMixin, ScriptObject, reset.ResettableObjectMixin):
    ...
```

### Interaction Hierarchy

```
Interaction                                ← Base class
  └── SuperInteraction                     ← For pie menu items ✅
      └── ImmediateSuperInteraction        ← Has visible=False LOCKED ❌
```

### Zone Lifecycle Hooks

| Method | When It Fires | Good For |
|--------|---------------|----------|
| `Zone.on_loading_screen_animation_finished` | After zone fully loads | Patching, initialization |
| `Zone.on_teardown` | Zone unloading | Cleanup |

Hook by wrapping the method:

```python
from zone import Zone

_original = Zone.on_loading_screen_animation_finished

def _my_hook(zone_self, *args, **kwargs):
    result = _original(zone_self, *args, **kwargs)
    # Your post-load code here
    return result

Zone.on_loading_screen_animation_finished = _my_hook
```

### The Community Injector

`injector.py` provides a generic function-wrapping decorator:

```python
from .injector import inject

@inject(TargetClass, 'method_name')
def my_wrapper(original_function, *args, **kwargs):
    # original_function is the method being wrapped
    result = original_function(*args, **kwargs)
    # modify result...
    return result
```

**Caveat:** The community injector uses `getattr()` to get the original, which
resolves descriptors. For `flexmethod` attributes like `super_affordances`,
you need the raw descriptor from `cls.__dict__` instead — which is why we
do the patching manually.

---

## Debugging

### Debug Log

The mod writes to `Documents\Electronic Arts\The Sims 4\ttrpg_mod_debug.log`.
Tail it in a terminal while the game runs:

```powershell
Get-Content "$env:USERPROFILE\Documents\Electronic Arts\The Sims 4\ttrpg_mod_debug.log" -Wait
```

### In-Game Debug Commands

| Command | Purpose |
|---------|---------|
| `hello` | Verify mod is loaded |
| `ttrpg.help` | List all commands |
| `ttrpg.inject` | Force re-patch super_affordances |
| `ttrpg.debug` | Dump manager state, live objects, dining tags |
| `ttrpg.log` | Show log file path and last 10 lines |
| `ttrpg.status` | Campaign progress |
| `ttrpg.reset` | Reset campaign progress |

### MCCC Last Exception

If using MC Command Center, exceptions are captured in:
`Mods/mc_lastexception.html`

This is the best source for tracebacks. Key sections:
- **Summary** — error message and category
- **Pretty Error CallStack** — module/function/line
- **Full Error CallStack** — complete traceback with local variables

### Common Errors in Logs

| Error | Meaning | Fix |
|-------|---------|-----|
| `has no attribute 'guid64'` | Interaction class missing guid64 | Add `guid64 = 0x...` to the class |
| `INSTANCE_SUBCLASSES_ONLY` | Game won't instantiate your class | Set `INSTANCE_SUBCLASSES_ONLY = False` |
| `functools.partial is not iterable` | Trying to iterate tuning descriptors | Don't patch class-level attributes, patch the method |
| `Zone.on_loading_screen_animation_finished` errors | Hook setup issue | Ensure deferred imports |

---

## Common Pitfalls

### 1. Importing Game Modules at Module Level
**Symptom:** Game crashes on startup.
**Fix:** Move all game imports inside functions.

### 2. Using ImmediateSuperInteraction for Pie Menu Items
**Symptom:** Interaction never appears in the menu.
**Fix:** Use `SuperInteraction` instead.

### 3. Forgetting guid64
**Symptom:** `AttributeError: has no attribute 'guid64'` when clicking an object.
**Fix:** Every interaction class needs `guid64 = 0x<unique_id>`.

### 4. Using a Generator Instead of a Tuple for super_affordances
**Symptom:** Original menu items disappear, or game errors on repeated access.
**Fix:** Return `tuple(original_result) + tuple(my_interactions)`.

### 5. Trying to Patch Class-Level super_affordances
**Symptom:** 0 objects patched — all values are `functools.partial`.
**Fix:** Patch the method on the class, not the attribute on instances.

### 6. Not Binding flexmethod Descriptors Properly
**Symptom:** Original affordances lost, only your interactions show.
**Fix:** Use `original.__get__(self, type(self))` to bind before calling.

### 7. Patching Before Zone Load
**Symptom:** Services/managers return None.
**Fix:** Use `Zone.on_loading_screen_animation_finished` hook.

### 8. The enum.py Shadow (Decompilation)
When decompiling `core.zip`, it contains `enum.py` which shadows Python's
stdlib `enum`. Extract to a subdirectory or the decompiler breaks.

---

## Project Module Reference

| Module | Purpose |
|--------|---------|
| `__init__.py` | Package init — imports all modules in order |
| `debug_log.py` | File-based logger (writes to Sims 4 folder) |
| `enums.py` | SessionTone, OutcomeCategory, MoodletType + display names |
| `tone.py` | Tone weight tables for outcome calculation |
| `campaign.py` | In-memory campaign progress (per sim_id) |
| `outcomes.py` | Outcome calculation + moodlet selection |
| `session.py` | Full session orchestration (DM, outcome, moodlets, notification) |
| `notifications.py` | In-game notification popups |
| `interactions.py` | Pie menu interactions + super_affordances monkey-patch |
| `commands.py` | Cheat console commands |
| `injector.py` | Community function-wrapping utility |
