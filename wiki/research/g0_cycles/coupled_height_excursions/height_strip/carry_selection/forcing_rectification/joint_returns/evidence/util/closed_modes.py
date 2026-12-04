"""Exact cyclic roots, quotient repairs and finite ordinary lifts."""

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

INPUTS = (
    Path(__file__).resolve().parents[3] / "affine_prefix/evidence/assets/sources.json"
)


def check(ok, message):
    if not ok:
        raise ValueError(message)


def rho(w, m=3):
    prefix = 0
    value = 0
    for i, e in enumerate(w):
        value += m ** (len(w) - 1 - i) * 2**prefix
        prefix += e
    return value


def words(t, a):
    for cuts in combinations(range(1, a), t - 1):
        yield tuple(y - x for x, y in zip((0,) + cuts, cuts + (a,)))


def rotate(w, i):
    return w[i:] + w[:i]


def valuation(n):
    check(n != 0, "nonzero valuation input")
    n = abs(n)
    return (n & -n).bit_length() - 1


def primitive(w):
    return next(
        p
        for p in range(1, len(w) + 1)
        if len(w) % p == 0 and w == w[:p] * (len(w) // p)
    )


def cycle(w, d=1, m=3):
    denominator = 2 ** sum(w) - m ** len(w)
    xs = [F(d * rho(rotate(w, i), m), denominator) for i in range(len(w))]
    for i, e in enumerate(w):
        check(2**e * xs[(i + 1) % len(w)] == m * xs[i] + d, "every cyclic equation")
        if xs[i].denominator == 1:
            check(xs[i].numerator % 2 == 1, "ordinary odd core")
            check(valuation(m * xs[i].numerator + d) == e, "exact valuation")
    return xs


def modes(w, d=1):
    t, a = len(w) // 2, sum(w) // 2
    xs = cycle(w, d)
    h = [sum(rotate(w, i)[:t]) - a for i in range(2 * t)]
    ell = [max(-hi, 0) for hi in h]
    P = [2 ** ell[i] * xs[i] for i in range(2 * t)]
    Q = P[t:] + P[:t]
    S = [p + q for p, q in zip(P, Q)]
    U = [p - q for p, q in zip(P, Q)]
    alpha = [w[i] + ell[i] - ell[(i + 1) % (2 * t)] for i in range(t)]
    check(min(alpha) >= 1 and sum(alpha) == a, "positive alpha and total")
    for i in range(2 * t):
        j = (i + 1) % (2 * t)
        check(
            2 ** alpha[i % t] * S[j] == 3 * S[i] + d * (1 + 2 ** abs(h[i])),
            "sum recurrence",
        )
        check(
            2 ** alpha[i % t] * U[j]
            == 3 * U[i] + d * (2 ** ell[i] - 2 ** max(h[i], 0)),
            "difference recurrence",
        )
    V = [(-1) ** i * U[i] for i in range(t)]
    forcing = []
    for i in range(t):
        f = (-1) ** (i + 1) * d * (2 ** ell[i] - 2 ** max(h[i], 0))
        check(
            2 ** alpha[i] * V[(i + 1) % t] == -3 * V[i] + f,
            "periodic signed -3 equation, including seam",
        )
        forcing.append(f)
    return dict(
        t=t,
        a=a,
        x=xs,
        h=h,
        ell=ell,
        P=P,
        Q=Q,
        S=S,
        U=U,
        V=V,
        signed_forcing=forcing,
        alpha=alpha,
    )


def check_target(w, d, alpha):
    t, a = len(w), sum(w)
    D = 2**a - 3**t
    xs = cycle(w, d)
    check(all(x > 0 and x.denominator == 1 for x in xs), "positive ordinary target")
    q = [0]
    for v, b in zip(w, alpha):
        q.append(q[-1] + v - b)
    check(q[-1] == 0, "canonical target seam")
    minimum = min(q)
    q = [n - minimum for n in q[:-1]]
    check(min(q) == 0 and max(q) <= a - t, "complete canonical height range")
    R = [int(x) * 2**qi for x, qi in zip(xs, q)]
    C = []
    for phase in range(t):
        extremes = []
        for zero in range(t):
            qmax = []
            for i in range(t):
                at, height = i, 0
                while at != zero:
                    height += alpha[at] - 1
                    at = (at + 1) % t
                qmax.append(height)
            prefix = 0
            numerator = 0
            for j in range(t):
                i = (phase + j) % t
                numerator += 3 ** (t - 1 - j) * 2 ** (prefix + qmax[i])
                prefix += alpha[i]
            extremes.append(F(d * numerator, D))
        C.append(max(extremes).__floor__())
    check(all(1 <= n <= bound for n, bound in zip(R, C)), "inclusive complete envelope")
    for i, exponent in enumerate(alpha):
        parts = [R[i], 2 * R[i], d * 2 ** q[i]]
        rhs = 2**exponent * R[(i + 1) % t]
        check(sum(parts) == rhs, "normalized literal equation")
        carry = 0
        width = max(rhs.bit_length(), *(n.bit_length() for n in parts)) + 2
        for bit in range(width + 1):
            column = carry + sum((n >> bit) & 1 for n in parts)
            check(column % 2 == (rhs >> bit) & 1, "binary column")
            carry = column // 2
        check(carry == 0 and rhs >> width == 0, "upper zero boundary")
    p = primitive(w)
    return dict(
        word=w,
        x=xs,
        q=q,
        R=R,
        envelope=C,
        rho=rho(w),
        unit_residue=rho(w) % D,
        unit_denominator=F(rho(w), D).denominator,
        primitive_odd=p,
        primitive_shortcut=sum(w[:p]),
    )


def check_source_correction(target, source_word, d):
    """Check both source-relative errors, including their exact endpoint terms."""
    s = modes(source_word, d)
    t, a = s["t"], s["a"]
    D, T = 2**a - 3**t, 2**a
    check(primitive(tuple(source_word)) == 2 * t, "original source primitive rank")
    R, q = target["R"], target["q"]
    error_p = [R[i % t] - s["P"][i % (2 * t)] for i in range(2 * t + 1)]
    error_q = [R[i % t] - s["Q"][i % (2 * t)] for i in range(2 * t + 1)]
    check(error_p[t] - error_p[0] == s["U"][0], "first actual endpoint difference")
    check(error_q[t] - error_q[0] == -s["U"][0], "second actual endpoint difference")
    check(
        error_p[-1] == error_p[0] and error_q[-1] == error_q[0],
        "both complete source-relative error returns",
    )
    weights, prefix = [], 0
    for i, exponent in enumerate(s["alpha"]):
        weights.append(3 ** (t - 1 - i) * 2**prefix)
        prefix += exponent
    for donor, error, sign in (
        (s["ell"][:t], error_p, -1),
        ([max(h, 0) for h in s["h"][:t]], error_q, 1),
    ):
        forcing = [d * (2**qi - 2**hi) for qi, hi in zip(q, donor)]
        check(
            D * error[0]
            == sum(c * f for c, f in zip(weights, forcing)) + sign * T * s["U"][0],
            "full correction conductor and endpoint",
        )
        for i in range(t):
            check(
                2 ** s["alpha"][i] * error[i + 1] == 3 * error[i] + forcing[i],
                "every source-relative correction edge",
            )
    N = sum(c * 2**qi for c, qi in zip(weights, q))
    endpoint_numerator = D * s["Q"][0] - d * N
    check(
        endpoint_numerator != 0 and endpoint_numerator % D == 0,
        "nonzero source endpoint numerator divisible by full D",
    )
    return dict(
        error_p_0=error_p[0],
        error_p_t=error_p[t],
        error_q_0=error_q[0],
        error_q_t=error_q[t],
        endpoint_numerator=endpoint_numerator,
    )


def minimum_cutoff(d, t, a):
    # Every cycle minimum m is strictly less than the first integer B
    # with (3B+d)^t < 2^a B^t. No floating logarithms are used.
    high = 1
    while (3 * high + d) ** t >= 2**a * high**t:
        high *= 2
    low = 0
    while high - low > 1:
        mid = (high + low) // 2
        if (3 * mid + d) ** t < 2**a * mid**t:
            high = mid
        else:
            low = mid
    accepted = []
    for start in range(1, high, 2):
        x, E = start, 0
        for _ in range(t):
            z = 3 * x + d
            e = valuation(z)
            E += e
            x = z // 2**e
        if x == start and E == a:
            accepted.append(start)
    return dict(cutoff=high, tested_odd_starts=high // 2, accepted=accepted)


def quotient_tests():
    # The second source has an inhabited same-forcing half cell.
    examples = [
        (7, 12, (1, 1, 1, 1, 2, 1, 4, 3, 1, 1, 3, 1, 2, 2)),
        (9, 15, (1, 1, 1, 2, 1, 1, 2, 1, 1, 4, 1, 2, 4, 2, 1, 2, 1, 2)),
    ]
    result = []
    for t, a, w in examples:
        D, M = 2**a - 3**t, 2**a + 3**t
        check(primitive(w) == 2 * t, "primitive full-M witness")
        Q = [rho(rotate(w, i)) // M for i in range(2 * t)]
        check(
            all(rho(rotate(w, i)) % M == 0 for i in range(2 * t)),
            "full M at every phase",
        )
        representatives = {}
        target_words = list(words(t, a))
        for v in target_words:
            representatives.setdefault(rho(v) % D, v)
        check(
            not any(s * q % D in representatives for s in (-1, 1) for q in Q),
            "all phases and both signs fail quotient transfer",
        )
        d = D // gcd(D, Q[0])
        source = modes(w, d)
        check(all(x.denominator == 1 for x in source["x"]), "native source ordinary")
        check(all(u.denominator == 1 for u in modes(w)["U"]), "unit-scale U ordinary")
        native = [v for v in target_words if d * rho(v) % D == 0]
        repairs = []
        for k in range(1, a - t + 1):
            for i, q in enumerate(Q):
                for sign in (1, -1):
                    v = representatives.get(sign * 2**k * q % D)
                    if v is None or d * rho(v) % D:
                        continue
                    target = check_target(v, d, source["alpha"])
                    target["source_correction"] = check_source_correction(target, w, d)
                    shift = (rho(v) - sign * 2**k * q) // D
                    check(
                        F(rho(v), D) == sign * 2**k * F(q, D) + shift,
                        "exact detached affine correction",
                    )
                    check(
                        target["primitive_odd"] < 2 * t
                        and target["primitive_shortcut"] < 2 * a,
                        "both original ranks decrease",
                    )
                    repairs.append(
                        dict(
                            k=k,
                            phase=i,
                            sign=sign,
                            integer_shift=shift,
                            native_shift=d * shift,
                            target=target,
                        )
                    )
            if repairs:
                break
        result.append(
            dict(
                t=t,
                a=a,
                D=D,
                M=M,
                d=d,
                word=w,
                rho=rho(w),
                Q=Q,
                minimum_unit=min(source["x"]) / d,
                distinct_half_residues=len(representatives),
                native_half_words=len(native),
                first_repair=repairs[0] if repairs else None,
            )
        )
    check(
        result[1]["native_half_words"] > 0 and result[1]["first_repair"] is not None,
        "inhabited failure and tested dyadic repair",
    )
    return result


def paired_lifts():
    # A zero-height rotation of the retained ordinary-U forcing-2617 source.
    d = 2617
    w = (2, 3, 1, 3, 1, 1, 1, 1, 2, 1, 3, 1, 1, 2, 1, 2, 1, 3)
    data = modes(w)
    native = cycle(w, d)
    check(
        all(x.denominator == 1 and x > 0 for x in native),
        "ordinary native base at every phase",
    )
    t, a = data["t"], data["a"]
    D, M = 2**a - 3**t, 2**a + 3**t
    X, Y = int(d * data["x"][0]), int(d * data["x"][t])
    check((X, Y, D, M) == (19337, 24571, 13085, 52451), "base witness")
    check(gcd(X, d) == 1 and Y - X == 2 * d, "all-horizon residue premises")
    check(data["h"][0] == 0 and data["U"][0] == -2, "zero-height seam")
    check(all(u.denominator == 1 for u in data["U"]), "closed integer U")
    tests = []
    for K in (1, 2, 3, 8):
        B = 2 ** (2 * K * a + 1)
        z = -X * pow(B, -1, d) % d
        check(0 < z < d, "nonzero least residue")
        delta = F(B * z, d)
        x, y = (X + B * z) // d, (Y + B * z) // d
        starts = (x, y)
        P, Q = [], []
        prefix_alpha = 0
        for j in range(2 * K * t + 1):
            phase = j % (2 * t)
            ell, r = max(-data["h"][phase], 0), max(data["h"][phase], 0)
            p, q = 2**ell * x, 2**r * y
            shift = F(3**j, 2**prefix_alpha) * delta
            check(
                p == data["P"][phase] + shift and q == data["Q"][phase] + shift,
                "same exact common shift at every phase",
            )
            check(
                p - q == data["U"][phase], "unchanged closed U through entire horizon"
            )
            check(
                x > 1 and y > 1 and x % 2 == y % 2 == 1, "positive ordinary unit paths"
            )
            P.append(p)
            Q.append(q)
            if j == 2 * K * t:
                break
            ex, ey = w[phase], w[(phase + t) % (2 * t)]
            check(
                valuation(3 * x + 1) == ex and valuation(3 * y + 1) == ey,
                "both exact prescribed valuations",
            )
            x = (3 * x + 1) // 2**ex
            y = (3 * y + 1) // 2**ey
            prefix_alpha += data["alpha"][j % t]
        S_defect = P[t] + Q[t] - P[0] - Q[0]
        expected = -2 * delta * D / 2**a
        check(S_defect == expected and S_defect != 0, "explicit missing S-return")
        check(
            P[t] - Q[0] == Q[t] - P[0] == -delta * D / 2**a,
            "two actual endpoint alignment defects",
        )
        tests.append(
            dict(
                K=K,
                z=z,
                starts=starts,
                horizon=2 * K * t,
                S_defect=S_defect,
                alignment_defect=P[t] - Q[0],
                U_0=P[0] - Q[0],
                U_t=P[t] - Q[t],
            )
        )
    empty = minimum_cutoff(1, t, a)
    check(empty["accepted"] == [], "entire unit half cell empty")
    return dict(
        word=w,
        d=d,
        X=X,
        Y=Y,
        t=t,
        a=a,
        alpha=data["alpha"],
        h=data["h"],
        U=data["U"],
        S=data["S"],
        tests=tests,
        complete_unit_cell=empty,
    )


def fixture_tests():
    sources = {
        int(row["d"]): tuple(row["word"])
        for row in json.loads(INPUTS.read_text())["sources"]
    }
    result = []
    for d in (59, 2741):
        w = sources[d]
        source = modes(w, d)
        unit = modes(w)
        t, a = unit["t"], unit["a"]
        D, M = 2**a - 3**t, 2**a + 3**t
        target_words = list(words(t, a))
        denominator_counts = {}
        for v in target_words:
            xs = cycle(v)
            check(all(x > 0 for x in xs), "every rational target positive")
            den = xs[0].denominator
            check(
                all(x.denominator == den for x in xs), "all cyclic denominators agree"
            )
            denominator_counts[den] = denominator_counts.get(den, 0) + 1
            check(den > 1, "no ordinary unit target in complete cell")
            check(d * rho(v) % D != 0, "no same-forcing native target")
        result.append(
            dict(
                d=d,
                word=w,
                values=source["x"],
                t=t,
                a=a,
                D=D,
                M=M,
                alpha=unit["alpha"],
                h=unit["h"],
                S=unit["S"][:t],
                U=unit["U"][:t],
                V=unit["V"],
                signed_forcing=unit["signed_forcing"],
                target_count=len(target_words),
                denominator_counts=denominator_counts,
            )
        )
    mirrors = []
    for d in (125, 251):
        unit = modes(sources[d])
        check(all(u.denominator == 1 for u in unit["U"]), "ordinary-U mirror")
        check(all(s.denominator == d for s in unit["S"]), "missing ordinary S")
        bound = minimum_cutoff(d, unit["t"], unit["a"])
        check(not bound["accepted"], "complete native half-cell exclusion")
        mirrors.append(dict(d=d, t=unit["t"], a=unit["a"], bound=bound))
    return dict(required=result, mirrors=mirrors)


def signed_controls():
    result = []
    for m, d, start in [
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
    ]:
        x, xs, w = start, [], []
        while x not in xs:
            check(len(xs) < 100, "control closes")
            xs.append(x)
            z = m * x + d
            e = valuation(z)
            check(e >= 1, "control exact positive exponent")
            w.append(e)
            x = z // 2**e
        check(
            x == start and primitive(tuple(w)) == len(w), "original primitive control"
        )
        check(cycle(tuple(w), d, m) == xs, "control cyclic reconstruction")
        eligible_counts = len(w) % 2 == sum(w) % 2 == 0 and (len(w) // 2) % 2 == 1
        check(
            not eligible_counts,
            "specified controls fail primitive even-even antecedent",
        )
        result.append(
            dict(
                m=m,
                d=d,
                values=xs,
                word=w,
                odd_period=len(w),
                shortcut_period=sum(w),
                count_antecedent=eligible_counts,
            )
        )
    return result


def serialize(value):
    if isinstance(value, F):
        return str(value)
    raise TypeError(type(value).__name__)
