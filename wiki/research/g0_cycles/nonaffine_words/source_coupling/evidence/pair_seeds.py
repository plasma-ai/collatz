# evidence: entry
"""Exact signed-pair scope, midpoint clocks and large-exponent native escapes.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/pair_seeds.py

Full and --quick have identical coverage. Exact standard-library integers,
tools.Checker, the sibling native_traces arithmetic and its retained 164-source
asset are required. Inputs resolve relative to the code; only disposable JSON
is written under output/. The full 15/24 composition census takes most of the
runtime, normally under a minute. There is no ordinary coverage or independent
review claim. L11645 and L11646 have complete finite witness coverage here.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from seed_banks import run as banks
from large_exponents import run as escapes
from full_count_class import run as count_class
from arithmetic import conductor, halves, literal, oddpart, step


def need(ok, message):
    if not ok:
        raise ValueError(message)


def check_banks():
    report = banks()
    need(report['counts'] == {
        'retained_same_conductor': 112, 'old_lower': 138, 'old_same': 137,
        'corrected_lower': 150, 'corrected_same': 148,
        'equal_exponent_rows': 1253, 'changed_midpoint_clock': 683,
    }, 'complete finite source and midpoint counts')
    failures = [r for r in report['rows'] if not r['flags']['corrected']['lower']]
    need(len(failures) == 14 and sum(r['retained_q'] == r['d'] for r in failures) == 13,
         'same-conductor failures')
    w = [1,1,1,1,1,1,1,1,5,2,1,1,1,2,2,1,3,
         1,1,1,1,1,1,1,1,1,2,2,1,6,1,1,1,5]
    row = next(r for r in failures if r['d'] == 14303 and r['word'] == w)
    need(sum(w) == 54 and conductor(w) == 14303 and any(h['plus'] for h in halves(w)),
         'L11646 native plus-linked source')
    need((row['minimum'], row['M']) == (463393, 36714175) and
         literal(w,14303)[0] == row['minimum'], 'L11646 source anchor and extrema')
    need(row['flags']['corrected']['n'] == 352, 'L11646 complete distinct seed bank')
    need(row['flags']['corrected']['basins'] == [
        {'K': 1, 'M': 14303, 'q': 1, 'seeds': 6},
        {'K': 34, 'M': 36714175, 'q': 14303, 'seeds': 65},
        {'K': 68, 'M': 4033973023, 'q': 14303, 'seeds': 103},
        {'K': 1092, 'M': 2570731, 'q': 14303, 'seeds': 178},
    ], 'L11646 complete basin classification')
    v = row['retained_return']
    need(row['retained_pair'] == [3,29] and row['retained_seed'] == 8148011,
         'L11646 non-antipodal witness')
    need((v['K'], v['M'], v['transient'], row['retained_q']) ==
         (17, 6435619, 129, 14303), 'L11646 smaller same-class target')
    need(row['tracking_lengths'] == [8,7,6,5,4,3,2,1,0,1,0,1,0,0,0,1,0],
         'literal midpoint tracking lengths')
    need([r['n'] for r in report['terminals']] == [2310, 2310], 'q0 finite banks')
    need(not report['terminals'][1]['lower'], 'q0 r<=5 terminal')
    need(sorted(r['target']['M'] for r in report['terminals'][0]['lower']) ==
         [134002709, 163666289, 164909861], 'q0 initial finite descents')


def check_escapes():
    rows = escapes()
    expected = [
        (1556,3,7,1,4576,15,346127429,False),
        (1556,8,12,1,4638,5,121975829,True),
        (3112,9,2,-1,9244,15,346127429,False),
        (3112,14,7,-1,9014,1,186793,True),
    ]
    need([(r['r'],r['i'],r['j'],r['sign'],r['transient'],r['target_K'],
           r['native_target_max'],r['descent']) for r in rows] == expected,
         'L11645 exact four trajectories and original ranks')
    need(all(r['order'] == 46698 and r['gcd'] == 186793 and
             r['reduced_forcing'] == r['target_conductor'] == 13 for r in rows),
         'L11645 full cancellation')
    need(all(r['source_K'] == 15 and r['source_M'] == 134002709 for r in rows),
         'L11645 original source rank')
    need((rows[1]['phase_i'],rows[1]['phase_j'],rows[3]['phase_i'],rows[3]['phase_j']) ==
         (88525703,57936259,133391969,58207699), 'L11645 literal source phases')
    need(rows[1]['target_word'] == [2,2,1,1,2] and rows[3]['target_word'] == [4],
         'L11645 actual target words')
    (HERE / 'output' / 'large_exponents.json').write_text(json.dumps(rows, indent=2)+'\n')


def check_midpoint_controls():
    controls = [([1,2],-1,3), ([1,1,1,2,1,1,4],-1,3),
                ([1,1,5],1,5), ([1,3,3],1,5), ([1,4],1,5),
                ([1,2],1,3), ([1,1,1,2,1,1,4],1,3)]
    for w,d,m in controls:
        xs = literal(w,d,m)
        n = len(xs)
        for i in range(n):
            for j in range(i+1,n):
                if w[i] == w[j]:
                    center = (xs[i]+xs[j])//2
                    target = oddpart(xs[(i+1)%n]+xs[(j+1)%n])
                    need(center%2 == 1 and step(center,d,m)[0] == target,
                         'literal signed/multiplier midpoint control')


def check_count_class():
    r = count_class()
    need(r == {'cycles': 54484, 'minimum': 109352117,
               'word': [1,2,1,2,1,2,2,1,2,1,2,2,1,2,2],
               'below_signed': 187, 'below_positive': 2063},
         'complete 15/24 count class and strict lower maxima')
    need(max(literal(r['word'],2428309)) == r['minimum'], 'minimum word literal replay')


def main():
    evidence_parser(__doc__).parse_args()
    (HERE / 'output').mkdir(exist_ok=True)
    checker = Checker()
    for name, test in [('signed banks', check_banks), ('large exponents', check_escapes),
                       ('midpoint controls', check_midpoint_controls),
                       ('full count class', check_count_class)]:
        try:
            test()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
