"""
Build script for Sims 4 TTRPG mod.
Uses Python 3.7 (via 'py -3.7') to compile .pyc bytecode compatible with the game.
Packages into a .ts4script (zip) as a Python package with subfolder + __init__.pyc.

Usage:
  python build_mod.py          # Build + deploy
"""
import os
import subprocess
import zipfile
import sys
import shutil
import tempfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(SCRIPT_DIR, 'scripts')  # parent of the package
PACKAGE_DIR = os.path.join(SCRIPTS_DIR, 'ttrpg_mod')  # the Python package
MOD_NAME = 'sims4_ttrpg_mod'
PACKAGE_NAME = 'ttrpg_mod'  # subfolder inside zip = Python package name
BUILD_DIR = os.path.join(SCRIPT_DIR, 'build')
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
    output_path = os.path.join(BUILD_DIR, '{}.ts4script'.format(MOD_NAME))

    # Verify Python 3.7 is available
    try:
        result = subprocess.run(PY37_ARGS + ['--version'], capture_output=True, text=True)
        print('Using: {}'.format(result.stdout.strip()))
    except FileNotFoundError:
        print('ERROR: Python 3.7 not found. Install it: winget install Python.Python.3.7')
        sys.exit(1)

    with tempfile.TemporaryDirectory() as tmp_dir:
        with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            for root, dirs, files in os.walk(PACKAGE_DIR):
                for filename in files:
                    if not filename.endswith('.py'):
                        continue

                    filepath = os.path.join(root, filename)
                    rel_path = os.path.relpath(filepath, PACKAGE_DIR)
                    pyc_name = os.path.splitext(rel_path)[0] + '.pyc'
                    arcname = '{}/{}'.format(PACKAGE_NAME, pyc_name)

                    # Compile with Python 3.7
                    # Use a flat temp name to avoid subdirectory issues
                    safe_name = pyc_name.replace(os.sep, '_').replace('/', '_')
                    out_pyc = os.path.join(tmp_dir, safe_name)
                    _compile_pyc(filepath, out_pyc)

                    zf.write(out_pyc, arcname)
                    print('  Added: {}'.format(arcname))

    print('\nBuild complete: {}'.format(output_path))
    return output_path


def build():
    return _build(include_loader=False)


def deploy(ts4script_path):
    if not os.path.isdir(MODS_FOLDER):
        print('ERROR: Mods folder not found: {}'.format(MODS_FOLDER))
        sys.exit(1)

    dest = os.path.join(MODS_FOLDER, os.path.basename(ts4script_path))
    shutil.copy2(ts4script_path, dest)
    print('Deployed to: {}'.format(dest))


if __name__ == '__main__':
    print('=== TTRPG MOD BUILD ===')
    path = build()
    deploy(path)
