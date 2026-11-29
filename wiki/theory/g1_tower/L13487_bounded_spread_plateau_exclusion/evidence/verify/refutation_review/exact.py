"""Exact interval arithmetic for the review of L13487.

Every real number used by the review is a rational combination of 1,
log2(3) and log2(m) for integers m. Each logarithm is enclosed in a
rational interval computed here from the series
atanh(t) = t + t^3/3 + t^5/5 + ... with integer truncation and an
explicit error bound; no floating point and no external library is used.
Intervals are pairs (lo, hi) of Fractions, rounded outward to the grid
2^-P. A comparison counts only when the interval decides it; otherwise
the routine raises.
"""

from fractions import Fraction as Fr
from math import floor

P = 320
SCALE = 1 << P


def atanh_scaled(p: int, q: int) -> tuple[int, int]:
    """Return integers lo, hi with lo <= 2^P atanh(p/q) <= hi, for 0 <= p/q <= 1/3.

    With tau_i = 2^P t^(2i+1), the truncated terms satisfy
    tau_i - 9/8 < T_i <= tau_i, since each step loses less than 1 and
    multiplies the earlier loss by t^2 <= 1/9. Each summand
    floor(T_i/(2i+1)) is at most tau_i/(2i+1) and more than
    tau_i/(2i+1) - 17/8. When T_K = 0 the tail is below 2. Hence the
    true value lies in [S, S + 17K/8 + 2] subset [S, S + 3K + 3].
    """
    if not 0 <= 3 * p <= q:
        raise ValueError("atanh argument outside [0, 1/3]")
    t = (p << P) // q
    s = 0
    i = 0
    p2, q2 = p * p, q * q
    while t:
        s += t // (2 * i + 1)
        t = t * p2 // q2
        i += 1
    return s, s + 3 * i + 3


def outward(lo: Fr, hi: Fr) -> tuple[Fr, Fr]:
    """Round an interval outward to multiples of 2^-P."""
    return Fr(floor(lo * SCALE), SCALE), Fr(-floor(-hi * SCALE), SCALE)


_A2 = atanh_scaled(1, 3)  # ln 2 = 2 atanh(1/3)
_A32 = atanh_scaled(1, 5)  # ln(3/2) = 2 atanh(1/5)
LN2 = (2 * _A2[0], 2 * _A2[1])  # 2^P ln 2, enclosed
# log2 3 = 1 + ln(3/2) / ln 2
LOG2_3 = outward(1 + Fr(2 * _A32[0], LN2[1]), 1 + Fr(2 * _A32[1], LN2[0]))
# ln 2 itself, as a rational interval
LN2_INTERVAL = outward(Fr(LN2[0], SCALE), Fr(LN2[1], SCALE))

_LOG_CACHE: dict[int, tuple[Fr, Fr]] = {}


def log2_int(m: int) -> tuple[Fr, Fr]:
    """Return an interval enclosing log2(m) for an integer m >= 1."""
    if m in _LOG_CACHE:
        return _LOG_CACHE[m]
    if m < 1:
        raise ValueError("log2 of a nonpositive integer")
    k = m.bit_length() - 1
    p, q = m - (1 << k), m + (1 << k)  # m / 2^k = (1 + t)/(1 - t), t = p/q < 1/3
    lo, hi = atanh_scaled(p, q)
    out = outward(k + Fr(2 * lo, LN2[1]), k + Fr(2 * hi, LN2[0]))
    _LOG_CACHE[m] = out
    return out


def const(c) -> tuple[Fr, Fr]:
    """Return the degenerate interval [c, c]."""
    return Fr(c), Fr(c)


def add(x, y):
    """Return x + y."""
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    """Return x - y."""
    return x[0] - y[1], x[1] - y[0]


def scale(c, x):
    """Return c x for a rational c."""
    c = Fr(c)
    return (c * x[0], c * x[1]) if c >= 0 else (c * x[1], c * x[0])


def mlogm_half(m: int):
    """Return (m/2) log2 m, with 0 log2 0 = 0."""
    if m <= 1:
        return const(0)
    return scale(Fr(m, 2), log2_int(m))


def floor_certified(x) -> int:
    """Return floor(v) for every v in x, requiring v > floor(v) strictly."""
    f = floor(x[0])
    if floor(x[1]) != f or x[0] == f:
        raise ArithmeticError(f"floor not certified: [{float(x[0])}, {float(x[1])}]")
    return f


def sign_certified(x) -> bool:
    """Return True if x >= 0 certainly, False if x < 0 certainly; raise otherwise."""
    if x[0] >= 0:
        return True
    if x[1] < 0:
        return False
    raise ArithmeticError("sign not certified")


def positive_certified(x) -> bool:
    """Return True if x > 0 certainly, False if x <= 0 certainly; raise otherwise."""
    if x[0] > 0:
        return True
    if x[1] <= 0:
        return False
    raise ArithmeticError("positivity not certified")


def self_test() -> None:
    """Hand-checked enclosures: 2^1.5849 < 3 < 2^1.585, and log2 of powers of 2."""
    assert Fr(15849, 10000) < LOG2_3[0] and LOG2_3[1] < Fr(1585, 1000)
    assert 3**10000 > 2**15849 and 3**1000 < 2**1585  # the same bounds, exactly
    for k in (1, 7, 53):
        lo, hi = log2_int(1 << k)
        assert lo <= k <= hi and hi - lo < Fr(1, 1 << 200)
    # log2(3) from log2_int agrees with LOG2_3 to the grid
    lo, hi = log2_int(3)
    assert max(lo, LOG2_3[0]) <= min(hi, LOG2_3[1])
    # 13 log2 3 < 21 (proof, Section 8)
    assert scale(13, LOG2_3)[1] < 21
    # ln 2 in (2/3, 0.6932)
    assert Fr(2, 3) < LN2_INTERVAL[0] and LN2_INTERVAL[1] < Fr(6932, 10000)
    assert LOG2_3[1] - LOG2_3[0] < Fr(1, 1 << 300)
