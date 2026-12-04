"""Complete returned-sum split and correction tests on exact fixtures."""

import json
from fractions import Fraction as F
from itertools import product
from math import prod

from .closed_modes import (
    INPUTS,
    check,
    valuation,
    words,
    check_target,
    primitive,
    check_source_correction,
)


def numerator(ms, e, f=None):
    if f is None:
        f = [1] * len(e)
    n, A = 0, 0
    for i, v in enumerate(e):
        n = ms[i % len(ms)] * n + 2**A * f[i]
        A += v
    return n


def source(e, d=1, ms=None):
    t, a = len(e) // 2, sum(e) // 2
    if ms is None:
        ms = [3] * t
    T, c = 2**a, prod(ms)
    D, M = T - c, T + c
    x = F(d * numerator(ms, e), D * M)
    xs = []
    for i, ei in enumerate(e):
        xs.append(x)
        x = (ms[i % t] * x + d) / 2**ei
    check(x == xs[0], "source exact full closure")
    ee = list(e) * 2
    h = [sum(ee[i : i + t]) - a for i in range(2 * t)]
    ell = [max(-v, 0) for v in h]
    P = [2 ** ell[i] * xs[i] for i in range(2 * t)]
    Q = P[t:] + P[:t]
    S = [p + q for p, q in zip(P, Q)]
    U = [p - q for p, q in zip(P, Q)]
    alpha = [e[i] + ell[i] - ell[i + 1] for i in range(t)]
    check(
        all(S[i + t] == S[i] and U[i + t] == -U[i] for i in range(t)),
        "both exact mode returns",
    )
    check(min(alpha) >= 1 and sum(alpha) == a, "normalized phase word")
    check(primitive(tuple(e)) == 2 * t, "original primitive exponent word")
    check(min(xs) > 0 and all(v != 0 for v in U), "positive source and nonzero gaps")
    if all(z.denominator == 1 for z in xs):
        check(min(xs) > 1, "ordinary source avoids one")
        for i, xi in enumerate(xs):
            check(
                xi.numerator % 2 == 1
                and valuation(ms[i % t] * xi.numerator + d) == e[i],
                "ordinary source with exact valuations",
            )
    Nl = numerator(ms, alpha, [2**j for j in ell[:t]])
    Nr = numerator(ms, alpha, [2 ** max(v, 0) for v in h[:t]])
    check(
        D * S[0] == d * (Nl + Nr) and M * U[0] == d * (Nr - Nl),
        "both complete same-source conductors",
    )
    return dict(
        t=t,
        a=a,
        D=D,
        M=M,
        T=T,
        c=c,
        d=d,
        ms=ms,
        e=e,
        x=xs,
        P=P[:t],
        Q=Q[:t],
        S=S[:t],
        U=U[:t],
        H=[abs(v) for v in h[:t]],
        h=h[:t],
        alpha=alpha,
    )


def forcing_root(s, q, exchanged=False):
    alpha, t, d = s["alpha"], s["t"], s["d"]
    N = numerator(s["ms"], alpha, [2**k for k in q])
    R = (s["T"] * s["S"][0] - d * N) / s["M"] if exchanged else F(d * N, s["D"])
    R0, row, valid = R, [], True
    for i, (b, qi) in enumerate(zip(alpha, q)):
        row.append(R)
        valid &= R > 0 and R.denominator == 1
        if R.denominator == 1 and R > 0:
            valid &= valuation(R.numerator) == qi
        R = (s["ms"][i] * R + d * 2**qi) / 2**b
    check(R == (s["S"][0] - R0 if exchanged else R0), "chosen whole seam")
    return valid, row


def conservative(s):
    t, H, alpha = s["t"], s["H"], s["alpha"]
    accepted, anti = [], []
    legal = [0, 0]
    for q in product(*[(0, v) if v else (0,) for v in H]):
        comp = tuple(v - u for v, u in zip(H, q))
        for exchanged, dest in ((False, accepted), (True, anti)):
            qend = comp[0] if exchanged else q[0]
            cend = q[0] if exchanged else comp[0]
            v = [alpha[i] + (q[i + 1] if i + 1 < t else qend) - q[i] for i in range(t)]
            u = [
                alpha[i] + (comp[i + 1] if i + 1 < t else cend) - comp[i]
                for i in range(t)
            ]
            if min(v + u) < 1:
                continue
            legal[int(exchanged)] += 1
            valid, row = forcing_root(s, q, exchanged)
            C = [z - r for z, r in zip(s["S"], row)]
            valid &= all(z > 0 and z.denominator == 1 for z in C)
            if not valid:
                continue
            check(
                all(valuation(z.numerator) == ci for z, ci in zip(C, comp)),
                "complement exact heights",
            )
            dest.append(
                dict(
                    q=q,
                    v=v,
                    comp_q=comp,
                    R=row,
                    C=C,
                    gap=[r - c for r, c in zip(row, C)],
                )
            )
    return dict(
        d=s["d"],
        ms=s["ms"],
        t=t,
        a=s["a"],
        H=H,
        alpha=alpha,
        S=s["S"],
        U=s["U"],
        legal=legal,
        periodic=accepted,
        exchanged=anti,
    )


def first_tests():
    sources = json.loads(INPUTS.read_text())["sources"]
    result = []
    for item in sources:
        if item["d"] not in (59, 2741, 5063, 2617, 4371895):
            continue
        s = source(item["word"], item["d"])
        result.append(conservative(s))
        if item["d"] in (59, 2741):
            result.append(conservative(source(item["word"])))
    result.append(
        conservative(source([1, 1, 1, 1, 2, 2, 3, 1, 3, 1], ms=[9, 1, 3, 3, 3]))
    )
    return result


def two_powers(n):
    if n <= 1 or n.bit_count() > 2:
        return []
    bits = [k for k in range(n.bit_length()) if (n >> k) & 1]
    if len(bits) == 1:
        return [(bits[0] - 1, bits[0] - 1)]
    p, q = bits
    return [(p, q), (q, p)]


def split_sum(s, newS, forcing):
    choices = [two_powers(n) for n in forcing]
    if any(not c for c in choices):
        return []
    t, alpha = s["t"], s["alpha"]
    accepted = []
    for pairs in product(*choices):
        q, r = tuple(zip(*pairs))
        v = [alpha[i] + q[(i + 1) % t] - q[i] for i in range(t)]
        w = [alpha[i] + r[(i + 1) % t] - r[i] for i in range(t)]
        if min(v + w) < 1:
            continue
        valid, row = forcing_root(s, q)
        C = [z - x for z, x in zip(newS, row)]
        if not valid or any(z <= 0 or z.denominator != 1 for z in C):
            continue
        check(
            all(valuation(z.numerator) == qi for z, qi in zip(C, r)),
            "corrected complement valuations",
        )
        x = [z / 2**qi for z, qi in zip(row, q)]
        y = [z / 2**qi for z, qi in zip(C, r)]
        check(
            all(z.denominator == 1 and z > 0 and z.numerator % 2 for z in x + y),
            "both ordinary positive corrected branches",
        )
        for i in range(t):
            check(
                2 ** v[i] * x[(i + 1) % t] == s["ms"][i] * x[i] + s["d"],
                "corrected first literal edge",
            )
            check(
                2 ** w[i] * y[(i + 1) % t] == s["ms"][i] * y[i] + s["d"],
                "corrected second literal edge",
            )
        item = dict(q=q, r=r, v=v, w=w, R=row, C=C, x=x, y=y)
        if s["ms"] == [3] * t:
            item["checked_target"] = check_target(v, s["d"], alpha)
            check(
                item["checked_target"]["primitive_odd"] < 2 * t
                and item["checked_target"]["primitive_shortcut"] < 2 * s["a"],
                "strict original ranks for first branch",
            )
        accepted.append(item)
    return accepted


def affine_sum(s, b=1):
    # S' = b*S+d*k, with b fixed. Positivity of the forcing gives
    # complete finite k bounds whenever coefficient signs are both present.
    co = [2**a - m for a, m in zip(s["alpha"], s["ms"])]
    W = [b * (1 + 2**H) for H in s["H"]]
    lower = max((-w) // c + 1 for w, c in zip(W, co) if c > 0)
    upper = min((w - 1) // (-c) for w, c in zip(W, co) if c < 0)
    candidates, accepted = [], []
    for k in range(lower, upper + 1):
        force = [w + c * k for w, c in zip(W, co)]
        check(min(force) > 0, "positive corrected forcing")
        if not all(two_powers(n) for n in force):
            continue
        candidates.append(dict(k=k, forcing=force))
        newS = [b * z + s["d"] * k for z in s["S"]]
        for item in split_sum(s, newS, force):
            accepted.append(dict(k=k, forcing=force, **item))
    return dict(
        d=s["d"],
        ms=s["ms"],
        t=s["t"],
        a=s["a"],
        b=b,
        k_range=[lower, upper],
        candidates=candidates,
        accepted=accepted,
    )


def affine_tests():
    result = []
    for item in json.loads(INPUTS.read_text())["sources"]:
        if item["d"] not in (59, 2741, 5063, 2617, 4371895):
            continue
        s = source(item["word"], item["d"])
        result.append(affine_sum(s))
        if item["d"] in (59, 2741):
            result.append(affine_sum(source(item["word"])))
    result.append(
        affine_sum(source([1, 1, 1, 1, 2, 2, 3, 1, 3, 1], ms=[9, 1, 3, 3, 3]))
    )
    return result


def all_targets(s):
    result = []
    t, a = s["t"], s["a"]
    for v in words(t, a):
        n = numerator(s["ms"], v)
        if s["d"] * n % s["D"]:
            continue
        q = [0]
        for vi, ai in zip(v, s["alpha"]):
            q.append(q[-1] + vi - ai)
        check(q[-1] == 0, "target canonical seam")
        lo = min(q)
        q = [n - lo for n in q[:-1]]
        ok, R = forcing_root(s, q)
        check(ok, "enumerated target ordinary")
        result.append(dict(v=list(v), q=q, R=[int(r) for r in R]))
    return result


def minimum_sum_correction(s):
    # Find the exact minimum over ALL pairs of positive ordinary half rows,
    # including every common dyadic scaling of their canonical forms.
    base = all_targets(s)
    if not base:
        return dict(
            d=s["d"], ms=s["ms"], t=s["t"], a=s["a"], base_targets=0, minimum=None
        )
    check(all(z.denominator == 1 for z in s["S"]), "integral native sum")
    S = [int(z) for z in s["S"]]
    first = min(base, key=lambda x: max(abs(2 * r - z) for r, z in zip(x["R"], S)))
    B = max(abs(2 * r - z) for r, z in zip(first["R"], S))
    original_bound = B
    rows = []
    for item in base:
        k = 0
        while all((r << k) <= z + original_bound - 1 for r, z in zip(item["R"], S)):
            rows.append(
                dict(
                    v=item["v"],
                    q=[q + k for q in item["q"]],
                    R=[r << k for r in item["R"]],
                    scale=k,
                )
            )
            k += 1
    best = None
    count = 0
    for i, R in enumerate(rows):
        for C in rows[i:]:
            b = [r + c - z for r, c, z in zip(R["R"], C["R"], S)]
            norm = max(map(abs, b))
            if norm > B:
                continue
            if norm < B:
                B = norm
                count = 0
            count += 1
            best = dict(first=R, second=C, offset=b)
    check(best is not None, "explicit upper bound attained")
    R, C = best["first"], best["second"]
    f = [1 + 2**H for H in s["H"]]
    b = best["offset"]
    for i in range(s["t"]):
        lhs = (
            s["d"] * f[i] + 2 ** s["alpha"][i] * b[(i + 1) % s["t"]] - s["ms"][i] * b[i]
        )
        rhs = s["d"] * (2 ** R["q"][i] + 2 ** C["q"][i])
        check(lhs == rhs, "whole integer correction changes forcing exactly")
    if s["ms"] == [3] * s["t"]:
        checked = []
        for target in (R, C):
            record = check_target(target["v"], s["d"], s["alpha"])
            record["source_correction"] = check_source_correction(
                record, s["e"], s["d"]
            )
            check(
                record["primitive_odd"] < 2 * s["t"]
                and record["primitive_shortcut"] < 2 * s["a"],
                "corrected ranks",
            )
            check(
                record["R"] == [F(r, 2 ** target["scale"]) for r in target["R"]],
                "canonical check and dyadic scale match",
            )
            checked.append(
                dict(
                    unit_denominator=record["unit_denominator"],
                    unit_residue=record["unit_residue"],
                    primitive_odd=record["primitive_odd"],
                    primitive_shortcut=record["primitive_shortcut"],
                    source_correction=record["source_correction"],
                )
            )
        best["acceptance"] = checked
    else:
        # This particular scheduled control has five distinct odd cores.
        for target in (R, C):
            x = [r // 2**q for r, q in zip(target["R"], target["q"])]
            check(min(x) > 1 and len(set(x)) == s["t"], "scheduled original odd rank")
            check(
                sum(target["v"]) == s["a"] < 2 * s["a"],
                "scheduled original shortcut rank",
            )
    return dict(
        d=s["d"],
        ms=s["ms"],
        t=s["t"],
        a=s["a"],
        base_targets=len(base),
        first_bound=original_bound,
        rows_within_bound=len(rows),
        minimum=B,
        relative_minimum=F(B, s["d"]),
        number_of_minimizers=count,
        witness=best,
    )


def phase_correction_tests():
    result = []
    for item in json.loads(INPUTS.read_text())["sources"]:
        if item["d"] in (59, 2741, 5063, 2617, 4371895):
            result.append(minimum_sum_correction(source(item["word"], item["d"])))
            if item["d"] in (59, 2741):
                result.append(minimum_sum_correction(source(item["word"])))
    result.append(
        minimum_sum_correction(
            source([1, 1, 1, 1, 2, 2, 3, 1, 3, 1], ms=[9, 1, 3, 3, 3])
        )
    )
    return result


def scalar_checks():
    # Exact witnesses for every exception or branch used by the scalar lemma.
    check(two_powers(3 * (1 + 2**0)) == [(1, 2), (2, 1)], "exception at height zero")
    check(two_powers(3 * (1 + 2**1)) == [(0, 3), (3, 0)], "exception at height one")
    check(not two_powers(3 * (1 + 2**2)), "a second positive height breaks scaling")
    check(
        two_powers(9 * (1 + 2**0)) and not two_powers(9 * (1 + 2**3)),
        "height zero plus height three is not another exception",
    )
    for H in (0, 1, 2, 3, 17):
        check(two_powers(2**5 * (1 + 2**H)), "dyadic rescaling always admitted")
    return "PASS: scalar exception and dyadic branch"


def midpoint_obstruction():
    examples = []
    for H, k in ((4, 0), (5, 1), (17, 100), (100, 10**6)):
        n, y = 6 * k + 3, 12 * k + 11
        P, Q = 8 * n + 1, 2**H * y
        P1, Q1 = (3 * P + 1) // 4, (3 * Q + 2**H) // 4
        check(
            valuation(3 * P + 1) == 2 and valuation(3 * y + 1) == 1,
            "source exact odd exponents two and one",
        )
        check(valuation(Q1) == H - 1 and P1 % 2 == 1, "normalized next heights")
        cores = [P, y, P1, Q1 // 2 ** (H - 1)]
        check(min(cores) > 1 and all(c % 3 for c in cores), "all source cores proper")
        S, S1 = P + Q, P1 + Q1
        lo, hi = S // 2, (S + 1) // 2
        z = 3 * n + 3 * 2 ** (H - 3) * y + 1
        for R in (lo, hi):
            low = R & -R
            check(3 * R + low == 4 * z, "literal midpoint image with full forcing")
        gap = S1 // 2 - z
        check(gap == 2 ** (H - 3) - 1 and gap > 0, "exact growing midpoint miss")
        next_offset = 2 * z - S1
        check(next_offset == 1 - 2 ** (H - 2), "forced correction of the sum")
        for b0 in (-1, 0, 1):
            pair = [lo, lo] if b0 == -1 else [lo, hi] if b0 == 0 else [hi, hi]
            check(sum(pair) == S + b0, "each closest sum choice")
            force = 1 + 2**H + 4 * next_offset - 3 * b0
            check(force == sum(R & -R for R in pair), "local large-offset repair")
        examples.append(
            dict(
                H=H,
                k=k,
                P=P,
                Q=Q,
                P1=P1,
                Q1=Q1,
                midpoint=[lo, hi],
                image=z,
                next_midpoint=[S1 // 2, (S1 + 1) // 2],
                miss=gap,
                next_offset=next_offset,
            )
        )
    return examples


def check_report(results):
    expected_anti = [2, 0, 2, 2, 0, 2, 8, 2]
    check(len(results["conservative"]) == len(expected_anti), "all seam fixtures")
    for row, n in zip(results["conservative"], expected_anti):
        check(
            not row["periodic"] and len(row["exchanged"]) == n,
            "complete conservative and exchanged counts",
        )
    expected_shifts = [
        ([-2, 2], [-1, 0, 1]),
        ([-2, 2], [-1, 0, 1]),
        ([0, 1], [0]),
        ([0, 1], [0]),
        ([0, 1], [0]),
        ([0, 2], [0, 1]),
        ([0, 1], [0]),
        ([0, 0], [0]),
    ]
    for row, (bounds, ks) in zip(results["affine"], expected_shifts):
        check(
            row["k_range"] == bounds
            and [r["k"] for r in row["candidates"]] == ks
            and not row["accepted"],
            "complete constant-shift report",
        )
    expected_minima = [None, None, 787, None, None, 8357, 41457625, 13]
    check(
        [r["minimum"] for r in results["phase_correction"]] == expected_minima,
        "all exact reported minima including empty cells",
    )
    check(
        all(r.get("number_of_minimizers", 1) == 1 for r in results["phase_correction"]),
        "unique unordered minimizers",
    )
    nonempty = [r for r in results["phase_correction"] if r["minimum"] is not None]
    check(
        [
            (r["base_targets"], r["first_bound"], r["rows_within_bound"])
            for r in nonempty
        ]
        == [(504, 2579, 415), (14, 8357, 8), (9, 41457625, 5), (3, 43, 5)],
        "all global minimum certificate counts",
    )
