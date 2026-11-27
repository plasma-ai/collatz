"""Author evidence for exact priced-word selection and its obstructions.

Run from the repository root:
  uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/priced_words/main.py

Expected runtime below one minute. Exact integers and fractions only. Uses
the retained 27 literal trajectories, A14 retiming witness and the sibling
late_boundary/assets/fixed_source.json ordinary source. The default runs
all six declared panels and replays the assets independently. Generated
JSON and transcripts go only to ignored output/. No cached pass is read.

Finite domains: every reduced word through length11; every input1..27;
all shadow paths through depth12 and total division count26; three complete
1165-step power profiles; h1..40 and odd u<=41 native edits; eight specified
symbolic minimal spines. Uniform/all-clock conclusions use the linked
proofs. No convergence, global supplier or independent tier is certified.
"""

import contextlib
import io
import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    out = HERE/'output'
    out.mkdir(exist_ok=True)
    checker = Checker()
    panels = {}
    for name in ('count_charge','price_edits','shadow_optimality',
                 'counted_grammar','minimal_spine','power_profiles'):
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                result = runpy.run_path(str(HERE/'util'/f'{name}.py'))
        except Exception as error:
            checker.check(name, False, str(error))
            continue
        (out/f'{name}.txt').write_text(transcript.getvalue())
        panels[name] = result
        checker.check(name, result.get('CHECK_COUNT',0)>0)
        print(f"    {result.get('CHECK_COUNT',0)} explicit finite obligations")
    if len(panels) != 6:
        return checker.finish()
    cc = panels['count_charge']
    retained = json.loads((HERE/'assets/trajectories.json').read_text())
    checker.check('retained_complete_trajectories', retained == cc['certificates']
                  and [r['n'] for r in retained] == list(range(1,28)))
    grammar = panels['counted_grammar']
    retiming = json.loads((HERE/'assets/retiming.json').read_text())
    checker.check('retained_native_retiming', retiming == next(
        r for r in grammar['examples'] if r['A'] == 14))
    decode = grammar['decode']
    checker.check('positive_grammar_hole', not decode(1159,13))
    x, k, word = 3**8-10,-10,''
    for i in range(13):
        bit = x & 1
        word += 'O' if bit else 'E'
        if bit:
            k = 3*k+2**i
        x = (3*x+1)//2 if bit else x//2
    checker.check('native_positive_hole', word == 'OOOEEEEEOOEEO'
                  and x == 584 and k == 1159 and k+2**13 == 9351)
    checker.check('largest_power_greedy_failure',
                  ([2,3,4,5],0) in decode(179,6)
                  and (179-128)//3 == 17 and not decode(17,20))
    data = json.loads((HERE.parent/'late_boundary/assets/fixed_source.json').read_text())
    A0, period = 2*data['N0']//3+2, 2*data['P']//3
    guard = (14-A0)//4 * pow(period//4,-1,2**32) % 2**32
    checker.check('ordinary_retiming_guard', guard == 900244454
                  and (A0+period*guard-14) % 2**34 == 0
                  and data['j'] % 2**32 != guard)
    checker.check('retiming_period', pow(3,2**34,2**36) == 1)
    d,c0 = data['D'],data['C0']
    checker.check('pre_reserve_original_price',
                  64*d-81*2**36 == 458885829312
                  and 81*c0-145*d == 22998684003372)
    checker.check('minimal_terminal_original_price',
                  243*2**36-256*d == -7401820932864
                  and 661*d-243*c0 == -47719693595214)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
