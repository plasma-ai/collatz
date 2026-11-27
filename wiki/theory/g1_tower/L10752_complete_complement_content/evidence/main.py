"""Exact full-gcd, adjacent-swap, specialized-root and resultant checks for balanced complement periods.

Default runtime: seconds. Exact integer/rational decisions; descriptive logs
only. Finite coverage does not prove the all-order claims or a universal H1
supplier. Dependencies: repository tools and SymPy. Run from repository root:
uv run --no-sync python -O wiki/theory/g1_tower/L10752_complete_complement_content/evidence/main.py
"""
import contextlib
import io
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'wiki/theory/g1_tower/L10752_complete_complement_content/evidence/util'))
import periodic as p
from tools import evidence_parser

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    captured=io.StringIO()
    with contextlib.redirect_stdout(captured):
        p.thue_content()
        p.abstract_gcd_and_swap()
        p.exact_swap_formula()
        p.specialized_roots()
        p.resultant_checks()
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    (output/'comparisons.jsonl').write_text(captured.getvalue())
    rows=[json.loads(line) for line in captured.getvalue().splitlines()]
    print(f'Completed {len(rows)} deterministic cases or test groups.')
    return p.CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
