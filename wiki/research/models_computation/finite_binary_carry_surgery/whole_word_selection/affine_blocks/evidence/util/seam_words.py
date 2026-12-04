"""Literal gap words and exact ordered insertion arithmetic."""

from fractions import Fraction as Fr

from .checks import require


def word_from_gaps(gaps):
    return "".join(("1" + "0" * (l - 1) for l in gaps))


def rational_cycle(word, m=3, s=1):
    """Rational fixed point of the lap of the shortcut map (m x + s)/2 on 1, x/2 on 0, starting at word[0]."""
    a, b = (Fr(1), Fr(0))
    for ch in word:
        if ch == "1":
            a, b = (a * m / 2, (b * m + s) / 2)
        else:
            a, b = (a / 2, b / 2)
    return b / (1 - a)


def orbit_odd(word, x0, m=3, s=1):
    xs = []
    x = x0
    for ch in word:
        if ch == "1":
            xs.append(x)
            x = (m * x + s) / 2
        else:
            x = x / 2
    require(x == x0, "x == x0")
    return xs


def seam_numerator(gaps, n, b, s=1):
    """T = sum_m s_{b_m}(n_{b_m}-s) 4^(m-1) 3^(r-m), s_j=2^L_j 3^(k-j)."""
    k = len(gaps)
    L = [0]
    for l in gaps:
        L.append(L[-1] + l)
    r = len(b)
    T = 0
    for m, bm in enumerate(b, start=1):
        T += 2 ** L[bm] * 3 ** (k - bm) * (n[bm] - s) * 4 ** (m - 1) * 3 ** (r - m)
    return T


def edited_word(gaps, b):
    w = ""
    cnt = {}
    for x in b:
        cnt[x] = cnt.get(x, 0) + 1
    for j, l in enumerate(gaps):
        w += "10" * cnt.get(j, 0) + "1" + "0" * (l - 1)
    return w
