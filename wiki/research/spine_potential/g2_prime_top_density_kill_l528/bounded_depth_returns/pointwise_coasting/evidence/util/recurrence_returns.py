"""Variable-word return first test, with a fixed palette and literal sources.

No infinite orbit is inferred. All sampled input/output futures must repeat.
The envelope is the complete finite-cutoff certificate, not a sample bound.
"""

import bisect
from collections import defaultdict
from fractions import Fraction
from .recurrence_scope import order, require
from .recurrence_helpers import tracks, envelope


def run():
    slopes = sorted(
        {
            Fraction(2) ** i * Fraction(3) ** k
            for i in range(-24, 25)
            for k in range(-12, 13)
        }
    )
    sources = (
        703,
        270271,
        794559,
        8088063,
        63728127,
        217740015,
        1827397567,
        8**11 - 5,
        8**21 - 5,
        24243964936191,
    )
    depth = {}
    reports = []
    for n in sources:
        xs, ox = tracks(n)
        bitlen = n.bit_length()
        loss = next((t for t, x in enumerate(xs) if order(x) < order(n)))
        lookup = defaultdict(list)
        for j in range(1, bitlen):
            m = n >> j
            ys, oy = tracks(m)
            index_y = {y: s for s, y in enumerate(ys)}
            merger_t = next((t for t, x in enumerate(xs) if x in index_y))
            merger_s = index_y[xs[merger_t]]
            for s, y in enumerate(ys):
                if s > m.bit_length():
                    lookup[y].append((j, m, s, oy[s], merger_t, merger_s))
        values = sorted(lookup)
        events = []
        for t in range(bitlen + 1, loss):
            x = xs[t]
            for a in slopes:
                p, q = (a.numerator, a.denominator)
                v = p * x
                if v < 2**16 * q or v > (values[-1] + 64) * q:
                    continue
                lo, hi = ((v - 64 * q + q - 1) // q, (v + 64 * q) // q)
                left, right = (
                    bisect.bisect_left(values, lo),
                    bisect.bisect_right(values, hi),
                )
                for y in values[left:right]:
                    if y not in depth:
                        depth[y] = envelope(y)
                    if depth[y] > 7:
                        continue
                    for j, m, s, odd_y, mt, ms in lookup[y]:
                        canonical = Fraction(2) ** (t - s - j) * Fraction(3) ** (
                            odd_y - ox[t]
                        )
                        if a == canonical:
                            continue
                        alpha = (
                            a * Fraction(3) ** (ox[t] - odd_y) * Fraction(2) ** (s - t)
                        )
                        events.append(
                            dict(
                                j=j,
                                m=m,
                                t=t,
                                s=s,
                                x=x,
                                y=y,
                                a=str(a),
                                b=str(Fraction(y) - a * x),
                                D_y=depth[y],
                                initial_label=str(alpha),
                                pretrunk=t < mt or s < ms,
                                merger_t=mt,
                                merger_s=ms,
                            )
                        )
        chains = []
        for m in sorted({e['m'] for e in events}):
            candidates = sorted(
                (e for e in events if e['m'] == m), key=lambda e: (e['t'], e['s'])
            )
            best = []
            for e in candidates:
                if not best or (
                    e['t'] > best[-1]['t']
                    and e['s'] > best[-1]['s']
                    and (e['y'] > best[-1]['y'])
                ):
                    best.append(e)
            if len(best) > 1:
                chains.append(best)
        report = dict(
            n=n,
            B=bitlen,
            stable_loss=loss,
            events=events,
            chains=chains,
            output_values=sorted({e['y'] for e in events}),
            input_times=sorted({e['t'] for e in events}),
        )
        reports.append(report)
    seed = next((r for r in reports if r['n'] == 270271))
    require(
        any(
            (
                e['t'] == 146 and e['s'] == 65 and (e['m'] == 8445)
                for e in seed['events']
            )
        ),
        'known seed lost',
    )
    return dict(
        slope_count=len(slopes),
        slope_exponents=[[-24, 24], [-12, 12]],
        offset_bound=64,
        full_depth_bound=7,
        reports=reports,
    )
