"""Shared exact fixture and failure guard for the reference-bank evidence."""
import sys
from pathlib import Path

OLD_EVIDENCE = Path(__file__).resolve().parents[3]/'ordinary_bank_reductions'/'evidence'
sys.path.insert(0,str(OLD_EVIDENCE))
from util.fixed_input import target_parameter

P=243*(1<<3940)

def need(condition,message):
    if not condition:
        raise RuntimeError(message)
