"""Complete finite-strip membership search on one output orbit including its infinite 1,2 tail."""

from bisect import bisect_left
from fractions import Fraction as F
from .arithmetic import require
from .local_tests import finite_orbit, v2

def order(n):
    d = v2(n + 1)
    return (n + 1 >> d, d)

def slopes(base, I):
    return sorted((a for i in range(-I, I + 1) for j in range(-I, I + 1) if F(1, 16) <= (a := (base * F(2) ** i * F(3) ** j)) <= 16))

def test(n, m, base, t0, s0, beta0, I, initial_a=None):
    xs, ys = (finite_orbit(n), finite_orbit(m))
    stop = next((t for t in range(max(1, t0), len(xs)) if order(xs[t]) < order(n)))
    require(all((order(z) >= order(n) for z in xs[:stop])), 'all((order(z) >= order(n) for z in xs[:stop]))')
    pal = slopes(base, I)
    pos = {}
    for s, y in enumerate(ys):
        pos.setdefault(y, []).append(s)
    end = len(ys) - 1

    def future(y, smin):
        if y in (1, 2):
            first = end + (y == 2)
            return first if first >= smin else first + 2 * ((smin - first + 1) // 2)
        slots = pos.get(y, [])
        i = bisect_left(slots, smin)
        return slots[i] if i < len(slots) else None
    s, a, beta = (s0, base if initial_a is None else initial_a, beta0)
    require(a in pal, 'a in pal')
    require(ys[s] + 1 == a * (xs[t0] + 1) + beta, 'ys[s] + 1 == a * (xs[t0] + 1) + beta')
    fail = None
    defects = []
    visited = {(a, beta)}
    max_advance = 0
    for t in range(t0 + 1, stop):
        X = xs[t] + 1
        hit = None
        for ap in pal:
            f = ap.numerator * X // ap.denominator
            for Y in (f, f - 1, f - 2):
                if Y <= 1:
                    continue
                beta_p = F(Y) - ap * X
                if not -2 <= beta_p <= 0:
                    continue
                sp = future(Y - 1, s)
                if sp is not None and (hit is None or (sp, ap, beta_p) < hit):
                    hit = (sp, ap, beta_p)
        if hit is None:
            fail = t
            break
        sp, ap, bp = hit
        k = sp - s
        q = sum((z % 2 for z in ys[s:min(sp, end)])) if s < end else 0
        if sp > end:
            left = max(s, end) - end
            right = sp - end
            q += (right + 1) // 2 - (left + 1) // 2
        R = F(3 ** q, 2 ** k) * a / (ap * F(3 if xs[t - 1] % 2 else 1, 2))
        if R != 1:
            defects.append(dict(t=t - 1, k=k))
        max_advance = max(max_advance, k)
        s, a, beta = (sp, ap, bp)
        visited.add((a, beta))
    return dict(I=I, slopes=len(pal), failure_input_cut=fail, first_smaller_input=stop, source_bit_boundary=n.bit_length(), final_output_time=s, largest_output_advance=max_advance, maps_used=len(visited), bad_edges=defects[:12], bad_edge_count=len(defects))
