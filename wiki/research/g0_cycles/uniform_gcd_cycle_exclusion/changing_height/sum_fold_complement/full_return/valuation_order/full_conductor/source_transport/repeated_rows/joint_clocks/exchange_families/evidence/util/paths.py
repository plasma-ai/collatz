"""Resolve retained evidence and disposable outputs from this file."""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / 'wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor'
JC = BASE / 'source_transport/repeated_rows/joint_clocks/evidence'
ASSETS = HERE.parent / 'assets'
OUTPUT = HERE.parent / 'output'


def write_result(name, result):
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / name).write_text(json.dumps(result, indent=2) + '\n')
