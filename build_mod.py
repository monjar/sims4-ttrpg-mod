"""
Build script for Sims 4 mod.
Uses Python 3.7 (via 'py -3.7') to compile .pyc bytecode compatible with the game.
Packages into a .ts4script (zip) as a Python package with subfolder + __init__.pyc.

Usage:
  python build_mod.py          # Full build + deploy
  python build_mod.py --dev    # Dev build (with reload support) + deploy
"""
import os
import subprocess
import zipfile
import sys
import shutil
import tempfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(SCRIPT_DIR, 'src')
BUILD_DIR = os.path.join(SCRIPT_DIR, 'build')
MOD_NAME = 'sims4_ttrpg_mod'
PACKAGE_NAME = 'sims4_ttrpg_mod'  # subfolder inside zip (Python package name)
MODS_FOLDER = r'C:\Users\Amiralis\Documents\Electronic Arts\The Sims 4\Mods'
PY37 = 'py'
PY37_ARGS = [PY37, '-3.7']


def _compile_pyc(src_path, out_pyc_path):
    """Compile a .py file to .pyc using Python 3.7."""
    cmd = PY37_ARGS + ['-c', (
        'import py_compile, sys; '
        f'py_compile.compile(r"{src_path}", cfile=r"{out_pyc_path}", doraise=True)'
    )]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f'Compile error: {result.stderr.strip()}')
        sys.exit(1)


def _build(include_loader):
    """Build the .ts4script with compiled .pyc files."""
    os.makedirs(BUILD_DIR, exist_ok=True)
    output_path = os.path.join(BUILD_DIR, f'{MOD_NAME}.ts4script')

    # Verify Python 3.7 is available
    try:
        result = subprocess.run(PY37_ARGS + ['--version'], capture_output=True, text=True)
        print(f'Using: {result.stdout.strip()}')
    except FileNotFoundError:
        print('ERROR: Python 3.7 not found. Install it: winget install Python.Python.3.7')
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmp_dir:
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            for root, dirs, files in os.walk(SRC_DIR):
                for filename in files:
                    if not filename.endswith('.py'):
                        continue
                    if filename == 'ttrpg_loader.py' and not include_loader:
                        continue

                    filepath = os.path.join(root, filename)
                    rel_path = os.path.relpath(filepath, SRC_DIR)
                    pyc_name = os.path.splitext(rel_path)[0] + '.pyc'
                    arcname = f'{PACKAGE_NAME}/{pyc_name}'

                    # Compile with Python 3.7
                    out_pyc = os.path.join(tmp_dir, pyc_name.replace('/', '_'))
                    _compile_pyc(filepath, out_pyc)

                    zf.write(out_pyc, arcname)
                    print(f'  Added: {arcname}')

    print(f'\nBuild complete: {output_path}')
    return output_path


def build_full():
    return _build(include_loader=False)


def build_dev():
    path = _build(include_loader=True)
    print('  Use ttrpg.reload in-game to hot-reload after editing source files.')
    return path


def deploy(ts4script_path):
    if not os.path.isdir(MODS_FOLDER):
        print(f'ERROR: Mods folder not found: {MODS_FOLDER}')
        sys.exit(1)

    dest = os.path.join(MODS_FOLDER, os.path.basename(ts4script_path))
    shutil.copy2(ts4script_path, dest)
    print(f'Deployed to: {dest}')


if __name__ == '__main__':
    dev_mode = '--dev' in sys.argv
    if dev_mode:
        print('=== DEV BUILD ===')
        path = build_dev()
    else:
        print('=== FULL BUILD ===')
        path = build_full()
    deploy(path)
