"""Replay finite phase, complete-energy and same-source scope checks.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/phase_filtration/evidence/main.py

The exact inputs are the integers, rational witnesses and finite ranges below.
All orbits, lattices, moments, convolutions and interval bounds are recomputed.
There are no scratch or cached-success inputs. Default and --quick run the same
checks. Allow two minutes and 4 GiB; typical use is substantially smaller.
The infinite conclusions are the written proofs of L11121-L11123. No finite
check here establishes an infinite H1 upper estimate or a phase sign theorem.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import reduce
from itertools import combinations_with_replacement
import json
from math import factorial, lcm, prod
from pathlib import Path

from mpmath import iv
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from tools import Checker, evidence_parser


def orbit(n, count, a=3, c=1):
    xs = [n]
    for _ in range(count):
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a*x+c)//2)
    return xs


def heads(xs, count):
    return [0]+[t+1 for t in range(count-1) if xs[t] % 2 == 0]


def lattice(n, count, check):
    xs = orbit(n, count)
    hs = heads(xs, count)
    fs = [sp.factorint(xs[h]+1) for h in hs]
    ps = sorted({2, 3} | {int(p) for f in fs for p in f})
    vs = [sp.Matrix([h]+[int(f.get(p, 0))-int(fs[0].get(p, 0)) for p in ps])
          for h, f in zip(hs, fs)]
    w = sp.Matrix([1]+[(p == 3)-(p == 2) for p in ps])
    basis = w
    rows = []
    for j, (h, v) in enumerate(zip(hs, vs)):
        H = hermite_normal_form(basis)
        try:
            coeff, params = H.gauss_jordan_solve(v)
        except ValueError:
            q = None
        else:
            check.check(f'{n}:{h} full integer-lattice coordinates', params.rows == 0)
            q = reduce(lcm, (int(x.q) for x in coeff), 1)
            check.check(f'{n}:{h} integer multiple belongs to old lattice',
                        H*(q*coeff) == q*v and all(x.q == 1 for x in q*coeff))
        rows.append(dict(head=h, end=hs[j+1] if j+1 < len(hs) else count, q=q))
        basis = basis.row_join(v)
    return ps, hs, vs, w, rows


def order_certificate(check):
    ps, hs, vs, w, rows = lattice(871, 53, check)
    coeffs = {4: -367, 18: -23, 24: 367, 31: -114,
              38: 218, 41: 57, 45: 23, 46: 92}
    rhs = -196*w
    for h, k in coeffs.items():
        rhs += k*vs[hs.index(h)]
    check.check('actual head-52 order divides 367', hs[-1] == 52 and rhs == 367*vs[-1])
    weights = {2: 77, 3: 61, 5: 363, 7: 117, 11: 193, 13: 41,
               23: 289, 29: 82, 47: 1, 59: 128, 73: 355, 109: 217,
               127: 50, 131: 177, 191: 95, 599: 223, 1063: 226,
               1889: 229, 8501: 335}
    sep = sp.Matrix([16]+[weights.get(p, 0) for p in ps])
    check.check('actual head-52 modular separator kills every old generator',
                all(int((sep.T*v)[0]) % 367 == 0 for v in [w]+vs[:-1]))
    check.check('actual head-52 modular separator forces divisibility by 367',
                int((sep.T*vs[-1])[0]) % 367 == 1 and rows[-1]['q'] == 367)
    # sqrt(2)-1 < 5/12 follows by squaring 17/12 > sqrt(2).
    check.check('one-row contraction rational envelope', Q(17, 12)**2 > 2)
    u = Q(5, 12)**367
    bound = 2*u/(367*(1-u))
    check.check('full order-367 signed mean below 10^-141', bound < Q(1, 10**141))
    return dict(coefficients=coeffs, separator=weights, time_weight=16,
                order=367, signed_mean_upper=str(bound))


def mpf_fraction(x):
    sign, mantissa, exponent, _ = x
    return (-1 if sign else 1)*Q(mantissa)*Q(2)**exponent


def phase_signs(check, count=4096):
    iv.dps = 40
    totals = {2: iv.mpf(0), 3: iv.mpf(0)}
    for j in range(count):
        theta = (2*j+1)*iv.pi/count
        c1, c2, c3 = iv.cos(theta), iv.cos(2*theta), iv.cos(3*theta)
        B2 = 2+2*c1
        A = 2+B2
        free = iv.log((A+iv.sqrt(A*A-4*B2))/2)
        totals[2] += iv.log(4+4*c1+2*c2)-free
        totals[3] += iv.log(4+2*c1+2*c2+2*c3)-free
    expected = {2: (Q(-138961, 10**6), Q(-135891, 10**6)),
                3: (Q(11257, 500000), Q(26351, 10**6))}
    result = []
    for m, total in totals.items():
        lo, hi = map(mpf_fraction, (total/count)._mpi_)
        # Angular Lipschitz constant m+2, midpoint mean error <= pi*(m+2)/(2Q).
        error = Q(22, 7)*(m+2)/(2*count)
        lo, hi = lo-error, hi+error
        elo, ehi = expected[m]
        check.check(f'positive phase model m={m} rigorous enclosure', elo <= lo <= hi <= ehi)
        check.check(f'positive phase model m={m} certified sign', hi < 0 if m == 2 else lo > 0)
        result.append(dict(m=m, interval=[str(elo), str(ehi)], midpoints=count))
    return result


def harmonic_tails(check):
    fixtures = {97: {9: 11}, 871: {52: 0, 54: 14, 57: 19, 76: 35, 84: 26, 90: 6}}
    expected_q = {97: {9: 1}, 871: {52: 367, 54: 1, 57: 1, 76: 1, 84: 1, 90: 1}}
    expected_tail = {97: {9: Q(0), 14: Q(85237, 10**6)},
                     871: {76: Q(1687, 250000), 84: Q(2309, 250000), 91: Q(609, 50000)}}
    iv.dps = 40
    result = []
    for n, cuts in expected_tail.items():
        _, _, _, _, rows = lattice(n, max(cuts), check)
        finite = {r['head']: r['q'] for r in rows if r['head'] and r['q'] is not None}
        check.check(f'{n} complete nonfree head list', finite == expected_q[n])
        tails = []
        for r in rows:
            q, h = r['q'], r['head']
            if not h or q is None:
                upper = Q(0)
                L = None
            else:
                L = fixtures[n][h]
                b = iv.mpf(r['end']-h)
                rho = b/(iv.sqrt(1+b*b)+1)
                u = rho**q
                tail = 2*u**(L+1)/(q*(L+1)*(1-u))
                upper = mpf_fraction(tail._mpi_[1])
            tails.append((r['end'], upper))
            r['cutoff'] = L
        for cut, claimed in cuts.items():
            upper = sum((v for end, v in tails if end <= cut), Q(0))
            check.check(f'{n}:{cut} outward complete harmonic-tail bound', upper <= claimed)
        result.append(dict(n=n, blocks=rows, upper_bounds={str(k): str(v) for k, v in cuts.items()}))
    return result


def moment_pair(n, start, end, k):
    vs = [x+1 for x in orbit(n, end)[:end]]
    actual, fresh = Counter(), Counter()
    for ts in combinations_with_replacement(range(end), k):
        weight = factorial(k)//prod(factorial(m) for m in Counter(ts).values())
        row = (sum(ts), prod(vs[t] for t in ts))
        actual[row] += weight
        fresh[row+(sum(t >= start for t in ts),)] += weight
    return sum(m*m for m in actual.values()), sum(m*m for m in fresh.values())


def signed_moments(check):
    cases = [(97, 9, 14), (871, 54, 57), (871, 57, 61),
             (871, 76, 83), (871, 84, 89), (871, 90, 91)]
    rows = []
    for n, start, end in cases:
        pairs = [moment_pair(n, start, end, k) for k in (1, 2, 3)]
        check.check(f'{n}:{start}-{end} nonnegative exact moment differences',
                    all(a >= f for a, f in pairs))
        check.check(f'{n}:{start}-{end} first three complete moment pairs',
                    pairs == [(14, 14), (822, 714), (79334, 59144)] if n == 97
                    else all(a == f for a, f in pairs))
        rows.append(dict(n=n, start=start, end=end, moment_pairs=pairs))
    lam = Q(1, 60236288)
    leading = 54*lam**2
    tail = (lam*14**2)**3/(3*(1-lam*14**2))
    check.check('native 97 signed saving with complete series tail',
                0 < lam*14**2 < 1 and 0 < tail < leading)
    check.check('native 97 complete return remains positive at the signed scale',
                5*lam-411*lam**2 > 0)
    xs = orbit(97, 14)
    # eta_9=w eta_4^2 includes both time and prime exponents.
    check.check('native 97 exact full-character quadratic relation',
                9 == 1+2*4 and Q(xs[9]+1, xs[0]+1) == Q(3, 2)*Q(xs[4]+1, xs[0]+1)**2)
    return dict(rows=rows, lambda_witness=str(lam), leading=str(leading), tail=str(tail))


def complete_energies(check):
    xs = orbit(4, 3)
    graph = {(t, Q(x+1, 5)): Q(1) for t, x in enumerate(xs[:3])}
    h = {(0, Q(1)): Q(1), (1, Q(3, 5)): Q(-3, 16),
         (2, Q(2, 5)): Q(-3, 16), (1, Q(2, 3)): Q(-3, 16)}
    product = defaultdict(Q)
    for (t, r), v in graph.items():
        for (u, q), z in h.items():
            product[(t+u, r*q)] += v*z
    energy = sum(v*v for v in h.values())+sum(v*v for v in product.values())
    check.check('source 4 full normalized correction including time-four rows',
                energy == Q(55, 16) and max(t for (t, _), v in product.items() if v) == 4)
    rows = []
    for a, c, n, period in [(3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 13, 7)]:
        count = 3*period
        xs = orbit(n, count, a, c)
        check.check(f'control {(a, c, n)} periodic states and positive marks',
                    all(xs[t] == xs[t+period] for t in range(count-period))
                    and all((a-2)*x+c > 0 for x in xs))
        coeffs = Counter()
        for t, x in enumerate(xs[:count]):
            mark = (a-2)*x+c
            coeffs[(t, mark)] += 1
            coeffs[(t+period, mark)] -= 1
        energy = 2+sum(v*v for v in coeffs.values())
        check.check(f'control {(a, c, n)} complete periodic multiplier energy', energy == 2+2*period)
        rows.append(dict(a=a, c=c, n=n, period=period, energy=energy))
    return dict(source4='55/16', controls=rows)


def private_directions(check):
    n, count = 871, 84
    xs = orbit(n, count)
    hs = heads(xs, count)
    fs = [sp.factorint(xs[t]+1) for t in hs]
    ps = sorted({int(p) for f in fs for p in f if p not in (2, 3)})
    mat = sp.Matrix([[int(f.get(p, 0)) for f in fs] for p in ps])
    basis = list(mat.rref()[1])
    rank = len(basis)
    directions = []
    for j in range(len(hs)):
        others = mat[:, [i for i in range(len(hs)) if i != j]]
        if others.rank() == rank:
            continue
        direction = next((v for v in others.T.nullspace() if (v.T*mat[:, j])[0]), None)
        if not check.check(f'private head {hs[j]} separator exists', direction is not None):
            continue
        direction *= reduce(lcm, (int(x.q) for x in direction), 1)
        values = list(direction.T*mat)
        check.check(f'private head {hs[j]} integer separating vector',
                    all(x.q == 1 for x in direction) and values[j] != 0
                    and all(values[i] == 0 for i in range(len(hs)) if i != j))
        directions.append(dict(head=hs[j], self_pairing=int(values[j]),
                               primes={str(p): int(x) for p, x in zip(ps, direction) if x}))
    check.check('source 871 full-cut head count, rank and private count',
                (len(hs), rank, len(directions)) == (31, 24, 18))
    groups = [[4, 18, 24, 38, 45, 52, 54, 76], [0, 31, 41, 57]]
    moments = []
    for group in groups:
        times = []
        for h in group:
            j = hs.index(h)
            times.extend(range(h, hs[j+1] if j+1 < len(hs) else count))
        counts = Counter((i+j, (xs[i]+1)*(xs[j]+1)) for i in times for j in times)
        fourth = sum(v*v for v in counts.values())
        group_rank = mat[:, [hs.index(h) for h in group]].rank()
        moments.append(dict(heads=group, rank=group_rank, rows=len(times), fourth=fourth))
    check.check('dependent block groups exceed the private-circle fourth-moment constant',
                [(r['rank'], r['rows'], r['fourth']) for r in moments]
                == [(4, 27, 3531), (2, 11, 423)]
                and all(r['fourth'] > 2*r['rows']**2 for r in moments))
    return dict(n=n, cut=count, directions=directions, groups=moments)


def finite_realizers(check):
    fixtures = [(97, 14, 20, 646144, 677531091041, [13, 17, 19, 29, 31]),
                (871, 12, 20, 43, 45089639, [5, 7, 11])]
    rows = []
    for n, count, window, m, new, primes in fixtures:
        xs, ys = orbit(n, window), orbit(new, window)
        hs = heads(xs, count)
        check.check(f'{n} moving realizer exact source and parity window',
                    new == n+2**window*m and len(primes) == len(hs)
                    and all(x % 2 == y % 2 for x, y in zip(xs[:window], ys[:window])))
        odd = 0
        affine_ok = True
        for t in range(window+1):
            affine_ok &= ys[t] == xs[t]+3**odd*2**(window-t)*m
            odd += xs[t] % 2
        check.check(f'{n} moving realizer every affine row', affine_ok)
        check.check(f'{n} moving realizer private primes',
                    all(sp.isprime(p) and p >= 5 and (ys[hs[j]]+1) % p == 0
                        and all((ys[h]+1) % p for i, h in enumerate(hs) if i != j)
                        for j, p in enumerate(primes)))
        rows.append(dict(n=n, cut=count, window=window, m=m, new=new, heads=hs, primes=primes))
    for n, count, a, c in [(871, 91, 3, 1), (97, 20, 3, 1),
                           (5, 40, 3, -1), (13, 40, 5, 1), (7, 40, 5, 1)]:
        xs, ks, odd = orbit(n, count, a, c), [], 0
        for t in range(count):
            ks.append(a**odd*2**(count-t))
            odd += xs[t] % 2
        pairs = Counter((i+j, ks[i]+ks[j]) for i in range(count) for j in range(count))
        check.check(f'{a},{c},{n} exact homogeneous timed fourth moment',
                    sum(v*v for v in pairs.values()) == 2*count**2-count)
    check.check('finite parity agreement does not preserve future present domination',
                9 % 4 == 1 and orbit(9, 2)[2] == 7 and 3*3-2*2 > 3)
    check.check('odd parity alone does not specify depth', (1+1) % 4 != 0 and (3+1) % 4 == 0)
    return rows


def frozen_scope(check):
    rows = []
    for count, expected in [(64, 0), (128, 4), (256, 41)]:
        xs, ks, odd = orbit(63728127, count), [], 0
        for t in range(count):
            ks.append(3**odd*2**(count-t))
            odd += xs[t] % 2
        near4 = near6 = exact_actual = exact_hom = comparisons = 0
        for total in range(2*count-1):
            pairs = [(i, total-i) for i in range(max(0, total-count+1), min(count-1, total//2)+1)]
            for index, (i, j) in enumerate(pairs):
                for k, l in pairs[index+1:]:
                    difference = abs(ks[i]+ks[j]-ks[k]-ks[l])
                    scale = max(ks[i], ks[j], ks[k], ks[l])
                    near4 += 10000*difference < scale
                    near6 += 1000000*difference < scale
                    exact_hom += difference == 0
                    exact_actual += xs[i]+xs[j] == xs[k]+xs[l]
                    comparisons += 1
        check.check(f'frozen-source finite near-relations at cut {count}',
                    near4 == expected and near6 == exact_hom == exact_actual == 0)
        rows.append(dict(count=count, comparisons=comparisons, below_1e4=near4, below_1e6=near6))
    xs = orbit(871, 116)
    check.check('source 871 frozen-limit diagnostic is eventually periodic', xs[112:116] == [2, 1, 2, 1])
    return rows


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    report = dict(order=order_certificate(check), phase_signs=phase_signs(check),
                  harmonic_tails=harmonic_tails(check), signed_moments=signed_moments(check),
                  energies=complete_energies(check), private=private_directions(check),
                  realizers=finite_realizers(check), frozen_scope=frozen_scope(check))
    out = Path(__file__).resolve().parent / 'output'
    out.mkdir(exist_ok=True)
    (out / 'finite_checks.json').write_text(json.dumps(report, indent=2)+'\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
