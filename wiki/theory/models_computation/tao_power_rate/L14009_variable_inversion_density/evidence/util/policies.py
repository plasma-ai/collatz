"""Check nonnegative mixtures of the binomial profiles using integer arithmetic."""

from functools import cache
from itertools import accumulate
from math import comb
from pathlib import Path

MAX_RADIUS = 14
SCALE = 56


@cache
def radii(header):
    """Use the earliest certified header for every permitted number of high marks."""
    if not 50 <= header <= 132:
        raise ValueError('unsupported header')
    table = Path(__file__).resolve().parents[1] / 'assets' / 'headers.txt'
    result = [0]
    for line in table.read_text().splitlines():
        q, *widths = map(int, line.split())
        if (
            not widths
            or min(widths) < 1
            or max(widths) > 133
            or q != len(result)
            or q != len(widths)
        ):
            raise ValueError('invalid header table')
        result.append(max(r for r in range(q) if max(widths[q - r - 1 :]) <= header))
    if len(result) != 23 or max(result) > MAX_RADIUS:
        raise ValueError('unexpected radii')
    return tuple(result)


@cache
def binomial(m):
    return tuple(accumulate(comb(m, i) for i in range(m + 1))) + (1 << m,) * MAX_RADIUS


def powers(a, t, b, n, c, d):
    """Compare a^t b^n <= c^t d^n, first rounding outwards for speed."""

    def leading(x, up):
        k = max(0, x.bit_length() - 44)
        return (x >> k) + int(up and k > 0), k

    A, i = leading(a, True)
    B, j = leading(b, True)
    C, k = leading(c, False)
    D, l = leading(d, False)
    shift = t * (i - k) + n * (j - l)
    if (A**t * B**n << max(0, shift)) <= (C**t * D**n << max(0, -shift)):
        return True
    return a**t * b**n <= c**t * d**n


def validate(values, *, window=False, gaps=None):
    """Check the policy for p >= 2^-m, returning a failing segment if it fails."""
    duration, header, cap, t, n, scale, *weights = values
    m = duration - header
    if len(weights) != 23:
        raise ValueError('unexpected policy format')
    moves = window_radii(header) if window else radii(header)
    if not (
        MAX_RADIUS < m <= 1024
        and 1 <= cap <= 1000
        and 1 <= t < n <= 512
        and scale == SCALE
        and min(weights) >= 0
        and sum(weights) < 1 << 63
    ):
        raise ValueError('invalid policy fields')
    B = 1 << m
    W = 1 << scale
    P = binomial(m)
    terms = []
    for q, (r, a) in enumerate(zip(moves, weights, strict=True)):
        if not a:
            continue
        if window and q and not r:
            raise ValueError('unavailable window move')
        j = q - r - 1
        missing = gaps.get((q, j, header), 0) if gaps else 0
        if missing:
            if not 1 <= j or not 0 < missing <= 3 ** (r + 2):
                raise ValueError('invalid exception count')
            # Discount only for the profile test. The sweep uses the full weight.
            denom = P[r] * 3 ** (r + 2)
            a = a * denom // (denom + missing * (P[r + 1] - P[r]))
            r += 1
        terms.append((r, a))
    cutoff = 1 << max(0, m - cap)
    s = n - t

    # In unnormalized coordinates X=Bp the target is
    # W X (B/max(X, cutoff))^(t/n).  Each Y is a weighted binomial count.
    def endpoint(X, Y):
        return powers(B, t, X * W, n, max(X, cutoff), Y)

    x = P[0]
    y = sum(a * P[r] for r, a in terms)
    if not endpoint(x, y):
        return 0
    for i in range(m):
        X = P[i + 1]
        Y = sum(a * P[i + 1 + r] for r, a in terms)
        # The tangent at the rightmost endpoint of the full power curve.
        if min(n * y - W * (s * x + t * B), n * Y - W * (s * X + t * B)) >= 0:
            x, y = X, Y
            continue
        if not endpoint(X, Y):
            return i
        a, b = X - x, Y - y
        I = a * y - b * x
        if x < cutoff < X:
            if not powers(B, t, a * W * cutoff, n, cutoff, I + b * cutoff):
                return i
        # In the power region the ratio of target to (I+bX)/a has
        # its only possible strict interior maximum at s I/(t b).
        if b > 0 and max(x, cutoff) * t * b < s * I < X * t * b:
            if not powers(B * t * b, t, W * s * a, n, s * I, b * n):
                return i
        x, y = X, Y
    return None


def read(path, **options):
    for line, raw in enumerate(path.read_text().splitlines(), 1):
        values = tuple(map(int, raw.split()))
        error = validate(values, **options)
        if error is not None:
            raise ValueError(f'policy on line {line} fails on segment {error}')
        yield values


@cache
def window_radii(h):
    # h is the starting time of the window. Its actual smoothing exponent
    # is h-5 because the main path begins with five doublings.
    if h == 31:
        return tuple(2 if q == 5 else 0 for q in range(23))
    if h == 62:
        return tuple(q // 2 if q in (4, 6, 8, 10, 12) else 0 for q in range(23))
    raise ValueError('unknown starting time')
