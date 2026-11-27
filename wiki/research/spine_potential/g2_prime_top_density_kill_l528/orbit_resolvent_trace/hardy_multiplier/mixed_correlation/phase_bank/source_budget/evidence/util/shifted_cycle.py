"""Exact first tests of shifted-cycle supply and common-suffix repair.

All decisions use integers or rational numbers.  Finite controls are labelled
as such.  The census is over positive integers, not one original orbit.
"""

from budget_paths import require
from collections import Counter, defaultdict
from fractions import Fraction
from phase_orbits import complete, orbit, full_pd


def wd(xs, t, h, a=3, c=1):
    o, b, word = (0, 0, [])
    for j in range(h):
        e = xs[t + j] & 1
        word.append(e)
        if e:
            o += 1
            b = a * b + c * (1 << j)
    return (tuple(word), o, b)


def collisions(n, length, cap, a=3, c=1, completed=True):
    xs = orbit(n, length + cap + 1, a, c)
    starts = set()
    K = p = None
    if completed:
        basin, K, p = complete(n, a, c)
        starts = set(
            full_pd(orbit(n, max(len(basin), len(xs)), a, c), K, p, 3 if c == -1 else 2)
        )
    rows = []
    same_suffix = []
    for h in range(1, cap + 1):
        buckets = defaultdict(list)
        for t in range(length - h):
            buckets[xs[t + h] - xs[t]].append(t)
        m = max(map(len, buckets.values()), default=0)
        selected_energy = 0
        selected_groups = 0
        for delta, ts in buckets.items():
            shallow = [t for t in ts if t in starts]
            if len(shallow) >= 2:
                selected_energy += len(ts) ** 2
                selected_groups += 1
            words = []
            for t in ts:
                w, o, b = wd(xs, t, h, a, c)
                require(
                    b - (1 << h) * delta == ((1 << h) - a**o) * xs[t],
                    "shifted_cycle: b - (1 << h) * delta == ((1 << h) - a ** o) * xs[t]",
                )
                words.append(w)
            if len(set((xs[t] for t in ts))) == len(ts):
                require(
                    len(set(words)) == len(words),
                    "shifted_cycle: len(set(words)) == len(words)",
                )
            if len(ts) >= 2 and len(same_suffix) < 12:
                for i, t in enumerate(ts):
                    for u in ts[i + 1 :]:
                        if xs[t] == xs[u]:
                            continue
                        wt, _, _ = wd(xs, t, h, a, c)
                        wu, _, _ = wd(xs, u, h, a, c)
                        ell = 0
                        while ell < h and wt[h - ell - 1] == wu[h - ell - 1]:
                            ell += 1
                        if not ell or ell == h:
                            continue
                        k = h - ell
                        ov = sum(wt[k:])
                        eta = xs[u] - xs[t]
                        mid = xs[u + k] - xs[t + k]
                        require(
                            a**ov * mid == (1 << ell) * eta,
                            "shifted_cycle: a ** ov * mid == (1 << ell) * eta",
                        )
                        require(eta % a**ov == 0, "shifted_cycle: eta % a ** ov == 0")
                        require(mid != eta, "shifted_cycle: mid != eta")
                        same_suffix.append(
                            dict(
                                h=h,
                                delta=delta,
                                t=t,
                                u=u,
                                y=xs[t],
                                z=xs[u],
                                words=[list(wt), list(wu)],
                                suffix_length=ell,
                                suffix_odds=ov,
                                eta=eta,
                                mid=mid,
                                prefix_differences=[
                                    xs[t + k] - xs[t],
                                    xs[u + k] - xs[u],
                                ],
                                full_pd=[t in starts, u in starts],
                            )
                        )
                        if len(same_suffix) >= 12:
                            break
                    if len(same_suffix) >= 12:
                        break
        rows.append(dict(h=h, m=m, groups=selected_groups, energy=selected_energy))
    return dict(
        n=n,
        a=a,
        c=c,
        N=length,
        H=cap,
        K=K,
        p=p,
        distinct=len(set(xs[:length])) == length,
        full_pd_count=sum((t < length for t in starts)) if completed else None,
        R=sum((v["energy"] for v in rows)),
        sum_m=sum((v["m"] for v in rows)),
        rows=rows,
        common_suffix_witnesses=same_suffix,
    )


def census(maxh=18):
    words = [(0, 0, 0)]
    rows = []
    for h in range(1, maxh + 1):
        words = [(o, b, w) for o, b, w in words] + [
            (o + 1, 3 * b + (1 << h - 1), w | 1 << h - 1) for o, b, w in words
        ]
        hist = defaultdict(Counter)
        for o, b, w in words:
            den = (1 << h) - 3**o
            mod = abs(den)
            residue = b * pow(1 << h, -1, mod) % mod if mod > 1 else 0
            hist[o][residue] += 1
        counts = [
            dict(
                o=o,
                den=(1 << h) - 3**o,
                classes=len(hist[o]),
                max_class=max(hist[o].values()),
            )
            for o in range(h + 1)
        ]
        row = dict(
            h=h,
            count=1 << h,
            by_odds=counts,
            negative_upper=sum((v["max_class"] for v in counts if v["den"] > 0)),
            large_positive_upper=sum((v["max_class"] for v in counts if v["den"] < 0)),
        )
        if h <= 9:
            bound = 1 << 2 * h
            cnt = [0] * (2 * bound + 1)
            for o, b, w in words:
                den = (1 << h) - 3**o
                mod = abs(den)
                residue = b * pow(1 << h, -1, mod) % mod if mod > 1 else 0
                low, high = (-bound, bound)
                if den > 0:
                    high = min(high, (b - 1) // (1 << h))
                else:
                    low = max(low, b // (1 << h) + 1)
                first = low + (residue - low) % mod
                for delta in range(first, high + 1, mod):
                    cnt[delta + bound] += 1
            best = max(cnt)
            delta = cnt.index(best) - bound
            roots = []
            for o, b, w in words:
                den = (1 << h) - 3**o
                num = b - (1 << h) * delta
                if num % den == 0 and num // den > 0:
                    y = num // den
                    xs = orbit(y, h + 1)
                    require(xs[-1] - y == delta, "shifted_cycle: xs[-1] - y == delta")
                    require(
                        sum(((xs[j] & 1) << j for j in range(h))) == w,
                        "shifted_cycle: sum(((xs[j] & 1) << j for j in range(h))) == w",
                    )
                    roots.append(y)
            require(
                len(roots) == best == len(set(roots)),
                "shifted_cycle: len(roots) == best == len(set(roots))",
            )
            shallow_roots = []
            maximum_chain = []
            maximum_shallow_chain = []
            for y in roots:
                basin, K, p = complete(y)
                anchors = set(full_pd(basin, K, p, 2))
                if 0 in anchors:
                    shallow_roots.append(y)
                chain = [x for x in basin if x in roots]
                shallow_chain = [
                    x for t, x in enumerate(basin) if x in roots and t in anchors
                ]
                if len(chain) > len(maximum_chain):
                    maximum_chain = chain
                if len(shallow_chain) > len(maximum_shallow_chain):
                    maximum_shallow_chain = shallow_chain
            row.update(
                interval=bound,
                maximum=best,
                delta=delta,
                roots=sorted(roots),
                shallow_roots=shallow_roots,
                maximum_chain=maximum_chain,
                maximum_shallow_chain=maximum_shallow_chain,
            )
        rows.append(row)
    return rows


def run():
    sources = [
        (1, 256, 16, 3, 1, True),
        (16, 256, 16, 3, 1, True),
        (27, 64, 8, 3, 1, True),
        (27, 128, 16, 3, 1, True),
        (2081751768559, 512, 32, 3, 1, True),
        (2**64, 64, 8, 3, 1, True),
        ((4**32 - 1) // 3, 64, 8, 3, 1, True),
        (5, 256, 16, 3, -1, True),
        (13, 256, 16, 5, 1, True),
        (7, 256, 16, 5, 1, False),
    ]
    out = {"sources": [collisions(*source) for source in sources]}
    require(
        Fraction(-4 * -15, 3) == 20 and Fraction(4 * -15 - 5, 5) == -13,
        "shifted_cycle: Fraction(-4 * -15, 3) == 20 and Fraction(4 * -15 - 5, 5) == -13",
    )
    for delta in range(-100, 101):
        require(
            not (Fraction(-4 * delta, 3) > 0 and Fraction(4 * delta - 5, 5) > 0),
            "shifted_cycle: not (Fraction(-4 * delta, 3) > 0 and Fraction(4 * delta - 5, 5) > 0)",
        )
    out["crt_sign_counterexample"] = dict(
        h=2,
        words=["00", "11"],
        denominators=[3, -5],
        numerators=[0, 5],
        delta=-15,
        roots=[20, -13],
        positivity_conditions=["delta < 0", "delta > 5/4"],
    )
    out["census"] = census()
    return out
