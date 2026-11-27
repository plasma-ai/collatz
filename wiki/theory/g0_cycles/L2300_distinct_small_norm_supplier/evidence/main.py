"""Exact refutation evidence for L2300.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2300_distinct_small_norm_supplier/evidence/main.py
Two primitive positive rational 3x+1 odd cycles W3 and W4, K=306 and
exponent total 485, have minimum above one; every odd pair difference and
every canonical annular triangle is nonzero with two-prime norm at least
one, and the two smallest distinct norms sum to at least six. The actual
unit combination of those two members has norm below one, and their
stripped numerators are coprime. Norm conservation along shared exponents
is checked on W3. Primitive shared-anchor pair-plus-triangle certificates
are replayed on both refuting words. W1's two smallest distinct norms are
also replayed. On W3/W4 the two smallest norms also differ by less than
two, and their signed unit difference is checked as a strict certificate.
Standard library and tools.Checker; exact integers and Fractions; allow
about two minutes and 512 MiB (`--quick` checks W3 only). Reads
assets/refuting_words.json, L2289's held W1 and the shared research helper
util/circuits.py, resolving paths from this file; writes no files.
Refutes only the rational selector; it does not bear on any integer cycle.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT/'wiki/research/g0_cycles/dyadic_hole_lifting/evidence'))
from util import circuits  # noqa: E402

CHECKER = Checker(quiet=True)
CAP = 8


def require(condition, message):
    """Record an obligation and stop if it fails."""
    CHECKER.check(message, condition)
    if not condition:
        raise RuntimeError(message)


def expand(runs):
    """Expand [exponent, repeat] runs into an exponent word."""
    return [a for a, r in runs for _ in range(r)]


def members(name, w):
    """Return the cycle data and every distinct original-family norm below CAP."""
    K = len(w)
    require(K == 306 and sum(w) == 485, f'{name}: K=306 and exponent total 485')
    require(all(w[r:]+w[:r] != w for r in range(1, K)), f'{name}: primitive word')
    xs, us, ts = circuits.cycle(w)
    require(min(xs) > 1, f'{name}: every odd state exceeds one')
    d = lcm(*(x.denominator for x in xs))
    require(gcd(d, 6) == 1 and d > 1, f'{name}: common denominator prime to six')
    ns = [int(x*d) for x in xs]
    D = lcm(*(u.denominator for u in us))
    require(D == d, f'{name}: annular and odd denominators agree')
    un = [int(u*D) for u in us]
    low, ok, count, many = {}, True, 0, 0
    for a, b in combinations(range(K), 2):
        v = ns[a]-ns[b]
        s = circuits.strip23(v)
        ok = ok and v != 0 and s >= d
        if v and s < CAP*d:
            many += 1
            low.setdefault(s, (v, ('pair', (a, b), (1, -1))))
        count += 1
    require(ok and count == 46665, f'{name}: all 46665 pair differences are nonzero with norm at least one')
    ok, count = True, 0
    for ids in combinations(range(K), 3):
        order, cs = circuits.coefficients(ids, us, ts)
        v = sum(c*un[i] for c, i in zip(cs, order))
        s = circuits.strip23(v)
        ok = ok and v != 0 and s >= d
        if v and s < CAP*d:
            many += 1
            low.setdefault(s, (v, ('triangle', order, tuple(cs))))
        count += 1
    require(ok and count == 4728720,
            f'{name}: all 4728720 canonical triangles are nonzero with norm at least one')
    return xs, ns, d, low, many


def check_refuting(name, w, expected, many_expected=None):
    """Check that neither alternative of L2300 holds, and what survives."""
    xs, ns, d, low, many = members(name, w)
    keys = sorted(low)
    require(len(keys) >= 2, f'{name}: at least two distinct norms below {CAP}')
    A, B = keys[0], keys[1]
    require(A+B >= 6*d, f'{name}: the two smallest distinct norms sum to at least six')
    if many_expected is not None:
        require(many == many_expected, f'{name}: {many_expected} members have norm below {CAP}')
    labels = [low[k][1] for k in keys]
    require(labels == expected, f'{name}: the distinct norms below {CAP} occur at the stated members')
    # The L2298 unit combination of the two smallest members, as an actual value.
    v, w2 = low[A][0], low[B][0]
    u, z = abs(v)//A, abs(w2)//B
    eps = -1 if A % 3 == B % 3 else 1
    value = (1 if v > 0 else -1)*z*v+eps*(1 if w2 > 0 else -1)*u*w2
    require(value == u*z*(A+eps*B) and value != 0, f'{name}: unit combination is the nonzero value uz(A+eps*B)')
    unit = Fraction(circuits.strip23(value), d)
    require(unit < 1, f'{name}: the actual unit combination has norm below one')
    require(gcd(A, B) == 1, f'{name}: the two smallest stripped numerators are coprime')
    require(0 < B-A < 2*d, f'{name}: the two smallest distinct norms differ by less than two')
    difference = (1 if v > 0 else -1)*z*v-(1 if w2 > 0 else -1)*u*w2
    require(difference == u*z*(A-B) and difference != 0,
            f'{name}: the signed unit difference is a nonzero actual combination')
    require(circuits.strip23(difference) < d,
            f'{name}: the size-gap repair has a strict nonzero norm')
    return {'min': float(min(xs)), 'nu1': float(Fraction(A, d)), 'nu2': float(Fraction(B, d)),
            'sum': float(Fraction(A+B, d)), 'unit': float(unit), 'distinct': len(keys),
            'members_below_cap': many, 'norm_gap': float(Fraction(B-A, d))}


def check_conservation(name, w):
    """Lemma N on pairs: equal exponents at i and j conserve the stripped difference."""
    xs, us, ts = circuits.cycle(w)
    d = lcm(*(x.denominator for x in xs))
    ns = [int(x*d) for x in xs]
    K, hits, ok = len(w), 0, True
    for i, j in combinations(range(K), 2):
        if w[i] == w[j]:
            hits += 1
            ok = ok and (circuits.strip23(ns[i]-ns[j]) ==
                         circuits.strip23(ns[(i+1) % K]-ns[(j+1) % K]))
    require(ok and hits > 0, f'{name}: every pair with a shared exponent conserves its norm')
    return hits


def check_bounded_repair(name, w, pair, triple, multipliers, expected, bound):
    """Replay a primitive shared-anchor pair-plus-triangle certificate."""
    _, us, ts = circuits.cycle(w)
    i, j = pair
    ids, cs = circuits.coefficients(triple, us, ts)
    p, q = multipliers
    require(ts[i] == ts[j], f'{name}: the pair has equal literal heights')
    require(len(set(pair) & set(ids)) == 1,
            f'{name}: the canonical triangle and pair share exactly one label')
    require(0 < abs(p) <= 3 and 0 < abs(q) <= 3 and gcd(p, q) == 1,
            f'{name}: the primitive multiplier direction has height at most three')
    vector = {i: p, j: -p}
    for a, c in zip(ids, cs):
        vector[a] = vector.get(a, 0) + q*c
    common = gcd(*vector.values())
    vector = {a: c//common for a, c in vector.items() if c}
    require(vector == expected and gcd(*vector.values()) == 1,
            f'{name}: the primitive combination is the stated four-point vector')
    require(sum(vector.values()) == 0 and
            sum(c*(1 << ts[a]) for a, c in vector.items()) == 0,
            f'{name}: both annular kernel equations hold')
    value = sum(c*us[a] for a, c in vector.items())
    require(value != 0, f'{name}: the four-point value is nonzero')
    result = circuits.norm(value)
    require(result < bound < 1, f'{name}: the bounded repair is a strict certificate')
    return float(result)


def check_gap_first_tests():
    """Check specific large-norm gap witnesses and the four full controls."""
    held = json.loads((ROOT/'wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/'
                       'refuting_words.json').read_text())
    output = {}
    for name, members_to_use, bound in (
        ('W1', (('pair', (0, 10)), ('triangle', (7, 11, 6))), Fraction(1, 50)),
        ('W2', (('triangle', (0, 6, 8)), ('triangle', (4, 6, 1))), Fraction(1, 20)),
    ):
        xs, us, ts = circuits.cycle(expand(held[name]))
        d = lcm(*(x.denominator for x in xs))
        values, vectors = [], []
        for kind, ids in members_to_use:
            if kind == 'pair':
                vector = {ids[0]: 1, ids[1]: -1}
            else:
                order, cs = circuits.coefficients(ids, us, ts)
                vector = {i: c*(1 << ts[i]) for i, c in zip(order, cs)}
            require(sum(vector.values()) == 0, f'{name}: original gap member is odd zero-sum')
            value = sum(c*xs[i] for i, c in vector.items())
            require(value != 0, f'{name}: original gap member is nonzero')
            values.append(int(value*d))
            vectors.append(vector)
        v, w = values
        a, b = circuits.strip23(v), circuits.strip23(w)
        gap = Fraction(abs(a-b), d)
        require(0 < gap < bound < 2, f'{name}: specified distinct norms have the stated small gap')
        u, z = abs(v)//a, abs(w)//b
        p = (1 if v > 0 else -1)*z
        q = -(1 if w > 0 else -1)*u
        left, right = vectors
        raw = {i: p*left.get(i, 0)+q*right.get(i, 0) for i in left.keys() | right.keys()}
        value = sum(c*xs[i] for i, c in raw.items())
        require(sum(raw.values()) == 0 and value == Fraction(u*z*(a-b), d) and value != 0,
                f'{name}: actual signed unit difference realizes the nonzero gap')
        require(circuits.norm(value) < 1, f'{name}: gap first test certifies')
        output[name] = float(gap)
    for q, c, states in ((3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
                         (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])):
        word = [((q*x+c) & -(q*x+c)).bit_length()-1 for x in states]
        xs, us, ts = circuits.cycle(word, q, c)
        require(xs == states, f'{q}x{c:+}: literal integer gap control through {states[0]}')
        norms = {circuits.norm(a-b) for a, b in combinations(xs, 2) if a != b}
        for ids in combinations(range(len(word)), 3):
            order, cs = circuits.coefficients(ids, us, ts)
            value = sum(v*us[i] for i, v in zip(order, cs))
            if value:
                norms.add(circuits.norm(value))
        ordered = sorted(norms)
        require(all(b-a >= 2 for a, b in zip(ordered, ordered[1:])),
                f'{q}x{c:+}: every distinct control norm gap is at least two')
        if (q, c, states[0]) == (3, -1, 17):
            require(min(b-a for a, b in zip(ordered, ordered[1:])) == 2,
                    '3x-1 through 17 attains the gap-two boundary')
    return output


def main():
    """Replay both refuting words with all checks active under optimization."""
    args = evidence_parser(__doc__).parse_args()
    words = json.loads((HERE/'assets/refuting_words.json').read_text())
    held = json.loads((ROOT/'wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/'
                       'refuting_words.json').read_text())
    results = {'W3': check_refuting('W3', expand(words['W3']), [
        ('pair', (4, 5), (1, -1)), ('triangle', (2, 6, 10), (3, -7, 4)),
        ('triangle', (12, 7, 1), (-8, 9, -1)), ('triangle', (7, 1, 5), (4, 3, -7))], 1226)}
    results['W3']['conserved_pairs'] = check_conservation('W3', expand(words['W3']))
    results['W3']['bounded_repair'] = check_bounded_repair(
        'W3', expand(words['W3']), (0, 2), (2, 3, 5), (3, -1),
        {0: 3, 2: -4, 3: 2, 5: -1}, Fraction(49, 50))
    if not args.quick:
        results['W4'] = check_refuting('W4', expand(words['W4']), [
            ('pair', (3, 4), (1, -1)), ('triangle', (13, 8, 5), (-4, 5, -1)),
            ('triangle', (305, 304, 2), (1, -2, 1)), ('triangle', (303, 6, 2), (-24, 31, -7)),
            ('triangle', (9, 20, 19), (-1, -14, 15)), ('triangle', (11, 6, 0), (-8, 9, -1)),
            ('triangle', (9, 23, 5), (-73, 64, 9)), ('triangle', (9, 6, 2), (-4, 5, -1))])
        results['W4']['bounded_repair'] = check_bounded_repair(
            'W4', expand(words['W4']), (1, 2), (9, 4, 1), (3, -2),
            {1: 17, 2: -3, 4: -30, 9: 16}, Fraction(3, 40))
        _, _, d, low, _ = members('W1', expand(held['W1']))
        keys = sorted(low)
        require(keys[0]+keys[1] < 6*d, 'W1: the two smallest distinct norms sum to less than six')
        results['W1'] = {'nu1': float(Fraction(keys[0], d)), 'nu2': float(Fraction(keys[1], d))}
        results['gap_first_tests'] = check_gap_first_tests()
    for name, r in results.items():
        print(name, ', '.join(f'{k}={v:.9g}' for k, v in r.items()))
    print('L2300: the stated refutation obligations passed.')
    return CHECKER.finish() + circuits.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
