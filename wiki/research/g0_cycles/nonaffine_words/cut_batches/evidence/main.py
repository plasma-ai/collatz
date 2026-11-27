"""Exact cut, splice, merge and lower-period control evidence.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/cut_batches/evidence/main.py

Full and --quick run identical deterministic checks, normally in seconds.
Exact integer/Fraction arithmetic; dependencies are the local util modules and
tools.Checker/evidence_parser. All exact source words and controls are retained
in util/cuts.py. Recomputes every result; reads no private paths or cached data.
Checks complete finite cut/two-arc windows, arbitrary reordered submultisets,
literal merge identities and inverses, the prime control's full lower-period
classification, batch reach and positive rational intermediate rows.
Written proofs supply universal identities and the finite census reductions.
No ordinary-source selection or whole Collatz claim is checked or proved.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import batches, cuts, insertions, kernel_controls, merges, periods, reordering


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    reports = {}
    for module in (cuts, reordering, merges, kernel_controls, batches, periods, insertions):
        name = module.__name__.split('.')[-1]
        try:
            reports[name] = module.main()
        except (AssertionError, ArithmeticError, KeyError, ValueError) as error:
            checks.check(name, False, repr(error))
        else:
            checks.check(name, True)
            (output / f'{name}.json').write_text(json.dumps(reports[name], indent=2) + '\n')
    if 'cuts' in reports:
        checks.check('complete cut and two-arc window', reports['cuts']['identity_checks'] == 11734)
        source = reports['cuts']['prime_native']['source']
        checks.check('literal primitive prime source', source['integer'] and source['positive']
                     and source['period'] == 15 and source['maximum'] == '2188171493')
        w, d = (1,)*12 + (2, 3, 7), 13*186793
        congruent, integral, positive, large_prime = 0, 0, 0, 0
        for i in range(len(w)):
            for length in range(1, len(w)):
                word = cuts.arc(w, i, length)
                determinant = cuts.determinant(word, 3)
                large_prime += determinant % 186793 == 0
                if determinant % 13 == 0:
                    congruent += 1
                    row = cuts.candidate(word, 3, d)
                    integral += row['integer']
                    positive += row['integer'] and row['positive']
        checks.check('complete shared-prime cut census',
                     (congruent, integral, positive, large_prime) == (36, 16, 1, 0))
    if 'reordering' in reports:
        rows = reports['reordering']['prime_native']['positive_integer_targets']
        words = {tuple(row['word']) for row in rows.values() if row['nonconstant']}
        checks.check('four reordered prime targets', words == {
            (1, 1, 1, 2, 3), (1, 1, 1, 3, 2), (1, 1, 2, 1, 3), (1, 1, 3, 1, 2)})
        checks.check('reordering prime coverage', reports['reordering']['prime_native']['tested_necklaces'] == 1041)
        checks.check('U0 reordering noncollapse failure', not any(
            r['nonconstant'] for r in reports['reordering']['U0_native']['positive_integer_targets'].values()))
    if 'merges' in reports:
        checks.check('complete nonnegative pair window', reports['merges']['identity_checks'] == 210)
        checks.check('complete prime pair window', reports['merges']['prime_native']['tests'] == 48)
    if 'batches' in reports:
        actual = {tuple(r['primitive_word']): r['minimum_merge_count'] for r in reports['batches']['targets']}
        expected = {w: 5 for w in ((1,1,1,1,4), (1,1,1,2,3), (1,1,1,3,2), (1,1,2,2,2), (1,2,1,2,2))}
        expected.update({(1,1,2,1,3): 10, (1,1,3,1,2): 10})
        checks.check('complete nonnegative minimum-cost table', actual == expected)
    if 'insertions' in reports:
        report = reports['insertions']
        checks.check('complete signed-clock targets', len(report['targets']) == 7)
        checks.check('negative-clock control coverage', report['negative_clock_control_tests'] == 116)
        checks.check('no additional nonconstant control target', report['negative_clock_control_nonconstant'] == [])
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
