#!/usr/bin/env python3
"""Bounded wrapper around the repository's exact L564 census utility."""
from __future__ import annotations
import argparse, subprocess, sys, time
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--threshold',type=int,required=True)
p.add_argument('--depth',type=int,required=True)
p.add_argument('--cross-check-depth',type=int,default=9)
p.add_argument('--timeout-seconds',type=int,required=True)
p.add_argument('--output',type=Path,required=True)
a=p.parse_args()
repo=next(parent for parent in Path(__file__).resolve().parents if (parent/'tools'/'tools').is_dir())
source=repo/'collatz/theory/wall/wallk/L564_backward_walk_duality_certificates/evidence/util/census.py'
cmd=[sys.executable,str(source),'--threshold',str(a.threshold),'--depth',str(a.depth),'--cross-check-depth',str(a.cross_check_depth)]
start=time.monotonic()
with a.output.open('w') as out:
    out.write(f"COMMAND: {' '.join(cmd)}\nWALL_GUARD_SECONDS: {a.timeout_seconds}\n")
    out.flush()
    try:
        cp=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,timeout=a.timeout_seconds,check=False)
        rc=cp.returncode
        status='complete' if rc==0 else f'exit-{rc}'
    except subprocess.TimeoutExpired:
        rc=124; status='timeout'
    out.write(f"\nWRAPPER_STATUS: {status}\nELAPSED_SECONDS: {time.monotonic()-start:.3f}\n")
print(f"status={status} exit={rc} output={a.output}")
raise SystemExit(rc)
