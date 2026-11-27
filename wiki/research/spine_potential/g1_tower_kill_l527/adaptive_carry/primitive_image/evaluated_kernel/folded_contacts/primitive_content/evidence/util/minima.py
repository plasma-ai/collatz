"""Exact finite successive minima, with certified one-coordinate enumeration.

A complete one-coordinate enumeration certifies both minima.
All output is finite evidence; no source irrationality is presumed.
"""

from checks import require
import functools
import json
import sys
from math import isqrt, log2
from pathlib import Path
from flint import fmpq as Q, fmpq_mat, ctx

ctx.threads = 1
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parents[1] / "output"
import gzip
from free_images import make_tape, parts_for
from folded import fast_source
from transport import metric, chart

ASSETS = Path(__file__).resolve().parents[3] / "evidence/assets"


def asset(name):
    return json.loads(gzip.decompress((ASSETS / (name + ".json.gz")).read_bytes()))


def old_system(name):
    forms = [asset(name + "_" + tag) for tag in ("ordinary", "paid")]
    if name.startswith("folded_"):
        _, length, degree = name.split("_")
        length, degree = (int(length), int(degree))
        parts = parts_for("tm", 0)
        head = degree + length - 1
    else:
        family, level, degree = name.split("_")
        degree = int(degree)
        parts = parts_for(family, int(level))
        head = degree
    moments = [
        [
            (-1 if signed and k.bit_count() % 2 else 1) * x ** (k * k) * y**k
            for k in range(head + 1)
        ]
        for _, signed, x, y in parts
    ]
    weights = [
        (Q(162) / abs(parts[0][0]) if i == 0 else Q(0))
        + 16 * sum((abs(t) for t in moments[i][: head - k + 1]))
        for i in range(len(parts))
        for k in range(degree + 1)
    ]
    require(
        all((len(f["coefficients"]) == len(weights) for f in forms)), "full lift size"
    )
    return dict(forms=forms, weights=list(map(str, weights)), H=forms[0]["H"])


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def cost(rows, v):
    return sum((abs(dot(r, v)) for r in rows))


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def logq(x):
    return log2(int(x.p)) - log2(int(x.q))


def area(rows):
    rays = [v for x, y in rows if x or y for v in ((-y, x), (y, -x))]

    def half(v):
        return int(v[1] < 0 or (not v[1] and v[0] < 0))

    def cmp(u, v):
        h = half(u) - half(v)
        z = det(u, v)
        return h if h else -1 if z > 0 else 1 if z < 0 else 0

    rays.sort(key=functools.cmp_to_key(cmp))
    vertices = [tuple((x / cost(rows, v) for x in v)) for v in rays]
    return sum((det(a, b) for a, b in zip(vertices, vertices[1:] + vertices[:1]))) / 2


def certified_minima(rows):
    basis = [(1, 0), (0, 1)]
    vectors = [[dot(r, v) for r in rows] for v in basis]
    while True:
        q = [dot(v, v) for v in vectors]
        if q[1] < q[0]:
            basis.reverse()
            vectors.reverse()
            q.reverse()
        c = int((dot(*vectors) / q[0] + Q(1, 2)).floor())
        if not c:
            break
        basis[1] = tuple((y - c * x for x, y in zip(*basis)))
        vectors[1] = [y - c * x for x, y in zip(*vectors)]
    require(abs(det(*basis)) == 1, "abs(det(*basis)) == 1")
    reduced = list(zip(*vectors))
    q1, q2 = [dot(v, v) for v in vectors]
    cross = dot(*vectors)
    gram = q1 * q2 - cross * cross
    R = max((sum((abs(x) for x in v)) for v in vectors))
    jb = isqrt(int((R * R * q1 / gram).floor()))
    require(jb < 10000, jb)
    breaks = sorted(((-y / x, abs(x)) for x, y in reduced if x))
    total = sum((w for _, w in breaks))
    accum = Q(0)
    for point, w in breaks:
        accum += w
        if 2 * accum >= total:
            median = point
            break
    choices = []
    for j in range(-jb, jb + 1):
        k = int((j * median).floor())
        for i in range(k - 2, k + 3):
            if i or j:
                v = (i, j)
                s = cost(reduced, v)
                if s <= R:
                    choices.append((s, v))
    first = min(choices)
    second = min((v for v in choices if det(first[1], v[1])))
    a = area(reduced)
    product = first[0] * second[0] * a
    require(2 <= product <= 4, "2 <= product <= 4")

    def original(v):
        return tuple((v[0] * basis[0][i] + v[1] * basis[1][i] for i in range(2)))

    return dict(
        gain1=-logq(first[0]),
        gain2=-logq(second[0]),
        area_half=logq(a) / 2,
        delta=logq(product),
        lambda1=str(first[0]),
        lambda2=str(second[0]),
        area=str(a),
        vectors=[list(original(first[1])), list(original(second[1]))],
        enumeration_bound=jb,
    )


def scalar_metric(anchor, m, L):
    ds, (aa, bb, t) = make_tape("tm", anchor)
    D = ds[anchor]
    p = m + L - 1
    starts = [p + 1 + r * L for r in range(m)]
    end = starts[-1] + L + 2
    S = [0]
    for d in ds[anchor + 1 : anchor + end + 1]:
        S.append(S[-1] + d)
    a = [Q(2) ** (S[k] + k) / Q(3) ** S[k] for k in range(end + 1)]
    w = [S[k] + k for k in range(end + 1)]
    C = [
        [sum((a[j - i] for j in range(s, s + L))) for i in range(m + 1)]
        for s in starts[:-1]
    ]
    matrix = fmpq_mat([r[2:] for r in C])
    sol = matrix.solve(fmpq_mat([[-r[0], -r[1]] for r in C]))
    lifts = [
        [Q(1), Q(0)] + [sol[k, 0] for k in range(m - 1)],
        [Q(0), Q(1)] + [sol[k, 1] for k in range(m - 1)],
    ]
    head = [sum(a[: p - i + 1]) for i in range(m + 1)]
    pairs = []
    for b in lifts:
        U, V = (sum(b), -dot(head, b))
        require(all((not dot(r, b) for r in C)), "all((not dot(r, b) for r in C))")
        pairs.append([-(3**D) * aa * U, -(3**D) * (bb + 2**t) * U + 2 ** (t + D) * V])
    inv = fmpq_mat(pairs).inv()
    weights = [3**D * (aa + bb + 2**t) + 2 ** (t + D) * h for h in head]
    rows = [
        [
            weights[k] * sum((lifts[j][k] * inv[i, j] for j in range(2)))
            for i in range(2)
        ]
        for k in range(m + 1)
    ]
    P = w[starts[-1] - m] + sum(
        (w[starts[r] - r - 1] - w[starts[r] - r - 2] for r in range(m - 1))
    )
    saved = next(
        (r for r in asset("scalar") if (r["anchor"], r["m"], r["L"]) == (anchor, m, L))
    )
    H = saved["H"]
    rho = fast_source(ds, H + 100)
    synthetic = dict(H=H, forms=[dict(A="1", B=str(-rho))])
    normalized, cert = chart(rows, synthetic)
    return (normalized, dict(H=H, P=P, chart=cert))


def main():
    output = []
    keys = [
        "p2_0_2",
        "p2_0_4",
        "p2_0_8",
        "tm_0_1",
        "tm_0_2",
        "tm_0_3",
        "tm_1_1",
        "folded_2_2",
        "folded_3_3",
        "folded_4_4",
    ]
    for name in keys:
        data = old_system(name)
        rows, _ = metric(data)
        rows, _ = chart(rows, data)
        ans = certified_minima(rows)
        ans.update(name=name, H=data["H"])
        output.append(ans)
        print(
            name,
            data["H"],
            *(round(ans[k], 4) for k in ("gain1", "gain2", "area_half", "delta")),
            flush=True,
        )
        (HERE / "minima.json").write_text(json.dumps(output))
    for anchor in (12, 20, 40):
        for m in (2, 4, 8):
            for L in (1, 2, 4, 8):
                rows, meta = scalar_metric(anchor, m, L)
                ans = certified_minima(rows)
                ans.update(name=f"scalar_{anchor}_{m}_{L}", **meta)
                output.append(ans)
                print(
                    ans["name"],
                    ans["H"],
                    *(
                        round(ans[k], 4)
                        for k in ("gain1", "gain2", "area_half", "delta")
                    ),
                    flush=True,
                )
                (HERE / "minima.json").write_text(json.dumps(output))


if __name__ == "__main__":
    main()
