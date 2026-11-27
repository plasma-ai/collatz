"""Replay finite valuation and quotient-lattice evidence, with every prefix cost.

Default coverage: 38 retained vectors and 20 exact factor repairs; three
same-word decoder witnesses; all 4096 prefixes for one decoder witness;
60 quotient forms; 16 direction-change tests; all 4096 local order-two
windows; 8192 complete-prefix variants; exact price inequalities to order 16.
Expected runtime: a few minutes, one FLINT thread, below 4 GiB.
--quick uses 24 quotient forms, four direction-change tests, 64 sampled local
windows, and 128 sampled prefix variants. Witnesses, decoder exhaustion,
counterexamples and price controls are unchanged. No finite panel proves
a cofinal claim. Every failure guard remains active with python -O.
"""

from fractions import Fraction as F
from functools import reduce
from itertools import product
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

from flint import fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
sys.path.insert(0, str(BASE / 'evidence' / 'util'))
sys.path.insert(0, str(HERE / 'util'))

from checks import require
from rectangular import kernel_basis, matrix, word
from forms import (analysis, area_check, bn_power, coefficient_profile, congruence,
                   cut, cut_coefficients, decode, enough, pair, q, quotient_data,
                   rows, setup, val, verify_vector, z)

WITNESSES = json.loads((HERE / 'assets' / 'witnesses.json').read_text())


def retained_vectors():
    divided = 0
    for i, rec in enumerate(WITNESSES['cases']):
        n, r = rec['n'], rec['r']
        st = setup(rec['bits'], n)
        verify_vector(st, r)
        result = analysis(st, r)
        p, b = result['P'], result['Q']
        if i == WITNESSES['cancellation_nonzero']:
            require(val(p) == 48 and val(b) == -520, 'Nonzero carry witness valuations')
            profile = coefficient_profile(st, r)
            require(profile[0] == -1165 and all(x < val(b) for x in profile),
                    'Refuted graded coefficient block')
            require(result['norm'].bit_length() == 838 and result['RG'] and not result['TG'],
                    'Real-gap and ternary-gap separation')
            require(5*result['norm']*3**st['E'] > 2**st['V'],
                    'Nonzero counterexample is outside the paid range')
        if i == WITNESSES['cancellation_zero']:
            require(p == b == 0 and result['norm'].bit_length() == 161,
                    'Zero-fibre carry witness')
            require(coefficient_profile(st, r)[:3] == [-1149, -1149, -1098],
                    'Nonzero coefficients in zero evaluated pair')
            require(5*result['norm']*3**st['E'] < 2**st['V'], 'Paid zero witness')
        if p or b:
            continue
        m, d = st['M'], st['d']
        aa, bb = 2**(3*m+7), 3**(2*m+5)
        quotient = [0]*d
        for k in range(d-1, -1, -1):
            value = r[k+1]+(aa*quotient[k+1] if k+1 < d else 0)
            require(value % bb == 0, 'Integral linear-factor quotient')
            quotient[k] = value//bb
        require(r[0] == -aa*quotient[0], 'Full factor reconstruction')
        require(max(map(abs, quotient))*(bb-aa) <= result['norm'], 'Factor height saving')
        repaired = quotient+[0]
        verify_vector(st, repaired)
        require(analysis(st, repaired)['TG'], 'Retained factor repair has ternary gap')
        divided += 1
    require(len(WITNESSES['cases']) == 38 and divided == 20, 'Declared vector coverage')

    cone = json.loads((BASE / 'refinements' / 'evidence' / 'assets' / 'cone.json').read_text())
    n, r = cone['n'], cone['r']
    bits = [0]*(9*n)
    bits[6*n:9*n] = map(int, cone['word'])
    st = setup(bits, n)
    verify_vector(st, r)
    result = analysis(st, r)
    require(result['TG'] and result['RG'] and result['unique'], 'Retained n=6 supplier')
    require(val(F(result['A'])) == 167 and val(F(result['B'])) == 1848,
            'Retained full-denominator valuations')
    require(126*abs(result['Q']) > 2**287*result['norm']*st['rho'], '287-bit real gap')
    require(2**st['V'] > 2**394*5*result['norm']*3**st['E'], '394-bit original paid margin')


def decoder_checks():
    for rec in WITNESSES['prefix_witnesses']:
        n, r = rec['n'], rec['r']
        st = setup(rec['bits'], n)
        verify_vector(st, r)
        p, b = pair(st, r)
        length = 6*n
        tail = (p/b-st['S'][length])/q**st['C'][length]
        prefixes, _ = decode(tail, length)
        require(rec['bits'][:length] in prefixes and len(prefixes) <= 2,
                'Same-word height-free compatibility')
        require(5*max(map(abs, r))*3**st['E'] > 2**st['V'], 'Expensive prefix witness')
        if n == 2:
            observed = []
            for pref in product((0, 1), repeat=length):
                changed = list(pref)+rec['bits'][length:]
                p1, b1 = pair(setup(changed, n), r)
                if not p1 or val(p1/b1) >= 0:
                    observed.append(list(pref))
            require(observed == prefixes, 'Decoder agrees with all 4096 prefixes')
    require(len(WITNESSES['prefix_witnesses']) == 3, 'Three retained compatible orders')
    count = 0
    for win in product((0, 1), repeat=6):
        bits = [0]*12+list(win)
        st = setup(bits, 2)
        k, _ = kernel_basis(matrix(bits, 16, 4, range(1, 3)))
        basis = sorted(rows(k), key=lambda r: max(map(abs, r)))
        r = next(r for r in basis if pair(st, r)[1])
        p, b = pair(st, r)
        prefixes, rejection = decode(p/b-st['S'][12], 12)
        require(not prefixes and rejection == 12, 'First decoder rejection on every local window')
        count += 1
    require(count == 64, 'Complete local decoder window coverage')


def quotient_panels(quick):
    count, failed_cuts = 0, set()
    for name in ('center', 'thue_morse'):
        for n in ((3, 4) if quick else (3, 4, 6, 8, 10)):
            bits = word(name, 9*n, 8*n)
            st, _, basis, g = quotient_data(bits, n)
            for j in (0, 2*n, 3*n, 4*n, 5*n, 6*n):
                rec = cut(st, basis, g, j)
                area_check(st, j, rec)
                if j == 0:
                    require(rec['a']*25*3**(2*st['E']) > (st['d']+1)*2**(2*st['V']),
                            'Full-prefix floor exceeds entire paid range')
                if j == 3*n:
                    require(enough(st, rec['a']), 'Local cut separates counting budget')
                    changed = [1]*j+bits[j:]
                    other = setup(changed, n)
                    require(matrix(changed, 8*n, 2*n, range(1, n+1)) ==
                            matrix(bits, 8*n, 2*n, range(1, n+1)), 'Kernel prefix independence')
                    require(cut_coefficients(st, basis, j) == cut_coefficients(other, basis, j),
                            'Exact prefix-cut coefficient independence')
                if j == 4*n and not enough(st, rec['a']):
                    failed_cuts.add((name, n))
                count += 1
            print(f'    quotient panel {name} n={n}', flush=True)
    require(count == (24 if quick else 60), 'Declared quotient coverage')
    if not quick:
        require(failed_cuts == {('center', 8), ('center', 10), ('thue_morse', 10)},
                'Exact failures of the stronger four-n truncation')


def direction_changes(quick):
    count = 0
    for name in ('center', 'thue_morse', 'ramp', 'period2'):
        for n in ((4,) if quick else (4, 6, 8, 10)):
            st, _, basis, g = quotient_data(word(name, 9*n, 8*n), n)
            j, h = 3*n, n//4
            sequence = [cut(st, basis, g, k) for k in range(j, j+h+1)]
            require(all(a['line'] != b['line'] for a, b in zip(sequence, sequence[1:])),
                    'Observed minimizing-line change at every tested cut')
            first, last = sequence[0], sequence[-1]
            require(first['line'] != last['line'], 'Endpoint direction change')
            require(first['index'] % last['index'] == 0, 'Nested lattice index')
            index = first['index']//last['index']
            delta = st['C'][j+h]-st['C'][j]
            require(index <= 3**(2*j*h+h*h+4*h+2*delta), 'Complete flag index bound')
            require(first['chi'] <= index**2 <= 3**(4*n*n), 'Direction-change shape implication')
            require(enough(st, first['a']), 'Direction-change paid supply')
            count += 1
    require(count == (4 if quick else 16), 'Declared direction-change coverage')


def local_windows(quick):
    best, worst, count = None, None, 0
    for code in range(0, 4096, 64 if quick else 1):
        bits = [0]*6+[int(x) for x in format(code, '012b')]
        st, _, basis, g = quotient_data(bits, 2)
        rec = cut(st, basis, g, 6)
        require(rec['chi'] <= 3**16 and enough(st, rec['a']), 'Local shape and floor')
        best = rec['a']/5 if best is None else min(best, rec['a']/5)
        worst = rec['chi'] if worst is None else max(worst, rec['chi'])
        count += 1
    require(count == (64 if quick else 4096), 'Declared local-window coverage')
    for key, data in WITNESSES['local_extremes'].items():
        st, _, basis, g = quotient_data(data['bits'], 2)
        rec = cut(st, basis, g, 6)
        require(rec['chi'] == F(*data['chi']) and rec['a']/5 == F(*data['lower2']),
                'Independent replay of retained local extreme')
        if not quick:
            value = worst if key == 'largest_aspect' else best
            require(value == F(*(data['chi'] if key == 'largest_aspect' else data['lower2'])),
                    'Exhaustive local extreme agrees')
    print(f'    exact local windows: {count}', flush=True)


def prefix_variants(quick):
    count = 0
    for name in ('center', 'thue_morse'):
        bits = word(name, 18, 16)
        bits[:12] = [0]*12
        st, _, basis, g = quotient_data(bits, 2)
        original = [pair(st, r) for r in basis[:2]]
        bs = [int(b*3**st['E']) for _, b in original]
        tails = [(p-b*st['S'][12])*3**st['E'] for p, b in original]
        beta = st['E']-4*37
        best, worst = None, None
        for code in range(0, 4096, 64 if quick else 1):
            pref = [int(x) for x in format(code, '012b')]
            changed = pref+bits[12:]
            other = setup(changed, 2)
            coefficients = [other['S'][12]*bs[i]+q**sum(pref)*tails[i] for i in range(2)]
            require(all(x.denominator == 1 for x in coefficients), 'Full prefix integral update')
            rec = congruence(g, *map(int, coefficients), 3**beta)
            require(enough(st, rec['a']), 'Full-prefix counting separation')
            best = rec['a']/5 if best is None else min(best, rec['a']/5)
            worst = rec['chi'] if worst is None else max(worst, rec['chi'])
            count += 1
        for data in (x for x in WITNESSES['prefix_extremes'] if x['word'] == name):
            # Reconstruct original forms; do not trust only the update recurrence.
            other = setup(data['bits'], 2)
            rec = cut(other, basis, g, 0)
            require(rec['a']/5 == F(*data['lower2']) and rec['chi'] == F(*data['chi']),
                    'Retained complete-prefix extreme')
            if not quick:
                value = best if data['label'] == 'smallest minimum' else worst
                target = data['lower2'] if data['label'] == 'smallest minimum' else data['chi']
                require(value == F(*target), 'Exhaustive complete-prefix extreme agrees')
    require(count == (128 if quick else 8192), 'Declared full-prefix coverage')
    print(f'    exact complete-prefix variants: {count}', flush=True)


def price_and_controls():
    require(3**41 < 2**65, 'Rational logarithm bound')
    for n in range(1, 17):
        bp = bn_power(n)
        s, v = 32*n*n+10*n, 120*n*n+75*n+7
        require(50**(n+1)*bp**2*3**(2*s*(n+1)) < 2**(v*(n+1)),
                'Same-order pencil price')
        if n >= 8:
            snext = 32*(n+1)**2+10*(n+1)
            power = (n+1)*(n+2)
            require(50**power*bp**(n+2)*bn_power(n+1)**(n+1)*3**((s+snext)*power)
                    < 2**(v*power), 'Consecutive-order pencil price')
        for p in (3, 5):
            m, d = 8*n, 2*n
            qq, zz = F(8, p*p), F(128, p**5)
            t = qq**m*zz
            rho = (d+1)*qq**(40*n*n+4*n-1)*zz**(9*n+1)/(1-t)
            area2 = F(2**(2*v), p**(4*s))*(1-t*t)/rho**2
            closed = F(64*p**(2*(16*n*n+33*n+3)), (d+1)**2)*(1-t)**2*(1-t*t)
            require(area2 == closed, 'Multiplier-dependent area identity')
            if p == 5:
                require(5**(68*n*n+46*n) > 2**v, 'Full quinary price prevents exclusion')
    for p, sign, seed in ((3, -1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 1),
                          (5, 1, 13), (5, 1, 17)):
        current, seen = seed, []
        while current not in seen and len(seen) < 100:
            seen.append(current)
            current = current//2 if current % 2 == 0 else (p*current+sign)//2
        require(current == seed and min(seen) > 0 and len(seen) < 100, 'Native signed cycle')

    n, m, d = 3, 24, 6
    bits = word('center', 27, m)
    am = matrix(bits, m, d, range(1, n+1))
    k, _ = kernel_basis(am)
    smaller, _ = kernel_basis(matrix(bits, m, d-1, range(0, n+1)))
    generators = [r+[0] for r in rows(smaller)]+[[0]+r for r in rows(smaller)]
    gg = fmpz_mat(generators)
    require(am*gg.transpose() == fmpz_mat(n, len(generators)), 'Integral ladder inclusion')
    hh = fmpz_mat([r for r in rows(gg.hnf()) if any(r)])
    numerator, denominator = int((hh*hh.transpose()).det()), int((k*k.transpose()).det())
    require(hh.nrows() == k.nrows() and numerator % denominator == 0, 'Full-rank ladder index')
    square = numerator//denominator
    index = isqrt(square)
    require(index*index == square, 'Exact integral ladder covolume quotient')
    for prime in (2, 3):
        while index % prime == 0:
            index //= prime
    require(index.bit_length() == 57, 'Nonsmooth image index cannot be discarded')


def weighted_bound_failure():
    for name in ('center', 'thue_morse'):
        for n in (8, 12):
            bits = word(name, 9*n, 8*n)
            am = matrix(bits, 8*n, 2*n, range(1, n+1))
            k, _ = kernel_basis(am)
            basis = rows(k)
            contents = [reduce(gcd, (r[j] for r in basis), 0) for j in range(2*n+1)]
            require(all(contents), 'Nonzero coordinate contents')
            thresholds = []
            for h in sorted(set(contents)):
                columns = [j for j, value in enumerate(contents) if value <= h]
                restricted = fmpz_mat([[int(am[i, j]) for j in columns] for i in range(n)])
                dimension = len(columns)-restricted.rank()
                while len(thresholds) < dimension:
                    thresholds.append(h)
            require(len(thresholds) == n+1, 'Complete support-rank threshold sequence')
            determinant2 = int((k*k.transpose()).det())
            # The unit-ball volume is at most 2^(n+1). Even replacing it
            # by that larger cube volume leaves the proposed upper bound
            # above the full coefficient budget. All comparisons are exact.
            lower_for_upper2 = F(determinant2, prod(thresholds[:-1])**2)
            e, v = 68*n*n+46*n, 120*n*n+75*n+7
            require(lower_for_upper2*25*3**(2*e) > 2**(2*v),
                    'Support/content Minkowski bound still exceeds paid ceiling')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [
        ('retained original forms, carry failures and exact repairs', retained_vectors),
        ('reverse decoder and fixed-word compatibility', decoder_checks),
        ('full quotient areas, original costs and truncation failures', lambda: quotient_panels(args.quick)),
        ('local direction changes with charged indices', lambda: direction_changes(args.quick)),
        ('local order-two window census', lambda: local_windows(args.quick)),
        ('complete-prefix order-two census', lambda: prefix_variants(args.quick)),
        ('rational-pencil inequalities, image index and native controls', price_and_controls),
        ('support/content bound failure at the complete price', weighted_bound_failure),
    ]
    for label, job in jobs:
        try:
            job()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
