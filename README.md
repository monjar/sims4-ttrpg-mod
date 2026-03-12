# Sims 4 TTRPG Mod

A Sims 4 script mod for tabletop RPG mechanics.

## Project Structure

```
sims-4-ttrpg-mod/
├── src/                  # Python source files (your mod code)
│   └── hello_world.py    # Hello World starter script
├── build/                # Build output (generated)
├── build_mod.py          # Build script to package the mod
└── README.md
```

## Prerequisites

- **The Sims 4** (installed via EA/Steam/Origin)
- **Python 3.7+** installed on your system (for running the build script)

## Step-by-Step: Build & Test the Hello World Mod

### Step 1: Enable Mods in The Sims 4

1. Launch **The Sims 4**
2. Go to **Game Options** → **Other**
3. Check **Enable Custom Content and Mods**
4. Check **Script Mods Allowed**
5. **Restart** the game (required after changing these settings)

### Step 2: Build the Mod

Open a terminal in this project folder and run:

```powershell
python build_mod.py
```

This creates `build/sims4_ttrpg_mod.ts4script`.

### Step 3: Install the Mod

Copy the built file to your Sims 4 Mods folder:

```powershell
Copy-Item "build\sims4_ttrpg_mod.ts4script" "$env:USERPROFILE\Documents\Electronic Arts\The Sims 4\Mods\"
```

> **Note:** The Mods folder is typically at `Documents\Electronic Arts\The Sims 4\Mods\`. If you use OneDrive, it may be under your OneDrive Documents folder instead.

### Step 4: Test In-Game

1. Launch (or restart) **The Sims 4**
2. Load any household / enter Live Mode
3. Open the **Cheat Console** by pressing **Ctrl + Shift + C**
4. Type `hello` and press **Enter**
5. You should see: **"Hello World! Your TTRPG mod is working!"**

## Development Workflow

1. Edit Python files in `src/`
2. Run `python build_mod.py` to rebuild
3. Copy the `.ts4script` file to your Mods folder (or re-run the copy command)
4. Restart The Sims 4 to load the updated mod

> **Tip:** You must restart the game every time you change a script mod. There is no hot-reload for script mods.
