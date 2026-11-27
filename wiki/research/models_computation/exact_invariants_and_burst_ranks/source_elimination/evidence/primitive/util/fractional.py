"""Exact local implementation; all obligations use the shared checker."""

from fractions import Fraction
from .common import T, rank, val, check, fwd, inv
from .balance import timed

CACHE = {1: (0, 0)}


def tk(x):
    trail = []
    y = x
    while y not in CACHE:
        trail.append(y)
        y = T(y)
        if len(trail) > 100000:
            raise RuntimeError("finite orbit unresolved")
    t, k = CACHE[y]
    for y in reversed(trail):
        t += 1
        k += y % 2
        CACHE[y] = (t, k)
    return CACHE[x]


def height(x):
    t, k = tk(x)
    return t - 2 * k


def witness(n, l, C, X, e):
    B = 3 * l + 1
    tn, kn = tk(n)
    tx, kx = tk(X)
    h = max(tn - B, tx, 1)
    nx, nk = timed(n, B + h)
    xx, xk = timed(X, h)
    check(
        nx[B + h] == xx[h] and nk[B + h] - xk[h] == -e,
        "fractional: nx[B + h] == xx[h] and nk[B + h] - xk[h] == -e",
    )
    first = next(
        (j for j in range(1, h + 1) if nx[B + j] == xx[j] and nk[B + j] - xk[j] == -e)
    )
    iw = "".join(("O" if x % 2 else "E" for x in xx[:first]))[::-1]
    Z = nx[B + first]
    A = nk[B + first]
    gamma = Fraction(Z) - Fraction(3**A * C, 2**first)
    shadow = gamma
    for ch in iw:
        shadow = (2 * shadow - 1) / 3 if ch == "O" else 2 * shadow
    numerator = 3**e * X - C
    check(
        shadow == Fraction(numerator, 3**e),
        "fractional: shadow == Fraction(numerator, 3 ** e)",
    )
    check(
        inv(Z, iw) == X and fwd(X, iw[::-1]) == Z,
        "fractional: inv(Z, iw) == X and fwd(X, iw[::-1]) == Z",
    )
    check(iw.count("O") == A + e, "fractional: iw.count('O') == A + e")
    check(numerator % 3 != 0, "fractional: numerator % 3 != 0")
    return dict(
        X=X,
        e=e,
        rank=rank(X),
        H=height(X),
        numerator=numerator,
        denominator=3**e,
        first_n_clock=B + first,
        first_X_clock=first,
        meeting=Z,
        odd_excess=e,
        inverse_head=iw,
    )


def negative(n):
    l = (val(n + 5, 2) - 1) // 3
    C = (n + 5) // 2 ** (3 * l + 1)
    B = 3 * l + 1
    Hn = height(n)
    upper = (C - 1) // 3
    rows = []
    minH = None
    for X in range(1, upper + 1):
        Hx = height(X)
        minH = Hx if minH is None else min(minH, Hx)
        twice_e = Hn - Hx - B
        if twice_e <= 0 or twice_e % 2:
            continue
        e = twice_e // 2
        if 3**e * X >= C:
            continue
        rows.append(witness(n, l, C, X, e))
    return dict(
        n=n,
        l=l,
        C=C,
        Hn=Hn,
        upper=upper,
        minH=minH,
        largest_required_H=Hn - B - 2,
        all_negative_fractional_cuts=rows,
    )
