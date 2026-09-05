#!/usr/bin/env python3
"""Run the exact eventually-periodic profile and twin-control battery.

Default is the full 15-check survey battery; expected runtime under five
seconds.  It tests representative profiles and storage identities, while the
universal EP step remains the cited L260/T2 mathematical backbone.  Exit 0 iff
the battery exits 0.  The courtesy transcript is rewritten on every run.
"""
from pathlib import Path
import subprocess,sys
E=Path(__file__).resolve().parent;O=E/'output';O.mkdir(exist_ok=True)
p=subprocess.run([sys.executable,str(E/'util/probe_ep_class.py')],capture_output=True,text=True,timeout=120)
(O/'ep_breadth.txt').write_text(p.stdout+p.stderr)
if p.returncode:
    print((O/'ep_breadth.txt').read_text(),file=sys.stderr);raise SystemExit(p.returncode)
assert sum(line.startswith('PASS ') for line in p.stdout.splitlines())==15,p.stdout
assert 'ALL PASS' in p.stdout
print(p.stdout.strip())
print('ALL EVIDENCE LEGS PASS')
