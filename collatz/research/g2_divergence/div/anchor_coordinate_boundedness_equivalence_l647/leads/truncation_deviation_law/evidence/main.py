#!/usr/bin/env python3
"""Replay the exact min-Phi census through all 2^24 bounded-run codes.

Default is the full check: a quick j<=14 calibration followed by the exhaustive
j<=24 tree (2^25-2 nonempty prefixes).  Expected runtime under five minutes on
the campaign host and O(24^2) retained state.  Exit 0 iff both runs reproduce
the adopted exact minima, the Phi<=1024 cutoff, and the twin control.  Courtesy
transcripts and a regenerated full JSON are rewritten under output/.
"""
from pathlib import Path
import subprocess,sys,json
E=Path(__file__).resolve().parent; U=E/'util/min_phi_census.py'; A=E/'assets/deep_results24.json'; O=E/'output';O.mkdir(exist_ok=True)
def run(args,out):
    p=subprocess.run([sys.executable,str(U),*args],capture_output=True,text=True,timeout=300)
    (O/out).write_text(p.stdout+p.stderr)
    if p.returncode:
        print((O/out).read_text(),file=sys.stderr);raise SystemExit(p.returncode)
    print(p.stdout.strip())
run(['--max-j','14','--asset',str(A)],'truncation_breadth.txt')
regen=O/'full_replay.json'
run(['--max-j','24','--asset',str(A),'--write',str(regen)],'truncation_full.txt')
ref=json.loads(A.read_text()); got=json.loads(regen.read_text())
assert len(got['rows'])==24 and got['scope']['nodes']==2**25-2
for j in (20,24):
    for key in ('code','D','N','n_min','phi_num','phi_den'):
        assert got['rows'][j-1][key]==ref['rows'][j-1][key]
# This is a floating rendering of exact fractions already checked above.
growth=got['rows'][23]['log2_min_phi']-got['rows'][19]['log2_min_phi']
assert abs(growth-ref['growth_20_to_24'])<1e-12
assert ref['counter_signal'] is False and growth>10
print(f'PASS exact endpoints imply recorded j=20..24 growth {growth:.12f} bits')
print('ALL EVIDENCE LEGS PASS')
