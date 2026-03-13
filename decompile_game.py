"""
Decompile Sims 4 game Python source from the installation .zip archives.

Extracts .pyc files from the game's zip bundles and decompiles them to .py
using uncompyle6 under Python 3.7 (matches the game's bytecode version).

Usage:
  python decompile_game.py "D:\\Games\\The Sims 4"

Creates a 'game_src/' folder in the project with the decompiled source.
"""

import os
import sys
import json
import zipfile
import subprocess
import tempfile

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(SCRIPT_DIR, 'game_src')
PY37 = ['py', '-3.7']


def find_zips(game_folder):
    """Find all Python zip archives in the game folder."""
    zip_dirs = [
        os.path.join(game_folder, 'Data', 'Simulation', 'Gameplay'),
        os.path.join(game_folder, 'Game', 'Bin', 'Python'),
    ]
    zips = []
    for d in zip_dirs:
        if not os.path.isdir(d):
            print('  WARNING: Directory not found: {}'.format(d))
            continue
        for f in sorted(os.listdir(d)):
            if f.endswith('.zip'):
                zips.append(os.path.join(d, f))
    return zips


def extract_all_pyc(zip_path, dest_dir):
    """Extract all .pyc files from a zip, return list of (pyc_path, rel_path)."""
    files = []
    with zipfile.ZipFile(zip_path, 'r') as zf:
        for name in zf.namelist():
            if name.endswith('.pyc'):
                zf.extract(name, dest_dir)
                pyc_path = os.path.join(dest_dir, name.replace('/', os.sep))
                py_rel = os.path.splitext(name)[0] + '.py'
                files.append((pyc_path, py_rel))
    return files


# This Python script runs inside py -3.7 to batch-decompile files
BATCH_DECOMPILE_SCRIPT = r'''
import sys, os, json, io

work = json.loads(sys.argv[1])
output_dir = sys.argv[2]

import uncompyle6

success = 0
fail = 0
total = len(work)

for pyc_path, py_rel in work:
    py_path = os.path.join(output_dir, py_rel)
    try:
        os.makedirs(os.path.dirname(py_path), exist_ok=True)
        buf = io.StringIO()
        uncompyle6.decompile_file(pyc_path, buf)
        text = buf.getvalue()
        if text.strip():
            with open(py_path, 'w', encoding='utf-8', errors='replace') as f:
                f.write(text)
            success += 1
        else:
            fail += 1
    except Exception:
        fail += 1

    done = success + fail
    if done % 200 == 0 or done == total:
        sys.stderr.write('  Progress: {}/{} (success={}, fail={})\n'.format(done, total, success, fail))
        sys.stderr.flush()

print(json.dumps({'success': success, 'fail': fail}))
'''


def process_zip(zip_path, output_base):
    """Extract and decompile all .pyc from one zip using a batch Python 3.7 process."""
    zip_name = os.path.basename(zip_path)
    print('\nProcessing: {} ...'.format(zip_name))

    with tempfile.TemporaryDirectory() as tmp_dir:
        # Extract .pyc to a subdirectory so game files (like enum.pyc)
        # don't shadow stdlib modules when the batch script runs
        extract_dir = os.path.join(tmp_dir, 'extracted')
        os.makedirs(extract_dir)

        files = extract_all_pyc(zip_path, extract_dir)
        if not files:
            print('  No .pyc files found.')
            return 0, 0

        print('  Extracted {} .pyc files, decompiling ...'.format(len(files)))

        # Write work list to the temp root (NOT inside extract dir)
        work_file = os.path.join(tmp_dir, '_work.json')
        with open(work_file, 'w') as f:
            json.dump(files, f)

        # Batch decompiler script — runs under Python 3.7
        # Removes its own directory from sys.path to avoid import shadowing
        batch_script = r'''
import sys, os
# Remove script dir from sys.path to avoid game .pyc shadowing stdlib
_script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p) != _script_dir]

import json, io, uncompyle6

with open(sys.argv[1]) as f:
    work = json.load(f)
output_dir = sys.argv[2]

success = 0
fail = 0
total = len(work)
for pyc_path, py_rel in work:
    py_path = os.path.join(output_dir, py_rel)
    try:
        os.makedirs(os.path.dirname(py_path), exist_ok=True)
        buf = io.StringIO()
        uncompyle6.decompile_file(pyc_path, buf)
        text = buf.getvalue()
        if text.strip():
            with open(py_path, 'w', encoding='utf-8', errors='replace') as f:
                f.write(text)
            success += 1
        else:
            fail += 1
    except Exception:
        fail += 1
    done = success + fail
    if done % 200 == 0 or done == total:
        sys.stderr.write('  Progress: {}/{} (success={}, fail={})\n'.format(done, total, success, fail))
        sys.stderr.flush()
print(json.dumps({'success': success, 'fail': fail}))
'''

        # Write the batch script to the tmp root, NOT in extract dir
        script_file = os.path.join(tmp_dir, '_decompile_batch.py')
        with open(script_file, 'w') as f:
            f.write(batch_script)

        result = subprocess.run(
            PY37 + [script_file, work_file, output_base],
            capture_output=False,  # let stderr show progress
            stdout=subprocess.PIPE,
            text=True,
            timeout=3600,  # 1 hour max per zip
        )

        try:
            # stdout may contain extra output from uncompyle6; find the JSON line
            stdout_text = result.stdout.strip()
            json_line = stdout_text.split('\n')[-1].strip()
            stats = json.loads(json_line)
            s, f = stats['success'], stats['fail']
        except (json.JSONDecodeError, KeyError, IndexError):
            s, f = 0, len(files)

        print('  Done: {}/{} succeeded, {} failed'.format(s, len(files), f))
        return s, f


def main():
    if len(sys.argv) < 2:
        print('Usage: python decompile_game.py "D:\\Games\\The Sims 4"')
        print('')
        print('Common locations:')
        print('  C:\\Program Files\\EA Games\\The Sims 4')
        print('  C:\\Program Files (x86)\\Origin Games\\The Sims 4')
        print('  D:\\Games\\The Sims 4')
        sys.exit(1)

    game_folder = sys.argv[1]
    if not os.path.isdir(game_folder):
        print('ERROR: Game folder not found: {}'.format(game_folder))
        sys.exit(1)

    # Verify Python 3.7 + uncompyle6
    try:
        result = subprocess.run(
            PY37 + ['-c', 'import uncompyle6; print("ok")'],
            capture_output=True, text=True
        )
        if 'ok' not in result.stdout:
            raise RuntimeError()
        print('Decompiler ready: uncompyle6 under Python 3.7')
    except Exception:
        print('ERROR: uncompyle6 not available under Python 3.7.')
        print('  Install: py -3.7 -m pip install uncompyle6')
        sys.exit(1)

    zips = find_zips(game_folder)
    if not zips:
        print('ERROR: No .zip files found in expected game directories.')
        sys.exit(1)

    print('Found {} zip archives:'.format(len(zips)))
    for z in zips:
        size_mb = os.path.getsize(z) / (1024 * 1024)
        print('  {} ({:.1f} MB)'.format(os.path.basename(z), size_mb))

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    total_success = 0
    total_fail = 0

    for zip_path in zips:
        s, f = process_zip(zip_path, OUTPUT_DIR)
        total_success += s
        total_fail += f

    print('\n' + '=' * 50)
    print('DECOMPILATION COMPLETE')
    print('  Output: {}'.format(OUTPUT_DIR))
    print('  Success: {}'.format(total_success))
    print('  Failed:  {}'.format(total_fail))
    print('  Total:   {}'.format(total_success + total_fail))
    print('=' * 50)


if __name__ == '__main__':
    main()
