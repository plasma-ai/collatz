#!/usr/bin/env python3
"""Run the exact eventually-periodic profile and twin-control battery.

Default is the full 15-check survey battery; expected runtime under five
seconds.  It tests representative profiles and storage identities, while the
universal EP step remains the cited L260/T2 mathematical backbone.  Exit 0 iff
the battery exits 0.  The courtesy transcript is rewritten on every run.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

E = Path(__file__).resolve().parent
OUT = E / 'output'
OUT.mkdir(exist_ok=True)
p = subprocess.run(  # noqa: S603 -- trusted local evidence utility
    [sys.executable, str(E / 'util/probe_ep_class.py')],
    capture_output=True,
    text=True,
)
(OUT / 'ep_breadth.txt').write_text(p.stdout + p.stderr)
if p.returncode:
    print((OUT / 'ep_breadth.txt').read_text(), file=sys.stderr)
    raise SystemExit(p.returncode)
if sum(line.startswith('PASS ') for line in p.stdout.splitlines()) != 15:
    raise AssertionError(p.stdout)
if 'ALL PASS' not in p.stdout:
    raise AssertionError('missing ALL PASS marker')
print(p.stdout.strip())
print('ALL EVIDENCE LEGS PASS')
