#!/usr/bin/env python3
"""Aggregate the L647 bridge evidence, FD-H calibration, and Q-7 cargo.

Runs three deterministic exact stdlib legs.  Default is the full check;
expected runtime under five seconds.  Exit 0 iff every leg exits 0.  Courtesy
transcripts are rewritten under output/ on every run.
"""
from pathlib import Path
import subprocess,sys
E=Path(__file__).resolve().parent; U=E/'util'; O=E/'output'; O.mkdir(exist_ok=True)
legs=[('probe_02_tif_bridge.py','bridge_breadth.txt'),('rep_clock_census.py','rep_clock.txt'),('rung_shadow_cargo.py','rung_shadow.txt')]
for script,outname in legs:
    p=subprocess.run([sys.executable,str(U/script)],capture_output=True,text=True,timeout=120)
    (O/outname).write_text(p.stdout+p.stderr)
    if p.returncode:
        print((O/outname).read_text(),file=sys.stderr); raise SystemExit(p.returncode)
    print(p.stdout.strip())
print('ALL EVIDENCE LEGS PASS')
