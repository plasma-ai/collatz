"""Check free representatives, charged norms and valid-word carry first tests.

Run from the repository root with uv run --no-sync python and this file.
Both default and --quick execute the same complete declared domains. Exact
integers, Fraction, SymPy and python-flint are used. Floating discovery is
not rerun and is not a premise. The finite checks establish no uniform selector.
All failures remain failures with Python -O. Expected memory is below four GiB.
"""
from pathlib import Path
import json
import subprocess
import sys
import time
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    for name in ('free_representatives', 'selection_replay', 'counterexamples',
                 'pattern_carries', 'pattern_order', 'downward_words',
                 'compensated_words', 'largest_prime'):
        command = [sys.executable, *(['-O'] if sys.flags.optimize else []),
                   str(HERE/'util'/(name+'.py'))]
        started = time.monotonic()
        log = OUTPUT/(name+'.txt')
        with log.open('w') as stream:
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, check=False)
        checker.check(name, result.returncode == 0, f'{time.monotonic()-started:.1f}s')
        if result.returncode:
            print(log.read_text()[-6000:])
            return checker.finish()
    def read(name):
        return json.loads((OUTPUT/(name+'.json')).read_text())
    local = read('pattern_carries')
    checker.check('2850 words and two global pairs', local['words'] == 2850 and local['pairs'] == 2)
    global_order = read('pattern_order')['records']
    checker.check('12668 further words and 71 pairs', sum(r['words'] for r in global_order) == 12668
                  and sum(r['pairs'] for r in global_order) == 71)
    down = read('downward_words')
    checker.check('five complete sparse lowering domains', [r['options'] for r in down['sources']]
                  == [1, 19, 3903, 3905, 2464] and all(
                      r['admissible_singles'] == r['admissible_pairs'] == 0 for r in down['sources']))
    box = down['sources'][1]['complete_downward_box']
    checker.check('complete 94-state downward box', box['checked'] == 524287 and not box['hits'])
    comp = read('compensated_words')
    checker.check('complete source-bounded two-site tests',
                  [(r['raisings'], r['congruent_pairs'], r['admissible_pairs']) for r in comp['sources']]
                  == [(2,0,0),(567,0,0),(5931,72,0),(5944,73,0),(3092,108,0)])
    checker.check('all 17 native controls in both word tests',
                  len(down['controls']) == len(comp['controls']) == 17)
    prime = read('largest_prime')
    checker.check('declared largest-prime domain', prime['summary']['tested'] == 38259
                  and len(prime['pairs']) == 29 and prime['summary']['collisions'] == 0)
    return checker.finish()


if __name__ == '__main__':
    sys.set_int_max_str_digits(0)
    raise SystemExit(main())
