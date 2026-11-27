"""Exact finite quantifier, source-carry, and completion-sign controls."""

from fractions import Fraction
from .arithmetic import require


def step(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2


def order(x):
    z = x + 1
    d = (z & -z).bit_length() - 1
    return (z >> d, d)


def orbit(n, q=3, c=1, cap=10000):
    xs = []
    seen = set()
    while n not in seen and len(xs) < cap:
        xs.append(n)
        seen.add(n)
        n = step(n, q, c)
    return (xs, n in seen)


def mersenne():
    out = []
    for b in (2, 3, 4, 7, 16, 31, 64, 127, 256):
        n = 2**b - 1
        x = n
        for t in range(b + 1):
            require(x == 3**t * 2 ** (b - t) - 1, (b, t, x))
            require(order(x) >= order(n), (b, t, order(x), order(n)))
            if t < b:
                x = step(x)
        require(n.bit_length() == b, b)
        out.append(dict(B=b, endpoint=x, post_bit_cuts=0))
    return out


def glide_scope():
    sources = (
        27,
        703,
        10087,
        35655,
        270271,
        362343,
        626331,
        1027431,
        8088063,
        13421671,
        63728127,
        217740015,
        1200991791,
        1827397567,
        2788008987,
        12235060455,
        898696369947,
        2081751768559,
        13179928405231,
    )
    out = []
    for n in sources:
        xs, complete = orbit(n)
        require(complete, ('incomplete input', n))
        loss = next((t for t, x in enumerate(xs) if order(x) < order(n)))
        glide = next((t for t, x in enumerate(xs) if x < n))
        bank = [n >> j for j in range(1, n.bit_length())]
        tails = [orbit(m) for m in bank]
        require(all((done for _, done in tails)), ('incomplete bank', n))
        out.append(
            dict(
                n=n,
                B=n.bit_length(),
                stable_loss=loss,
                glide=glide,
                stable_postbit=max(0, loss - 1 - n.bit_length()),
                bank_all_periodic=True,
            )
        )
    return out


def original_carries(n, m, cap, q=3, c=1):
    x, y = (n, m)
    ax = ay = 1
    cx = cy = 0
    rows = []
    for t in range(cap + 1):
        require(2**t * x == ax * n + cx, ('x carry', n, t))
        require(2**t * y == ay * m + cy, ('y carry', m, t))
        if t:
            h = Fraction(c, q - 2)
            hx = Fraction(2**t) * (x + h) / ax
            hy = Fraction(2**t) * (y + h) / ay
            alpha = Fraction(m + h, n + h)
            rows.append(dict(t=t, x=x, y=y, residual=str(hy - alpha * hx)))
        ex, ey = (x % 2, y % 2)
        cx, cy = (q**ex * cx + c * ex * 2**t, q**ey * cy + c * ey * 2**t)
        ax, ay = (q**ex * ax, q**ey * ay)
        x, y = (step(x, q, c), step(y, q, c))
    return rows


def lagged_residual(n, cap):
    m = (n - 1) // 2
    xs, ys = ([n], [m])
    px, py = ([Fraction(1)], [Fraction(1)])
    for t in range(cap):
        px.append(px[-1] * Fraction(3 if xs[-1] % 2 else 1, 2))
        py.append(py[-1] * Fraction(3 if ys[-1] % 2 else 1, 2))
        xs.append(step(xs[-1]))
        ys.append(step(ys[-1]))
    rows = []
    for t in range(1, cap + 1):
        delta = 2 * Fraction(ys[t - 1] + 1, py[t - 1]) - Fraction(xs[t] + 1, px[t])
        rows.append(dict(t=t, s=t - 1, x=xs[t], y=ys[t - 1], delta=str(delta)))
    return rows


def run():
    results = dict(mersenne=mersenne(), glide_scope=glide_scope())
    results['controls'] = {}
    for q, c in ((3, 1), (3, -1), (5, 1)):
        results['controls'][f'{q},{c}'] = original_carries(27, 13, 100, q, c)
    n = 24243964936191
    lag = lagged_residual(n, 150)
    results['lagged_witness'] = [
        r for r in lag if r['t'] in (45, 49, 50, 51, 60, 100, 150)
    ]
    row49 = lag[48]
    require(row49['x'] == 239406129505223 and row49['y'] == row49['x'] - 1, row49)
    require(Fraction(row49['delta']) < 0, row49)
    return results
