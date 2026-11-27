"""Word-based endpoint sections and all proper-arc minimum bounds."""

from fractions import Fraction as F
from .core import compose, need


def ceil(x):
    return -(-x.numerator // x.denominator)


def section(w, i, d, endpoints=True):
    """Actual preceding/following words, optionally with ordinary boundaries."""
    n = len(w)
    kf, ef, cf = compose([w[(i + j) % n] for j in range(d)])
    kb, eb, cb = compose([w[(i - d + j) % n] for j in range(d)])
    m2 = 2 ** (ef + int(endpoints))
    m3 = 3 ** (kb + 4 * int(endpoints))
    r2 = ((2**ef if endpoints else 0) - cf) * pow(3**kf, -1, m2) % m2
    r3 = (cb + (50 * 3**kb if endpoints else 0)) * pow(2**eb, -1, m3) % m3
    r = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3)
    return (r, m2 * m3)


def minimum_window(w, i):
    """All proper prefix minimum inequalities; no full fixed-point bound."""
    n = len(w)
    k, e, c = compose(w)
    determinant = 2**e - 3**k
    need(determinant > 0, 'exact obligation: determinant > 0')
    lower = F(131)
    upper = F(129 * n * 2**e, 128 * determinant) - 1
    for j in range(1, n):
        kb, eb, cb = compose([w[(i - j + t) % n] for t in range(j)])
        db = 2**eb - 3**kb
        if db <= 0:
            return (None, ('noncontracting_past', j))
        lower = max(lower, F(cb, db))
        kf, ef, cf = compose([w[(i + t) % n] for t in range(j)])
        df = 2**ef - 3**kf
        if df > 0:
            upper = min(upper, F(cf, df))
    if lower > upper:
        return (None, ('empty_real_window',))
    return ((lower, upper), None)


def first_lattice_point(r, modulus, lower):
    return r + modulus * ceil((lower - r) / modulus)
