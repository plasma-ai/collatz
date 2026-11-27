"""Exact same-source reset tests; finite data, no asymptotic inference."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent.parent


def need(ok, why):
    if not ok:
        raise ValueError(why)


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def depth(x):
    z = x+1
    return (z & -z).bit_length()-1


def orbit(n, bound=10000):
    rows, seen, p = [], {}, F(1)
    while n not in seen:
        seen[n] = len(rows)
        rows.append((n, p))
        p *= F(3 if n % 2 else 1, 2)
        n = step(n)
        need(len(rows) < bound, 'cycle not reached within finite test cap')
    return rows, seen[n]


def complete_D(n):
    rows, _ = orbit(n)
    return max(3*depth(x)-2*s for s, (x, _) in enumerate(rows))


def future_rows(x, y):
    rows, seen, d = [], {}, 0
    while (x, y, d) not in seen:
        seen[x, y, d] = len(rows)
        p = F(3**d) if d >= 0 else F(1, 3**(-d))
        rows.append((p*(x+1), F(y+1)))
        d += y % 2 - x % 2
        x, y = step(x), step(y)
        need(len(rows) < 10000, 'pair rows did not close')
    return rows, seen[x, y, d], len(rows)-seen[x, y, d]


def ratio_at(rows, a):
    gaps = [q-a*p for p, q in rows]
    nz = [abs(v) for v in gaps if v]
    return (max(nz)/min(nz) if nz else F(1)), gaps


def optimum(rows, initial_upper=F(0), slope_cap=None):
    amin = (rows[0][1]-initial_upper)/rows[0][0]
    if slope_cap is not None and slope_cap < amin:
        return None
    scale = lcm(*(p.denominator for p, _ in rows))
    integers = [(int(p*scale), int(q)) for p, q in rows]
    lower = amin/scale
    candidates = {lower}
    upper = None if slope_cap is None else slope_cap/scale
    if upper is not None:
        candidates.add(upper)
    for p, q in integers:
        candidates.add(F(q, p))
    for i, (p, q) in enumerate(integers):
        for pp, qq in integers[i+1:]:
            candidates.add(F(q+qq, p+pp))
            if p != pp:
                candidates.add(F(q-qq, p-pp))
    if upper is None:
        best = F(max(p for p, _ in integers), min(p for p, _ in integers))
        arg = None
    else:
        arg = slope_cap
        best, _ = ratio_at(rows, arg)
    tested = 0
    # Extremal weights and the two terminal phases give a cheap exact screen.
    selected = {0, len(rows)-1, len(rows)-2,
                max(range(len(rows)), key=lambda i: integers[i][0]),
                min(range(len(rows)), key=lambda i: integers[i][0])}
    order = [integers[i] for i in sorted(selected)]
    order.extend(row for i, row in enumerate(integers) if i not in selected)
    for a in sorted(candidates):
        if a < lower or (upper is not None and a > upper):
            continue
        tested += 1
        lo, hi = None, 0
        for p, q in order:
            v = abs(q*a.denominator-p*a.numerator)
            if v:
                lo = v if lo is None else min(v, lo)
                hi = max(v, hi)
                if hi*best.denominator > lo*best.numerator:
                    break
        else:
            value = F(hi, lo) if lo is not None else F(1)
            if value < best or (value == best and arg is None):
                best, arg = value, a*scale
    infimum_only = arg is None
    infimum = best
    if infimum_only:
        # A certified finite two-approximation to the infinite-slope limit.
        # Every gap is negative and has magnitude between a*p/2 and a*p.
        arg = 2*max(q/p for p, q in rows)
        best, _ = ratio_at(rows, arg)
        need(best <= 2*infimum, 'finite approximation failed')
    check, gaps = ratio_at(rows, arg)
    need(check == best and gaps[0] <= initial_upper, 'optimum replay failed')
    nz = [abs(v) for v in gaps if v]
    return arg, min(nz), max(nz), best, tested, gaps, infimum, infimum_only


def constants(ratio):
    h = r = k = 1
    while F(5, 4)**h <= ratio:
        h += 1
    while F(3, 2)**r <= ratio:
        r += 1
    while 3**k <= 6*ratio:
        k += 1
    return h+k+(k+1)*r+r+2


def horizon(y):
    a, b, h = (y+1)**3, 1, 0
    while a > b:
        a *= 27
        b *= 32
        h += 1
    return h


def main(config, output):
    n, m = config["sources"]
    need(F(435*n-77, 544) == m and 0 < m < n, 'source payment failed')
    xx, cx = orbit(n)
    yy, cy = orbit(m)
    cuts = config["cuts"]
    result = []
    for t, r in cuts:
        x, px = xx[t]
        y, py = yy[r]
        V = depth(x)
        need(t < cx and r < cy and complete_D(x) == 3*V,
             'input is not a complete preperiod pd cut')
        rows, start, period = future_rows(x, y)
        a, e, M, ratio, tested, gaps, infimum, infinity = optimum(rows)
        C = a*px/py
        B, H = constants(ratio), horizon(y)
        N = H+V+2*(H+B)//3+2*B+1
        need(period == 2 and N >= len(rows), 'full future strip was not paid')
        entry = dict(t=t, r=r, x=x, y=y, V=V, full_D_y=complete_D(y),
                     slope=str(a), normalized_C=str(C), ratio=str(ratio),
                     epsilon=str(e), M=str(M), initial_gap=str(gaps[0]),
                     zeros=[i for i, gap in enumerate(gaps) if gap == 0],
                     candidate_count=tested, ratio_infimum=str(infimum),
                     infimum_attained=not infinity,
                     rows=len(rows), period_start=start,
                     period=period, H=H, B=B, sufficient_N=N)
        result.append(entry)
        print(json.dumps(entry), flush=True)
        capped = optimum(rows, slope_cap=F(9, 10)*py/px)
        if capped is None:
            entry['source_cap_9_10'] = None
        else:
            BB = constants(capped[3])
            NN = H+V+2*(H+BB)//3+2*BB+1
            need(capped[0]*px/py <= F(9, 10), 'source cap was exceeded')
            need((y+1)/py <= F(9, 10)*(x+1)/px,
                 'capped reset did not imply its original completion budget')
            need(m+1 <= (y+1)/py and NN >= len(rows),
                 'finite source bound or complete future payment failed')
            entry['source_cap_9_10'] = dict(
                slope=str(capped[0]), normalized_C=str(capped[0]*px/py),
                ratio=str(capped[3]), epsilon=str(capped[1]), M=str(capped[2]),
                B=BB, sufficient_N=NN)
        entry['least_initial_normalized_C'] = str((y+1)*px/((x+1)*py))
    # Same-cycle exact control: every future gap is -2 or -3, but normalized
    # source cost grows exponentially when one source is reset at a fixed
    # input cut and the output clock runs around its cycle.
    control=[]
    for j in (0, 1, 10, 100):
        t, r = cx+1, cy+1+2*j  # both states equal one
        px = xx[cx+1][1]
        py = yy[cy+1][1]*F(3, 4)**j
        a=F(2)
        C=a*px/py
        control.append(dict(cycles=j, t=t, r=r, slope='2',
                            ratio='3/2', C=str(C)))
    self_rows, _, _ = future_rows(xx[27][0], xx[27][0])
    need(ratio_at(self_rows, F(1))[0] == 1,
         'theta=1 self-output control did not have zero gaps')
    need(optimum(self_rows, slope_cap=F(9, 10)) is None,
         'strict source cap accepted the same-clock self-output')
    cousin=[]
    for multiplier, offset in ((3, 1), (3, -1), (5, 1)):
        xx1=F(multiplier*3+offset, 2)
        yy1=F(multiplier+offset, 2)
        delta=yy1+1-F(1, 2)*(xx1+1)
        need(delta == (0 if (multiplier, offset)==(3,1) else -F(1,2)),
             'cousin pole-gap control changed')
        cousin.append(dict(multiplier=multiplier, offset=offset, gap=str(delta)))
    payload=dict(sources=[n, m], cycle_entries=[cx, cy], windows=result,
                 self_output_theta_one='zero gaps; theta=9/10 infeasible',
                 cousin_gap_controls=cousin,
                 bounded_output_cost_control=control,
                 scope='Eight exact preperiod windows of one convergent paid pair; no divergent supplier')
    (output/'projective_windows.json').write_text(json.dumps(payload, indent=2)+'\n')
