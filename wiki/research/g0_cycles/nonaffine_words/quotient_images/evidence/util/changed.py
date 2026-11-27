"""Exact first tests for count-changing residue and arc-surgery constructions.

All input cycles are computed from literal words. Target-free low-bit search
enumerates target coordinates; the reported defect minimum is a finite search,
not a source-coverage theorem. Run under the node memory wrapper.
"""

import json
from fractions import Fraction as F
from pathlib import Path


def output_path(name):
    root = Path(__file__).resolve().parents[1] / "output"
    root.mkdir(parents=True, exist_ok=True)
    return root / name


def need(test, message):
    if not test:
        raise AssertionError(message)


def carry(w, m=3):
    c, s = 0, 0
    for i, e in enumerate(w):
        c += m ** (len(w) - 1 - i) * 2**s
        s += e
    return c


def cycle(w, m=3, d=1):
    den = 2 ** sum(w) - m ** len(w)
    xs = tuple(F(d * carry(w[i:] + w[:i], m), den) for i in range(len(w)))
    need(
        all(2**e * xs[(i + 1) % len(w)] == m * xs[i] + d for i, e in enumerate(w)),
        "literal cycle",
    )
    return xs


def gauge(w, xs):
    n, a, s = len(w), sum(w), 0
    h = []
    for e in w:
        h.append(n * s - a * len(h))
        s += e
    low = min(h)
    pp = tuple(2 ** ((z - low) // n) for z in h)
    return pp, tuple(p * x for p, x in zip(pp, xs))


def lb(v):
    return v & -v


def target_walks(m, d, clock, bound):
    out = []
    for v0 in range(1, bound + 1):
        vs, v = [], v0
        for c in clock:
            vs.append(v)
            numer = m * v + d * lb(v)
            if numer <= 0 or numer % 2**c:
                break
            v = numer // 2**c
        else:
            pp = tuple(map(lb, vs))
            if v != v0 or min(pp) != 1:
                continue
            ff = tuple(
                c + pp[(j + 1) % len(pp)].bit_length() - pp[j].bit_length()
                for j, c in enumerate(clock)
            )
            if min(ff) < 1:
                continue
            yy = tuple(v // p for v, p in zip(vs, pp))
            need(cycle(ff, m, d) == yy, "low-bit target decode")
            out.append((tuple(vs), pp, ff, yy))
    return out


def first_test():
    # Product of two positive integer 5x+1 rows gives 25<2^A<=36, hence A=5.
    # All target maxima are <=(5+2^(A-1))/(2^A-25)=3. Canonical P'<=2^(A-2)=8.
    walks = [
        (clock, row)
        for clock in ((2, 3), (3, 2))
        for row in target_walks(5, 1, clock, 24)
    ]
    need(len(walks) == 4, "complete two-step clock orbits")
    records = []
    for w in ((1, 1, 5), (1, 3, 3)):
        xs = cycle(w, 5)
        pp, qq = gauge(w, xs)
        for label, source_p, source_q in [("raw", (1,) * 3, xs), ("canonical", pp, qq)]:
            best = None
            for i in range(3):
                for jump in (1, 2):
                    sel = (i, (i + jump) % 3)
                    sq = tuple(source_q[j] for j in sel)
                    for p in range(1, 32, 2):
                        for s in range(1, 9):
                            q = 2**s
                            for clock, (vs, tp, ff, yy) in walks:
                                rr = tuple(p * x - q * v for x, v in zip(sq, vs))
                                need(
                                    all(r.denominator == 1 for r in rr),
                                    "integer defects",
                                )
                                rho = max(abs(r) / (p * x) for r, x in zip(rr, sq))
                                if best is not None and rho >= best[0]:
                                    continue
                                for j in range(2):
                                    nj = (j + 1) % 2
                                    lhs = (
                                        2 ** clock[j] * p * sq[nj]
                                        - 5 * p * sq[j]
                                        + 5 * rr[j]
                                        - 2 ** clock[j] * rr[nj]
                                    )
                                    need(lhs == q * tp[j], "changed-clock forcing row")
                                    need(
                                        (q * tp[j] * yy[j] + rr[j])
                                        / (p * source_p[sel[j]])
                                        == xs[sel[j]],
                                        "sampled inverse",
                                    )
                                best = (
                                    rho,
                                    dict(
                                        source=w,
                                        source_values=xs,
                                        gauge=label,
                                        source_p=source_p,
                                        source_q=source_q,
                                        selection=sel,
                                        p=p,
                                        q=q,
                                        clock=clock,
                                        target=ff,
                                        target_values=yy,
                                        target_p=tp,
                                        defect=rr,
                                        relative_defect=rho,
                                    ),
                                )
            need(best is not None, "control has an admitted changed-count output")
            records.append(best[1])
            print("TWO_PHASE", json.dumps(best[1], default=str), flush=True)
    return records


def telescoping_check():
    # For multiplier m, an ordinary integer source and target imply a map
    # with q=2 and p=1 if all relative-size restrictions are removed.
    # This is a representation fact, not a target constructor.
    w, m, d = (1, 1, 2, 2, 1, 3), 3, 295
    xs = cycle(w, m, d)
    target = (1, 1, 3)
    yy = cycle(target, m, d)
    selected = (0, 1, 5)
    rr = tuple(xs[j] - 2 * y for j, y in zip(selected, yy))
    need(all(r.denominator == 1 for r in rr), "splice integral defects")
    print(
        "SPLICE_CONTROL",
        json.dumps(
            dict(source=w, xs=xs, target=target, yy=yy, selected=selected, defect=rr),
            default=str,
        ),
        flush=True,
    )
