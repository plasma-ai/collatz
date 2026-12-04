"""Exact Frobenius countercycles and finite separability repair tests for L10133.

Run from the repository root using uv run --no-sync python and this path.
Default and --quick have identical finite coverage. No output file is written.
"""
from tools import Checker, evidence_parser
evidence_parser('Exact Frobenius countercycles and finite separability repair tests for L10133.').parse_args()
CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

from itertools import product
import json
from pathlib import Path
from sympy import Poly, Symbol
t = Symbol('t')

def inspect(p, aa, bb, word):
    a, b = (Poly(aa, t, modulus=p), Poly(bb, t, modulus=p))
    one = Poly(1, t, modulus=p)
    require(a.gcd(b).degree() == 0, 'a.gcd(b).degree() == 0')
    m, E = (len(word), sum(word))
    d = b ** E - a ** m
    if d.is_zero:
        return None
    cs = []
    for cut in range(m):
        c, total = (Poly(0, t, modulus=p), 0)
        for e in word[cut:] + word[:cut]:
            c = a * c + b ** total
            total += e
        cs.append(c)
    g = d.gcd(cs[0])
    q = d.exquo(g)
    lc = int(q.LC()) % p
    scalar = pow(lc, -1, p)
    q = q.mul_ground(scalar)
    ns = [c.exquo(g).mul_ground(scalar) for c in cs]
    require(all((b ** word[i] * ns[(i + 1) % m] == a * ns[i] + q for i in range(m))), 'all((b ** word[i] * ns[(i + 1) % m] == a * ns[i] + q for i in range(m)))')
    require(all((n.gcd(b).degree() == 0 for n in ns)), 'all((n.gcd(b).degree() == 0 for n in ns))')
    minimum_degree = min((n.degree() - q.degree() for n in ns))
    shifted = (a - b) * ns[0] + q
    plain = ns[0] + q
    for n in ns[1:]:
        shifted = shifted.gcd((a - b) * n + q)
        plain = plain.gcd(n + q)
    return dict(characteristic=p, A=str(a.as_expr()), B=str(b.as_expr()), word=list(word), denominator=str(q.as_expr()), denominator_degree=q.degree(), min_phase_degree=minimum_degree, shifted_gcd=str(shifted.monic().as_expr()), shifted_gcd_degree=shifted.degree(), plain_shifted_gcd_degree=plain.degree(), bound_degree=b.degree() + q.degree(), denominator_derivative_nonzero=not d.diff().is_zero, violates=minimum_degree > 0 and shifted.degree() > b.degree() + q.degree())
results = {'frobenius_controls': [], 'separable_tests': []}
for p in (2, 3):
    row = inspect(p, t ** (p + 1) + 1, t ** p, (1,) * (p * p - 1) + (p + 1,))
    require(row['violates'] and row['denominator_degree'] == 0, "row['violates'] and row['denominator_degree'] == 0")
    results['frobenius_controls'].append(row)
for p, db, da, word in ((2, 3, 5, (1, 1, 3)), (3, 2, 3, (1, 1, 1, 3))):
    count, positive, bad = (0, 0, [])
    for bc in product(range(p), repeat=db):
        bb = t ** db + sum((c * t ** j for j, c in enumerate(bc)))
        b = Poly(bb, t, modulus=p)
        for ac in product(range(p), repeat=da):
            aa = t ** da + sum((c * t ** j for j, c in enumerate(ac)))
            a = Poly(aa, t, modulus=p)
            if a.gcd(b).degree() or (b ** sum(word) - a ** len(word)).diff().is_zero:
                continue
            row = inspect(p, aa, bb, word)
            count += 1
            positive += row['min_phase_degree'] > 0
            if row['violates']:
                bad.append(row)
    out = dict(characteristic=p, degree_B=db, degree_A=da, word=list(word), separable_coprime_pairs=count, positive_at_infinity=positive, violations=bad)
    results['separable_tests'].append(out)
require([(r['separable_coprime_pairs'], r['positive_at_infinity'], len(r['violations'])) for r in results['separable_tests']] == [(128, 2, 0), (144, 0, 0)], "[(r['separable_coprime_pairs'], r['positive_at_infinity'], len(r['violations'])) for r in results['separable_tests']] == [(128, 2, 0), (144, 0, 0)]")
require([(r['min_phase_degree'], r['shifted_gcd_degree']) for r in results['frobenius_controls']] == [(9, 6), (32, 12)], "[(r['min_phase_degree'], r['shifted_gcd_degree']) for r in results['frobenius_controls']] == [(9, 6), (32, 12)]")

raise SystemExit(CHECKER.finish())
