#!/usr/bin/env python3
"""Fresh execution of the filed stage-(a) producer and disjoint audit."""
from __future__ import annotations
import argparse, subprocess, sys, time
from pathlib import Path
argparse.ArgumentParser().parse_args()
here=Path(__file__).resolve().parent; src=here.parent
out=src/'output'
rows=out/'fresh_stage_a_rows.jsonl'; result=out/'fresh_stage_a_result.json'; audit=out/'fresh_stage_a_audit.json'; log=out/'fresh_stage_a.log'
out.mkdir(parents=True, exist_ok=True)
cmds=[
 [sys.executable,str(src/'encoding_driver.py'),'--output',str(result),'--rows',str(rows)],
 [sys.executable,str(src/'independent_audit.py'),'--rows',str(rows),'--producer-result',str(result),'--output',str(audit)],
]
started=time.monotonic()
with log.open('w') as f:
 for cmd in cmds:
  f.write('COMMAND: '+' '.join(cmd)+'\n'); f.flush()
  cp=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=False)
  if cp.returncode: raise SystemExit(cp.returncode)
 f.write(f'WRAPPER_STATUS: complete\nELAPSED_SECONDS: {time.monotonic()-started:.6f}\n')
print(log.read_text())
