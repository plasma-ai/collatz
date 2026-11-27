"""Check variable-height carry repairs and the strong binary pair obstruction.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/main.py

Exact integers and Fractions; full deterministic replay, no quick mode.
Required inputs are in assets/. All derived files are regenerated in output/.
Checks all nine specified level-two height languages, six complete seed scans
on the first source, every intermediate transport row, 27 repeats, the full
3003-composition nonbinary cell, all 46665 pairs of the binary witness, its
integer-form repairs, and ten native controls. Expected runtime: a few minutes.
Finite author evidence only. The uniform statements require their proofs;
ordinary-source selection and nonvanishing are not checked by this program.
"""
import json
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import affine_repair
import carry_checks
import height_carries
import height_mitm
from replay import binary_barrier, data, orbit, require, structural_pulse


def save(name, value):
    (HERE / 'output' / f'{name}.json').write_text(json.dumps(value, indent=2) + '\n')


def pulse_scope():
    """Exhaust the fixed binary pulse repair, without a random search."""
    w = tuple(map(int, '112111121212222222222'))
    k, a, n, d = data(w)
    g = gcd(n, d)
    weights = []
    s = 0
    for i, e in enumerate(w):
        weights.append(3**(k - 1 - i) * 2**s)
        s += e
    counts = [0, 0]
    admitted = []

    def visit(bits, total):
        if len(bits) == k:
            if w[-1] + bits[-1] - bits[0] < 1:
                return
            counts[bits[0]] += 1
            if total % g == 0:
                target = tuple(w[i] + bits[i] - bits[(i + 1) % k] for i in range(k))
                require(2 * data(target)[2] == 2**bits[0] * (2*n - total),
                        'full pulse numerator identity at either initial bit')
                admitted.append((bits, target))
            return
        i = len(bits)
        for bit in (0, 1):
            if i and w[i - 1] + bits[-1] - bit < 1:
                continue
            visit(bits + (bit,), total + bit * weights[i])

    visit((), 0)
    require(counts == [27648, 82944] and len(admitted) == 4,
            'complete legal pulse domain and four admitted patterns')
    rotations = {w, w[1:] + w[:1], w[-1:] + w[:-1]}
    require({target for _, target in admitted} == rotations,
            'only identity and the two rotations survive this repair')
    return dict(patterns_by_initial_bit=counts, admitted=admitted)


def weak_screen_fails(word):
    w, g, delta, xs = height_carries.source(word)
    for i, e in enumerate(w):
        if e != 1 or w[i - 1] != 2:
            continue
        r = n = 0
        while w[(i + r) % len(w)] == 1:
            r += 1
        while w[(i - n - 1) % len(w)] == 2:
            n += 1
        t = Fraction(xs[i] - delta, 2 * 3**n)
        h = Fraction(xs[i] + delta, 2**(r + 1))
        require(t.denominator == h.denominator == 1, 'native quotient integrality')
        if t < delta or h < delta:
            return True
    return False


def comparison_check():
    x = orbit((1, 1, 2, 2, 2, 2))[0]
    z = orbit((1, 2, 2))[0]
    d = data((1, 2, 2))[3]
    n = data((1, 2, 2))[2]
    j = d*x - n
    require(x == Fraction(221, 59) and z == Fraction(23, 5), 'complete comparison points')
    require(j == Fraction(-252, 59) and 0 < abs(j) < 18 < d*x+n,
            'actual cancellation succeeds while the triangle bound fails')
    return dict(source=str(x), comparison=str(z), cancellation=str(j), modulus=18)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    (HERE / 'output').mkdir(exist_ok=True)
    checker = Checker()
    inputs = json.loads((HERE / 'assets' / 'carry_inputs.json').read_text())
    try:
        first = json.loads(json.dumps(height_carries.test(inputs['original_failure']['word'], range(1, 7))))
        require([len(r['hits']) for r in first['levels']] == [0, 2, 2, 12, 13, 16],
                'six complete seed languages')
        require(all(r['seeds'] == 75842 for r in first['levels']), 'full smaller odd seed interval')
        require(first['levels'][1]['hits'] == inputs['fixed_level_two_targets'],
                'both fixed witnesses, all heights and carry rows')
        save('height_carries', first)
        checker.check('six complete seed scans and the two fixed repairs', True)

        expected = inputs['level_two_calibration']
        require(len(expected) == len({r['word'] for r in expected}) == 9, 'nine distinct exact sources')
        rows = []
        for row in expected:
            result = height_mitm.test(row['word'])
            hits = result['hits']
            require(all(result[key] == row[key] for key in ('K', 'A', 'G', 'delta')), 'original cell and full gcd')
            require((len(hits), sum(h['exact_gcd'] for h in hits), min(h['blocks'] for h in hits)) ==
                    (row['hits'], row['exact_gcd'], row['minimum_blocks']), 'complete height enumeration')
            require(all(h['blocks'] < row['A']-row['K'] for h in hits), 'every retained target lowers original blocks')
            require(weak_screen_fails(row['word']), 'rational calibration lies outside the weak ordinary screen')
            rows.append(result)
            print('Height language:', row['K'], row['A'], len(hits), 'targets', flush=True)
        save('height_mitm', rows)
        checker.check('all nine full-gcd height languages', True)

        checked = json.loads(json.dumps(carry_checks.run()))
        require(checked['height_repairs'] == expected, 'independent transport replay of every target')
        require(checked['repeated_presentations'] == inputs['repeated_presentations'], '27 repeated presentations')
        require(checked['free_height_completeness'] == inputs['complete_nonbinary_check'], 'complete nonbinary target domain')
        require(checked['hierarchy']['outside_ideal'] == inputs['cut_counterexample_and_repair'],
                'fixed-cut counterexample and free-height repair inputs')
        require(checked['native_controls'] == inputs['native_controls'], 'every retained native control input')
        save('carry_checks', checked)
        checker.check('all transport rows, rank charges, complete representations, and native controls', True)

        save('pulse_scope', pulse_scope())
        save('pair_and_forms', dict(binary_barrier=binary_barrier(), structural_pulse=structural_pulse(),
                                   comparison=comparison_check(), affine=affine_repair.run()))
        checker.check('fixed pulse scope, all binary pairs, and integer-form repairs', True)
    except Exception as exc:
        checker.check('complete exact replay', False, repr(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
