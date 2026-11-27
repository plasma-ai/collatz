"""Check all pd offsets and depth bounds in blocks 2 through 100; under one second. --quick has the same coverage.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3986_formal_h1_ramp_density/evidence/main.py
The default is full coverage; --quick reduces only the documented ranges.
Exact integer/rational/modular arithmetic; logs are diagnostic displays.
All required inputs are retained or reconstructed; output is disposable.
Written proofs, not finite extrapolation, establish infinite statements.
"""
import json
import sys
from pathlib import Path
from tools import evidence_parser
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from proof_checks import require, checker
import ramp

def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'result.json').write_text(json.dumps(ramp.rows,indent=2)+'\n')
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
