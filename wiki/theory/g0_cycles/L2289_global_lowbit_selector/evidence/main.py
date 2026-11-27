"""Exact refutation evidence for L2289.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/main.py
Two primitive positive rational 3x+1 odd cycles, K=306 and exponent total
485, have minimum above one; every odd-state pair difference and every
canonical lowbit triangle has nonzero two-prime norm at least one. On the
second word every primitive zero-sum three-term combination with
coefficients in [-3,3] is also nonzero with norm at least one.
Explicit four-point kernel certificates and a height-five certificate
check the scope of this refutation; a local zero checks nonvanishing.
Standard library and tools.Checker; exact integers and Fractions; allow
about a minute and 512 MiB (`--quick` checks the first word's
statement only). Reads assets/refuting_words.json and the shared research
helper util/circuits.py, resolving paths from this file; writes no files.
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


def require(condition, message):
    """Record an obligation and stop if it fails."""
    CHECKER.check(message, condition)
    if not condition:
        raise RuntimeError(message)


def expand(runs):
    """Expand [exponent, repeat] runs into an exponent word."""
    return [a for a, r in runs for _ in range(r)]


def check_scope(name, w, ns, d, un, D, ts):
    """The refuting words do not defeat larger support or coefficient height."""
    if name == 'W1':
        ids, cs, bs = (0, 1, 2, 5), (3, -7, -2, 6), (6, -7, -2, 3)
        heights, bound = [127, 126, 126, 125], Fraction(3, 5)
        pair_ids, pair_bound = (17, 22, 8, 16), Fraction(3, 4)
    else:
        ids, cs, bs = (0, 4, 1, 10), (-14, 31, -1, -16), (-28, 31, -2, -1)
        heights, bound = [125, 124, 125, 120], Fraction(1)
        pair_ids, pair_bound = (0, 305, 4, 5), Fraction(1, 3)
    ls = [1 << ts[i] for i in ids]
    require([ts[i] for i in ids] == heights, f'{name}: literal four-point heights')
    require(gcd(*cs) == 1 and sum(cs) == 0 and sum(c*l for c, l in zip(cs, ls)) == 0,
            f'{name}: primitive four-point constant-and-lowbit kernel vector')
    B = [c*l for c, l in zip(cs, ls)]
    g = gcd(*B)
    require(g > 0 and g & (g-1) == 0 and [b//g for b in B] == list(bs),
            f'{name}: odd coefficients differ only by a power of two')
    z = sum(c*un[i] for c, i in zip(cs, ids))
    zo = sum(b*ns[i] for b, i in zip(bs, ids))
    z_norm = Fraction(circuits.strip23(z), D)
    require(z != 0 and zo != 0 and z_norm == Fraction(circuits.strip23(zo), d) < bound,
            f'{name}: exact four-point certificate below its strict bound')
    p = sum(b*ns[i] for b, i in zip((1, 1, -1, -1), pair_ids))
    require(p != 0 and Fraction(circuits.strip23(p), d) < pair_bound,
            f'{name}: four unit coefficients give a strict certificate')
    require(w[:2] == [1, 1] and 3*ns[0]-5*ns[1]+2*ns[2] == 0,
            f'{name}: nonzero primitive coefficients can give exact zero')
    if name == 'W2':
        z5 = 2*ns[1]-5*ns[5]+3*ns[305]
        require(z5 == 3*p and z5 != 0 and Fraction(circuits.strip23(z5), d) < Fraction(1, 3),
                'W2: height five escapes the height-three obstruction')
    return float(z_norm)


def check_word(name, w, bounded):
    """Check the literal cycle, every pair and every canonical triangle."""
    K = len(w)
    require(K == 306 and sum(w) == 485, f'{name}: K=306 and exponent total 485')
    require(all(w[r:]+w[:r] != w for r in range(1, K)), f'{name}: primitive word')
    xs, us, ts = circuits.cycle(w)
    require(min(xs) > 1, f'{name}: every odd state exceeds one')
    d = lcm(*(x.denominator for x in xs))
    require(gcd(d, 6) == 1 and d > 1, f'{name}: common denominator prime to six')
    ns = [int(x*d) for x in xs]
    pair = min(circuits.strip23(a-b) for a, b in combinations(ns, 2))
    require(all(a != b for a, b in combinations(ns, 2)) and pair >= d,
            f'{name}: all 46665 pair differences have norm at least one')
    D = lcm(*(u.denominator for u in us))
    un = [int(u*D) for u in us]
    least, count = None, 0
    for ids in combinations(range(K), 3):
        order, cs = circuits.coefficients(ids, us, ts)
        value = sum(c*un[i] for c, i in zip(cs, order))
        if value == 0:
            require(False, f'{name}: canonical triangle {order} is nonzero')
        s = circuits.strip23(value)
        least = s if least is None else min(least, s)
        count += 1
    require(count == 4728720 and least >= D,
            f'{name}: all 4728720 canonical triangles have norm at least one')
    result = {'min': float(min(xs)), 'pair': float(Fraction(pair, d)),
              'triangle': float(Fraction(least, D))}
    result['four_point'] = check_scope(name, w, ns, d, un, D, ts)
    if bounded:
        pats = sorted({p if p[0] > 0 else tuple(-t for t in p)
                       for p in ((b1, b2, -b1-b2) for b1 in range(-3, 4) for b2 in range(-3, 4))
                       if abs(p[2]) <= 3 and 0 not in p and gcd(*p) == 1})
        require(len(pats) == 9, f'{name}: nine primitive coefficient patterns up to sign')
        low = None
        for i, j, k in combinations(range(K), 3):
            for p in pats:
                value = p[0]*ns[i]+p[1]*ns[j]+p[2]*ns[k]
                if value == 0:
                    require(False, f'{name}: bounded combination {(i, j, k)} {p} is nonzero')
                s = circuits.strip23(value)
                low = s if low is None else min(low, s)
        require(low == d, f'{name}: every bounded three-term norm is at least one, with equality')
        require(3*ns[3]-ns[4]-2*ns[5] == -2*d and w[3:5] == [2, 1],
                f'{name}: the equality case is the universal row relation 3x_3-x_4-2x_5=-2')
        result['bounded'] = 1.0
    return result


def main():
    """Replay both refuting words with all checks active under optimization."""
    args = evidence_parser(__doc__).parse_args()
    words = json.loads((HERE/'assets/refuting_words.json').read_text())
    results = {'W1': check_word('W1', expand(words['W1']), False)}
    if not args.quick:
        results['W2'] = check_word('W2', expand(words['W2']), True)
    for name, r in results.items():
        print(name, ', '.join(f'{k}={v:.6g}' for k, v in r.items()))
    print('L2289: the stated refutation obligations passed.')
    return CHECKER.finish() + circuits.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
