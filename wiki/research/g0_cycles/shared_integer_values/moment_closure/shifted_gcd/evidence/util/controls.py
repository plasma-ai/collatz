"""Exact shifted-gcd identity and controls.

For a primitive positive word w=(e_0..e_{K-1}), D=2^E-3^K>0, the rational
3x+1 cycle x_i=C_i/D.  Claimed identity:
    G/(2q) = (2^H-1)*gcd(D,T_0)/D,   H=gcd(e_i-1),
    T_0 = sum_j 3^(K-1-j) 2^(S_j) (2^(e_j-1)-1)/(2^H-1).
Also checks multiplier/sign controls directly from cycle values.
"""
from .support import require
from math import gcd
from functools import reduce
from fractions import Fraction

def cycle_from_word(w, m=3, c=1):
    """Rational cycle of x -> (m x + c)/2^e with exponent word w."""
    K = len(w)
    E = sum(w)
    D = 2 ** E - m ** K
    S = [0]
    for e in w:
        S.append(S[-1] + e)
    C = sum((m ** (K - 1 - j) * 2 ** S[j] for j in range(K))) * c
    x0 = Fraction(C, D)
    xs = [x0]
    for e in w[:-1]:
        xs.append((m * xs[-1] + c) / 2 ** e)
    require((m * xs[-1] + c) / 2 ** w[-1] == x0, 'controls: (m * xs[-1] + c) / 2 ** w[-1] == x0')
    return (xs, D)

def word_data(w):
    xs, D = cycle_from_word(w)
    q = xs[0].denominator
    require(all((x.denominator == q for x in xs)), 'controls: all((x.denominator == q for x in xs))')
    ns = [x.numerator for x in xs]
    for i, e in enumerate(w):
        num = 3 * ns[i] + q
        v = (num & -num).bit_length() - 1
        require(v == e, 'controls: v == e')
    G = reduce(gcd, [n + q for n in ns])
    H = reduce(gcd, [e - 1 for e in w])
    return (xs, q, ns, G, H, D)

def T0(w, H):
    K = len(w)
    MH = 2 ** H - 1
    S = 0
    T = 0
    for j, e in enumerate(w):
        t = (2 ** (e - 1) - 1) // MH
        T += 3 ** (K - 1 - j) * 2 ** S * t
        S += e
    return T

def rho_formula(w):
    K, E = (len(w), sum(w))
    D = 2 ** E - 3 ** K
    H = reduce(gcd, [e - 1 for e in w])
    MH = 2 ** H - 1
    T = T0(w, H)
    return (Fraction(MH * gcd(D, T), abs(D)), D, H, T)

def check(w, label=''):
    xs, q, ns, G, H, D = word_data(w)
    rf, D2, H2, T = rho_formula(w)
    ratio = Fraction(G, 2 * q)
    ok = ratio == rf
    qhat = abs(D) // gcd(abs(D), T)
    print(f"{label:28s} w={w} K={len(w)} E={sum(w)} D={D} q={q} n={ns} G={G} H={H} G/2q={ratio} formula={rf} qhat={qhat} min>1={min(xs) > 1} identity={('OK' if ok else 'FAIL')}")
    return ok
