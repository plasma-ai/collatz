"""First tests of complete modular blocks and explicit quadratic source forms.

Each form uses the original source, full primitive content, and exact value.
No tested family is asserted to exhaust all coefficient directions.
"""

from checks import require
import json
import random
import sys
from math import gcd, isqrt, lcm, log2
from pathlib import Path
from flint import fmpq as Q, fmpq_mat, ctx

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1] / "output"
from free_images import make_tape
from folded import fast_source, fast_series


def v2(x):
    require(x, "x")
    return (abs(x) & -abs(x)).bit_length() - 1


def primitive(coeff):
    coeff = list(map(Q, coeff))
    L = lcm(*(int(x.q) for x in coeff))
    ints = [int(L * x) for x in coeff]
    content = gcd(*ints)
    require(content, "content")
    return ([x // content for x in ints], L, content)


def integer_roots(c):
    while len(c) > 1 and (not c[-1]):
        c = c[:-1]
    if len(c) == 2:
        return [-c[0] // c[1]] if -c[0] % c[1] == 0 else []
    if len(c) == 3:
        d = c[1] ** 2 - 4 * c[0] * c[2]
        if d < 0 or isqrt(d) ** 2 != d:
            return []
        return sorted(
            {
                r // (2 * c[2])
                for r in (-c[1] + isqrt(d), -c[1] - isqrt(d))
                if r % (2 * c[2]) == 0
            }
        )
    return []


def measure(local, pre, D, sv, Fv, H):
    aa, bb, t = pre
    P = [Q(-(3**D) * (bb + 2**t), 2 ** (t + D)), Q(-(3**D) * aa, 2 ** (t + D))]
    power = [Q(1)]
    result = [Q(0)] * len(local)
    for c in local:
        for i, x in enumerate(power):
            result[i] += c * x
        new = [Q(0)] * (len(power) + 1)
        for i, x in enumerate(power):
            new[i] += P[0] * x
            new[i + 1] += P[1] * x
        power = new
    raw, L, content = primitive(result)
    reducedlocal, localL, localcontent = primitive(local)
    mod = 1 << H
    val = sum((c * pow(sv, i, mod) for i, c in enumerate(raw))) % mod
    require(val, "val")
    val_local = sum((c * pow(Fv, i, mod) for i, c in enumerate(reducedlocal))) % mod
    require(val_local, "val_local")
    prec = v2(val)
    height = sum((abs(x) for x in raw))
    roots = integer_roots(raw)
    localroots = integer_roots(reducedlocal)
    admissible = [r for r in roots if r > 0 and (r - sv) % (1 << prec) == 0]
    return dict(
        coefficients=list(map(str, raw)),
        local_coefficients=list(map(str, reducedlocal)),
        full_clearing=str(L),
        full_content=str(content),
        local_clearing=str(localL),
        local_content=str(localcontent),
        precision=prec,
        local_precision=v2(val_local),
        height=log2(height),
        gain=prec - log2(height),
        positive_integer_roots=[r for r in roots if r > 0],
        admissible_positive_roots=admissible,
        local_integer_roots=localroots,
    )


def series(ds, anchor, n):
    S = [0]
    for d in ds[anchor + 1 : anchor + n + 1]:
        S.append(S[-1] + d)
    return ([Q(2) ** (s + k) / Q(3) ** s for k, s in enumerate(S)], S)


def kernel1(C):
    R, rank = fmpq_mat(C).rref()
    n = len(C[0])
    pivots = [next((j for j in range(n) if R[i, j])) for i in range(rank)]
    free = [j for j in range(n) if j not in pivots]
    require(len(free) == 1, (len(C), n, rank))
    b = [Q(0)] * n
    b[free[0]] = 1
    for i, j in enumerate(pivots):
        b[j] = -R[i, free[0]]
    require(
        all((not sum((x * y for x, y in zip(r, b))) for r in C)),
        "all((not sum((x * y for x, y in zip(r, b))) for r in C))",
    )
    return b


def quadratic():
    output = []
    H = 25000
    for family in ("p2", "tm"):
        ds, pre = make_tape(family, 0)
        sv, Fv = (fast_source(ds, H), fast_series(ds, H))
        for degree in (1, 2):
            for m in (1, 2, 3, 4, 6, 8, 10, 12):
                contacts = degree * (m + 1) - 1
                last = m + contacts + 2
                a, _ = series(ds, 0, last + 1)
                powers = [None, a]
                if degree == 2:
                    powers.append(
                        [
                            sum((a[i] * a[k - i] for i in range(k + 1)))
                            for k in range(len(a))
                        ]
                    )
                C = [
                    [
                        powers[j][s - k]
                        for j in range(1, degree + 1)
                        for k in range(m + 1)
                    ]
                    for s in range(m + 1, m + contacts + 1)
                ]
                b = kernel1(C)
                local = [
                    -sum(
                        (
                            b[(j - 1) * (m + 1) + k] * sum(powers[j][: m - k + 1])
                            for j in range(1, degree + 1)
                            for k in range(m + 1)
                        )
                    )
                ]
                local += [
                    sum(b[(j - 1) * (m + 1) : j * (m + 1)])
                    for j in range(1, degree + 1)
                ]
                row = measure(local, pre, 4, sv, Fv, H)
                row.update(
                    family=family,
                    degree=degree,
                    m=m,
                    contacts=contacts,
                    polynomial_lift=list(map(str, b)),
                )
                output.append(row)
                print(
                    "quadratic",
                    family,
                    degree,
                    m,
                    row["precision"],
                    round(row["height"], 3),
                    round(row["gain"], 3),
                    row["admissible_positive_roots"],
                    flush=True,
                )
                (HERE / "quadratic.json").write_text(json.dumps(output))


def modular():
    rng = random.Random(527)
    ds = [4]
    for _ in range(3000):
        ds.append(ds[-1] + 1 + rng.randrange(2))
    H = 50000
    sv, Fv = (fast_source(ds, H), fast_series(ds, H))
    a, S = series(ds, 0, 1500)
    output = []
    for m in (2, 4, 6, 8):
        for N in (1, 2, 4, 6, 12):
            starts = [j for j in range(m + 1, len(S) - 2) if S[j] % N == S[m + 1] % N][
                : m + 1
            ]
            p = starts[0] - 1
            C = [
                [sum((a[j - i] for j in range(s, t))) for i in range(m + 1)]
                for s, t in zip(starts, starts[1:])
            ]
            b = kernel1(C)
            U = sum(b)
            V = -sum((b[i] * sum(a[: p - i + 1]) for i in range(m + 1)))
            row = measure([V, U], (1, 0, 0), 4, sv, Fv, H)
            bint, bL, bcontent = primitive(b)
            imageU = sum(bint)
            imageV = -sum((bint[i] * sum(a[: p - i + 1]) for i in range(m + 1)))
            pair, clear, g = primitive([imageV, Q(imageU)])
            odd = g >> v2(g)
            row.update(
                m=m,
                N=N,
                starts=starts,
                depths=ds[: starts[-1] + 2],
                polynomial_lift=list(map(str, bint)),
                image_content=str(g),
                image_content_odd=str(odd),
                image_content_bits=log2(odd),
            )
            output.append(row)
            print(
                "modular",
                m,
                N,
                starts[-1],
                row["precision"],
                round(row["gain"], 3),
                "odd bits",
                round(log2(odd), 3),
                flush=True,
            )
            (HERE / "modular.json").write_text(json.dumps(output))


def strong_modular():
    rng = random.Random(527)
    ds = [4]
    for _ in range(3000):
        ds.append(ds[-1] + 1 + rng.randrange(2))
    S = [0]
    for d in ds[1:]:
        S.append(S[-1] + d)
    output = []
    for m in (2, 4, 6):
        for N in (2, 3, 4, 6):
            seen = {}
            starts = None
            for s in range(m + 1, 601):
                sig = tuple((S[s - i] % N for i in range(m + 1)))
                seen.setdefault(sig, []).append(s)
                if len(seen[sig]) == m + 1:
                    starts = seen[sig]
                    break
            if starts is None:
                output.append(dict(m=m, N=N, missing_through=600))
                print(
                    "strong", m, N, "no repeated full signature through600", flush=True
                )
                continue
            H = S[starts[-1] + 2] + starts[-1] + 200
            sv, Fv = (fast_source(ds, H), fast_series(ds, H))
            a, _ = series(ds, 0, starts[-1] + 2)
            p = starts[0] - 1
            C = [
                [sum((a[j - i] for j in range(s, t))) for i in range(m + 1)]
                for s, t in zip(starts, starts[1:])
            ]
            b = kernel1(C)
            U = sum(b)
            V = -sum((b[i] * sum(a[: p - i + 1]) for i in range(m + 1)))
            row = measure([V, U], (1, 0, 0), 4, sv, Fv, H)
            bint, _, _ = primitive(b)
            imageV = -sum((bint[i] * sum(a[: p - i + 1]) for i in range(m + 1)))
            _, _, g = primitive([imageV, Q(sum(bint))])
            odd = g >> v2(g)
            row.update(
                m=m,
                N=N,
                starts=starts,
                depths=ds[: starts[-1] + 2],
                polynomial_lift=list(map(str, bint)),
                image_content=str(g),
                image_content_odd=str(odd),
                image_content_bits=log2(odd),
            )
            output.append(row)
            print(
                "strong",
                m,
                N,
                starts,
                "precision",
                row["precision"],
                "gain",
                round(row["gain"], 3),
                "odd bits",
                round(log2(odd), 3),
                flush=True,
            )
            (HERE / "strong_modular.json").write_text(json.dumps(output))
    (HERE / "strong_modular.json").write_text(json.dumps(output))


if __name__ == "__main__":
    globals()[sys.argv[1]]()
