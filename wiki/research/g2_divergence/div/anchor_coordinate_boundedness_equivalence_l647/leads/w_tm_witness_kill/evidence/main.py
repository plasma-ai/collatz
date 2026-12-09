#!/usr/bin/env python3
"""Run the exact W_TM composition battery and check its paper-audit record.

Default is the full finite check (13 natural welds, four deep welds through
2^1024, 256 A1 identities, 512 functional-equation coefficients).  Expected
runtime under five seconds.  The external transcendence theorem is documented,
not re-proved, by AUDIT.md beside this driver.  Exit 0 iff every executable
check passes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

E = Path(__file__).resolve().parent
OUT = E / 'output'
OUT.mkdir(exist_ok=True)
audit = (E / 'AUDIT.md').read_text()
markers = [
    'Bugeaud--Yao',
    '(p,w,r,s)=(2,7,1,243)',
    'max(128,243)=243<2^14',
    'Candidate proof at Tier-0 lead standing',
    'one countable explicit word',
]
for m in markers:
    if m not in audit:
        raise AssertionError(m)
p = subprocess.run(  # noqa: S603 -- trusted local evidence helper invoked with sys.executable
    [sys.executable, str(E / 'util/wtm_battery.py')],
    capture_output=True,
    text=True,
)
(OUT / 'wtm_breadth.txt').write_text(p.stdout + p.stderr)
if p.returncode:
    print((OUT / 'wtm_breadth.txt').read_text(), file=sys.stderr)
    raise SystemExit(p.returncode)
print(p.stdout.strip())
print('PASS audit scope markers present')
print('ALL EVIDENCE LEGS PASS')
