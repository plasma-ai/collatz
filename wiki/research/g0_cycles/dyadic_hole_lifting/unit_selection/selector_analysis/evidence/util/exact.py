"""Literal rational sources and exact coefficient arithmetic for selectors."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json

from tools import Checker

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
CHECKER = Checker(quiet=True)


def need(ok, message):
    CHECKER.check(message, ok)
    if not ok:
        raise ArithmeticError(message)


def strip(n):
    n = abs(n)
    if n:
        n //= n & -n
        while n % 3 == 0:
            n //= 3
    return n


def norm(z):
    z = F(z)
    need(z != 0, 'zero is not a norm certificate')
    return F(strip(z.numerator), strip(z.denominator))


def primitive(w):
    return all(len(w) % r or tuple(w) != tuple(w[:r]) * (len(w)//r)
               for r in range(1, len(w)))


def cycle(w, q=3, epsilon=None):
    need(bool(w) and all(isinstance(a, int) and a > 0 for a in w), 'positive integer exponents')
    S = E = 0
    for a in w:
        S = q*S + (1 << E)
        E += a
    D = (1 << E)-q**len(w)
    need(D != 0, 'nonzero closure determinant')
    if epsilon is None:
        epsilon = 1 if D > 0 else -1
    xs = [F(epsilon*S, D)]
    for a in w:
        x = xs[-1]
        need(x > 0 and x.numerator % 2 and x.denominator % 2, 'positive odd localized state')
        y = q*x+epsilon
        need(y > 0 and (y.numerator & -y.numerator) == 1 << a, 'literal valuation, not a congruence edge')
        xs.append(y/(1 << a))
    need(xs.pop() == xs[0] and len(set(xs)) == len(w), 'primitive literal closure')
    d = lcm(*(x.denominator for x in xs))
    need(all(x.denominator == d for x in xs), 'common reduced denominator')
    ns = [int(x*d) for x in xs]
    return epsilon, D, d, ns, xs


def flog(n, m):
    b = n.bit_length()-m.bit_length()
    if (n < m << b) if b >= 0 else (n << -b < m):
        b -= 1
    return b


def floor_log2(x):
    return flog(x.numerator, x.denominator)


def annular(xs):
    hs = [floor_log2(x) for x in xs]
    H = max(hs)
    ls = [1 << (H-h) for h in hs]
    us = [l*x for l, x in zip(ls, xs)]
    need(all(F(2)**H <= u < F(2)**(H+1) for u in us), 'one literal dyadic annulus')
    need(len(set(us)) == len(xs), 'distinct annular states')
    return ls, us


def coefficients(ids, ls, us):
    ids = tuple(sorted(ids, key=us.__getitem__))
    a, b, c = (ls[i] for i in ids)
    cs = [b-c, c-a, a-b]
    g = gcd(*cs)
    return ids, [v//g for v in cs] if g else [1, -2, 1]


def gamma(w, c):
    D = abs((1 << sum(w))-3**len(w))
    value = s = 0
    for j, a in enumerate(w):
        value = (value+c[j]*pow(3, j, D)*pow(pow(2, s, D), -1, D)) % D
        s += a
    return value


def rule_lambda(w, c):
    p, z = [F(1)], [F(0)]
    for j in range(1, len(w)+1):
        p.append(p[-1]*(1 << w[j-1])/3)
        z.append((z[-1]*(1 << w[j-1])-c[j % len(w)])/3)
    first = z[-1]/(1-p[-1])
    ls = [p[j]*first+z[j] for j in range(len(w))]
    need(all((1 << w[j-1])*ls[j-1]-3*ls[j] == c[j] for j in range(len(w))),
         'literal rule decomposition')
    return ls


def load(name):
    if name in ('C', 'F'):
        p = ROOT/'wiki/theory/g0_cycles/L2305_phase_pencil_supplier/evidence/assets/words.json'
    elif name == 'P':
        p = ROOT/'wiki/theory/g0_cycles/L2301_pair_norm_gap_supplier/evidence/assets/pair_gap_word.json'
    else:
        claim = 'L2289_global_lowbit_selector' if name in ('W1', 'W2') else 'L2300_distinct_small_norm_supplier'
        p = ROOT/f'wiki/theory/g0_cycles/{claim}/evidence/assets/refuting_words.json'
    return [a for a, count in json.loads(p.read_text())[name] for _ in range(count)]


CONTROLS = ((3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
            (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27]))


def control_word(q, epsilon, xs):
    return [((q*x+epsilon) & -(q*x+epsilon)).bit_length()-1 for x in xs]
