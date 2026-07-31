#!/usr/bin/env python3
"""Bounded fresh execution of the filed stage-(a) producer and disjoint audit."""
from __future__ import annotations
import argparse, subprocess, sys, time
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument('--timeout-seconds',type=int,required=True); a=p.parse_args()
here=Path(__file__).resolve().parent; repo=here.parents[4]
src=repo/'math/g2_divergence/L568_coset_minimum_reduction/routes/yah_termination_certificates/evidence'
rows=here/'fresh_stage_a_rows.jsonl'; result=here/'fresh_stage_a_result.json'; audit=here/'fresh_stage_a_audit.json'; log=here/'fresh_stage_a.log'
cmds=[
 [sys.executable,str(src/'encoding_driver.py'),'--output',str(result),'--rows',str(rows)],
 [sys.executable,str(src/'independent_audit.py'),'--rows',str(rows),'--producer-result',str(result),'--output',str(audit)],
]
deadline=time.monotonic()+a.timeout_seconds
with log.open('w') as f:
 for cmd in cmds:
  remaining=max(1,deadline-time.monotonic()); f.write('COMMAND: '+' '.join(cmd)+'\n'); f.flush()
  cp=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,timeout=remaining,check=False)
  if cp.returncode: raise SystemExit(cp.returncode)
 f.write(f'WRAPPER_STATUS: complete\nELAPSED_SECONDS: {a.timeout_seconds-(deadline-time.monotonic()):.6f}\n')
print(log.read_text())
