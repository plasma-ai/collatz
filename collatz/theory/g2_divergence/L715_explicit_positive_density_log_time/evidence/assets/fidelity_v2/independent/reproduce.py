#!/usr/bin/env python3
"""Assemble the definition-only keeper sources; optionally build explicit targets.

Usage: python3 reproduce.py --dest /new/private/project [--prepare-only]
No accepted source is edited. The destination must not already exist.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--dest', required=True, type=Path)
parser.add_argument('--prepare-only', action='store_true')
args = parser.parse_args()
base = Path(__file__).resolve().parent
assets = base.parent
manifest = json.loads((base / 'source-manifest.json').read_text())
# Read every selected input before creating the destination.
selected = []
for row in manifest['definition_only_project']:
    selected.append((row['destination'], (assets / row['asset']).read_bytes()))
args.dest.mkdir(parents=True, exist_ok=False)
for relative, data in selected:
    target = args.dest / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
print('Prepared', len(selected), 'files from the manifest in', args.dest, flush=True)
if not args.prepare_only:
    env = os.environ.copy()
    env['LEAN_NUM_THREADS'] = '2'
    for command in (
        ['lake', 'exe', 'cache', 'get'],
        [
            'lake',
            'build',
            'Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.Fidelity',
        ],
        [
            'lake',
            'build',
            'Collatz.G2Divergence.L715_ExplicitPositiveDensityLogTime.GraderDiagnostics',
        ],
    ):
        print('Running:', ' '.join(command), flush=True)
        # Fixed lake commands from the tuple above; nothing comes from user input.
        subprocess.run(command, cwd=args.dest, env=env, check=True)  # noqa: S603
