"""Rebuild the archived analysis in an empty results directory using local inputs."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import argparse
import csv
import json
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
STEPS = (
    'recompute.py', 'figures.py', 'events.py', 'measurement.py',
    'policy_example.py', 'coding/verify_returns.py', 'coding/check_summary.py',
    'coding/compare_profiles.py', 'diagnostics.py', 'check_events.py', 'archive_audit.py'
)
CODING = ('coding/pairs.csv', 'coding/summary.json', 'coding/archive_profiles.csv',
          'coding/revision_profiles.csv')


def integrity():
    manifest = (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    errors = []
    for entry in manifest:
        digest, relative = entry.split('  ', 1)
        f = ROOT/relative
        if not f.is_file() or sha256(f.read_bytes()).hexdigest() != digest:
            errors.append(relative)
    if errors:
        raise SystemExit('Missing or changed files: ' + ', '.join(errors))
    print(f'Checksums verified for {len(manifest)} files.')


def contents(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return json.load(stream) if path.suffix == '.json' else list(csv.reader(stream))


def rebuild():
    with TemporaryDirectory() as folder:
        work = Path(folder)
        for directory in ('coding', 'history', 'appraisal', 'data'):
            shutil.copytree(ROOT/directory, work/directory,
                            ignore=shutil.ignore_patterns('review', '__pycache__'))
        for file in (*ROOT.glob('*.py'), *ROOT.glob('*.json'), ROOT/'reference_map.csv'):
            shutil.copyfile(file, work/file.name)
        for name in CODING:
            (work/name).unlink(missing_ok=True)
        (work/'results').mkdir()
        env = dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
        env.pop('PYTHONOPTIMIZE', None)
        for n, step in enumerate(STEPS, 1):
            print(f'[{n}/{len(STEPS)}] {step}', flush=True)
            proc = subprocess.run([sys.executable, step], cwd=work, env=env,
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if proc.returncode:
                raise SystemExit(proc.stdout.decode('utf-8', errors='replace'))
        tables = sorted(p.relative_to(ROOT) for p in (ROOT/'results').glob('*.csv'))
        if len(tables) != 33:
            raise SystemExit('Expected 30 analysis tables and 3 synthetic test tables.')
        for name in [*tables, *CODING]:
            if contents(ROOT/name) != contents(work/name):
                raise SystemExit(f'Different result in {name}')
        for i in range(1, 6):
            if not (work/f'results/figure_{i}.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n'):
                raise SystemExit(f'Figure {i} did not render.')
        print('Matched 33 CSV results and 4 coding outputs. Rendered 5 figures.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--integrity', action='store_true', help='Check file hashes only')
    if parser.parse_args().integrity:
        integrity()
    else:
        rebuild()
