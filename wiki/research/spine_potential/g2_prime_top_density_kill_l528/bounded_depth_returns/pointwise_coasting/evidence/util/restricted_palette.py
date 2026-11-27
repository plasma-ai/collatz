"""Finite ordinary tests of the six restricted B phase maps."""

from fractions import Fraction as F
from .arithmetic import require
from .local_tests import finite_orbit, v2

def step_coeff(a, b, e):
    return (3 * a / 2, (3 * b + 1) / 2) if e else (a / 2, b / 2)

def phase_palette():
    pal = set()
    words = {(2, 2): [1, 1, 0], (2, 3): [0, 1, 1], (3, 2): [1, 1, 1, 0], (3, 3): [1, 0, 1, 1]}
    for (d, dn), output in words.items():
        ax, bx = (F(1), F(0))
        ay, by = (F(17, 32), F(-75 if d == 2 else -55, 32))
        for e, delta in zip([1] * d + [0], output):
            a = ay / ax
            pal.add((a, by - a * bx))
            ax, bx = step_coeff(ax, bx, e)
            ay, by = step_coeff(ay, by, delta)
        a = ay / ax
        pal.add((a, by - a * bx))
    return sorted(pal)

def order(n):
    d = v2(n + 1)
    return (n + 1 >> d, d)

def run():
    pal = phase_palette()
    rows = []
    for lift in (0, 1, 2, 5, 11, 37):
        n = 17948509257119 + (1 << 45) * lift
        m0 = F(17 * 3 ** 19 * (27 * n + 59), 2 ** 38) - 2
        require(m0.denominator == 1, 'm0.denominator == 1')
        m = int(m0)
        require(order(m) < order(n), 'order(m) < order(n)')
        xs, ys = (finite_orbit(n), finite_orbit(m))
        end = len(ys) - 1
        positions = {}
        for s, y in enumerate(ys):
            positions.setdefault(y, []).append(s)

        def matches(x, smin):
            out = []
            for a, b in pal:
                y = a * x + b
                if y in (1, 2):
                    first = end + (y == 2)
                    sp = first if first >= smin else first + 2 * ((smin - first + 1) // 2)
                    out.append((sp, a, b))
                elif y.denominator == 1:
                    out += [(s, a, b) for s in positions.get(int(y), []) if s >= smin]
            return sorted(out)
        s, a, b = (3, F(17, 32), F(-55, 32))
        require(ys[s] == a * xs[36] + b, 'ys[s] == a * xs[36] + b')
        good, bad = (0, [])
        failed = None
        for t in range(36, len(xs) - 1):
            if order(xs[t]) < order(n):
                break
            hits = matches(xs[t + 1], s)
            if not hits:
                failed = t
                break
            sp, ap, bp = hits[0]
            q = sum(y % 2 for y in ys[s:min(sp, end)]) if s < end else 0
            if sp > end:
                left, right = max(s, end) - end, sp - end
                q += (right + 1) // 2 - (left + 1) // 2
            if F(3 ** q, 2 ** (sp - s)) * a != ap * F(3 if xs[t] % 2 else 1, 2):
                bad.append(dict(t=t, k=sp - s, x=xs[t]))
            else:
                good += 1
            s, a, b = (sp, ap, bp)
        stop = next((t for t in range(36, len(xs)) if order(xs[t]) < order(n)), len(xs) - 1)
        returns = []
        if failed is not None:
            for t in range(failed + 1, stop):
                hits = matches(xs[t], s)
                if hits:
                    returns.append(dict(t=t, s=hits[0][0]))
        require(all(order(z) >= order(n) for z in xs[:stop]), 'all prefix states retain original order')
        rows.append(dict(lift=lift, good=good, bad=bad, failure_at=failed, input_first_smaller_order=stop, return_hits_before_smaller=returns[:12], total_return_hits=len(returns), output_reaches_one=end))
    result = dict(palette=[(str(a), str(b)) for a, b in pal], rows=rows)
    return result
