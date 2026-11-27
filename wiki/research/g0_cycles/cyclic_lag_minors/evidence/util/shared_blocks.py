"""Selected triangles with two equal blocks; multiple switches are retained."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from arithmetic import cycle, core6, N, v
from triangle_identities import block, CE, det3
from minor_windows import L2171
from directional_series import shared_past
import json


def minimum_anchor(w, offset=1, mult=3):
    _, _, x = cycle(w, mult, offset)
    K = len(w)
    j = x.index(min(x))
    x = x[j:] + x[:j]
    w = w[j:] + w[:j]
    m = x[0]
    if mult != 3 or offset != 1 or m < 5:
        return None
    if not w[0] == 1:
        raise RuntimeError("exact evidence obligation failed")
    r = next((i for i, a in enumerate(w) if a != 1))
    if r == 1:
        if not w[1:3] == [2, 1]:
            raise RuntimeError("exact evidence obligation failed")
        rows = (0, 1, 2)
        predicted = (x[2] - x[0]) * x[2]
    else:
        rows = (r - 2, r - 1, r)
        predicted = F(2 - 2 ** w[r], 2) * (x[r - 1] - x[r - 2]) * x[r + 1]
    theta = det3([(1, x[i], x[(i + 1) % K]) for i in rows])
    if not (theta == predicted and theta != 0):
        raise RuntimeError("exact evidence obligation failed")
    return dict(
        minimum=float(m),
        initial_ones=r,
        rows=rows,
        exponent_at_cut=w[r],
        norm=float(N(theta)),
    )


def run(w, name, lags, mult=3, offset=1):
    D, _, x = cycle(w, mult, offset)
    q = x[0].denominator
    n = [int(q * t) for t in x]
    K = len(w)
    for lam in lags:
        groups = defaultdict(list)
        for i in range(K):
            groups[block(w, i, lam)].append(i)
        groups = {b: rr for b, rr in groups.items() if len(rr) > 1}
        best = None
        successful = 0
        rsmall = 0
        groups_checked = 0
        for beta, rr in groups.items():
            gaps = [
                (core6(n[s] - n[r]), r, s)
                for r, s in combinations(rr, 2)
                if n[s] != n[r]
            ]
            if not gaps:
                continue
            groups_checked += 1
            gc, r, s = min(gaps)
            C, E = CE(beta, mult, offset)
            for t in range(K):
                if t in rr:
                    continue
                res = (1 << E) * n[(t + lam) % K] - mult**lam * n[t] - C * q
                if not res:
                    continue
                rc = core6(res)
                rsmall += rc < q
                norm = F(gc * rc, q * q)
                successful += norm < 1
                if best is None or norm < best[0]:
                    actual = det3([(1, x[i], x[(i + lam) % K]) for i in (r, s, t)])
                    if not N(actual) == norm:
                        raise RuntimeError("exact evidence obligation failed")
                    other = block(w, t, lam)
                    mismatch = [i for i in range(lam) if beta[i] != other[i]]
                    best = (
                        norm,
                        (r, s, t),
                        beta,
                        other,
                        len(mismatch),
                        F(gc, q),
                        F(rc, q),
                    )
        print(
            json.dumps(
                dict(
                    name=name,
                    lag=lam,
                    groups=groups_checked,
                    small_residuals=rsmall,
                    certificates=successful,
                    best=best,
                ),
                default=str,
            ),
            flush=True,
        )


def signature_counterexample():
    w = L2171
    _, _, x = cycle(w)
    q = x[0].denominator
    n = [int(t * q) for t in x]
    lam = 5
    wanted = (1, 0, 4)
    groups = [[], [], []]
    for i in range(len(w)):
        b = block(w, i, lam)
        if set(b) <= {1, 2} and b.count(2) == 1 and (b.index(2) in wanted):
            groups[wanted.index(b.index(2))].append(i)
    witnesses = []
    for r in groups[0]:
        for s in groups[1]:
            for t in groups[2]:
                if not r < s < t or shared_past(w, (r, s, t)) != 3:
                    continue
                c = (130, -76, -54)
                z = sum((ci * n[i] for ci, i in zip(c, (r, s, t))))
                if not z:
                    continue
                tropical = max(
                    (
                        min(
                            (
                                v(c[j], 3) + v(n[(r, s, t)[j]] - n[(r, s, t)[k]], 3)
                                for j in range(3)
                                if j != k
                            )
                        )
                        for k in range(3)
                    )
                )
                if tropical == 3 and v(z, 3) == 3:
                    witnesses.append(
                        dict(
                            rows=(r, s, t),
                            v3=3,
                            tropical=3,
                            norm=str(F(core6(z), q)),
                            labels=[str(x[i]) for i in (r, s, t)],
                        )
                    )
                    if len(witnesses) == 1:
                        print(
                            "SAME_SIGNATURE_COUNTEREXAMPLE",
                            json.dumps(witnesses[-1]),
                            flush=True,
                        )
                        return
    print("NO_SAME_SIGNATURE_COUNTEREXAMPLE", flush=True)


if __name__ == "__main__":
    print("MINIMUM_ANCHOR", json.dumps(minimum_anchor(L2171)), flush=True)
    signature_counterexample()
    run(L2171, "L2171", range(1, 33))
    for name, w, m, c in [
        ("19/5", [1, 1, 3], 3, 1),
        ("minus17", [1, 1, 1, 2, 1, 1, 4], 3, -1),
        ("five13", [1, 1, 5], 5, 1),
        ("five17", [1, 3, 3], 5, 1),
        ("negative17", [1, 1, 1, 2, 1, 1, 4], 3, 1),
        ("offset5", [1, 1, 3], 3, 5),
    ]:
        run(w, name, range(1, len(w)), m, c)
