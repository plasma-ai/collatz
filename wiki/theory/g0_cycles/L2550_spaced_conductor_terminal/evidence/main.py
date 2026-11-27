"""Exact finite evidence for L2549 and L2550, and bounded CRT controls.

Run from the repository root with uv run --no-sync python -O <this path>.
Integers, Fraction and SymPy; under one minute. No arbitrary-degree or
ordinary-source supplier claim is checked. All generated data is recomputed.
"""
import json
import subprocess
import sys
from pathlib import Path
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    (BASE / 'output').mkdir(exist_ok=True)
    check = Checker()
    for name in ('terminal', 'prime_powers', 'crt'):
        proc = subprocess.run([sys.executable, '-O', str(BASE / 'util' / (name+'.py'))], capture_output=True, text=True)
        check.check(name+' exact recomputation', proc.returncode == 0)
        if proc.returncode:
            print(proc.stdout, proc.stderr)
            return check.finish()
    rows = json.loads((BASE / 'output/crt.json').read_text())
    check.check('balanced CRT family', rows[0]['admissible_pairs'] == 8192 and len(rows[0]['seeds']) == 149 and rows[0]['classification'] == {'trivial_return':77,'escape':72})
    check.check('ordinary control seed coverage', [(r['name'],len(r['seeds'])) for r in rows[1:]] == [('minus5',1),('minus17',19),('negative5',1),('negative17',19),('five13',4),('five17',7),('five1',1),('offset59',86)])
    return check.finish()

if __name__ == '__main__':
    raise SystemExit(main())
