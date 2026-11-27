"""Check telescoping determinants and exact dyadic images of scalar blocks."""

from checks import require
import json
from math import gcd, lcm
from flint import fmpz_mat
from free_images import Q, fmpq_mat, OUT, make_tape, dot, record
from folded import fast_source, fast_series
from repairs import source, val2, residue


def case(anchor, m, L):
    ds, pre = make_tape("tm", anchor)
    D = ds[anchor]
    p = m + L - 1
    starts = [p + 1 + r * L for r in range(m)]
    limit = starts[-1] + 10
    e = [0]
    for d in ds[anchor + 1 : anchor + limit + 1]:
        e.append(e[-1] + d - D)
    w = [e[k] + (D + 1) * k for k in range(limit + 1)]
    a = [Q(2) ** w[k] / Q(3) ** (e[k] + D * k) for k in range(limit + 1)]
    C = [
        [sum((a[t - i] for t in range(s, s + L))) for i in range(m + 1)]
        for s in starts[:-1]
    ]
    V = [-sum(a[: p - i + 1]) for i in range(m + 1)]
    augmented = fmpq_mat([[Q(1)] * (m + 1), V] + C)
    boundary = fmpq_mat([[a[s - i] for i in range(1, m + 1)] for s in starts])
    require(
        abs(augmented.det()) == abs(boundary.det()),
        "abs(augmented.det()) == abs(boundary.det())",
    )
    integers = []
    for row in C:
        d = lcm(*(int(v.q) for v in row))
        r = [int(d * v) for v in row]
        g = gcd(*r)
        integers.append([x // g for x in r])
    cm = fmpz_mat(integers).transpose()
    h, transform = cm.hnf(transform=True)
    require(transform * cm == h, "transform * cm == h")
    ker = transform.tolist()[m - 1 :]
    require(
        len(ker) == 2 and all((not x for row in h.tolist()[m - 1 :] for x in row)),
        "len(ker) == 2 and all((not x for row in h.tolist()[m - 1:] for x in row))",
    )
    require(
        all((dot(row, k) == 0 for row in C for k in ker)),
        "all((dot(row, k) == 0 for row in C for k in ker))",
    )
    image = [[sum(b), dot(V, b)] for b in ker]
    det = fmpq_mat(image).det()
    actual = val2(int(det.p)) - val2(int(det.q))
    predicted = w[starts[-1] - m] + sum(
        (w[starts[r - 1] - r] - w[starts[r - 1] - r - 1] for r in range(1, m))
    )
    require(actual == predicted, "actual == predicted")
    require(any((sum(b) % 2 for b in ker)), "any((sum(b) % 2 for b in ker))")
    mod = 1 << predicted + 128
    Fv = 0
    E = 0
    k = 0
    while E + (D + 1) * k < predicted + 128:
        Fv = (
            Fv + pow(2, E + (D + 1) * k, mod) * pow(pow(3, E + D * k, mod), -1, mod)
        ) % mod
        k += 1
        E += ds[anchor + k] - D
    values = [(residue(Q(u), mod) * Fv + residue(Q(v), mod)) % mod for u, v in image]
    require(all(values), "all(values)")
    require(
        min((val2(x) for x in values)) == predicted,
        "min((val2(x) for x in values)) == predicted",
    )
    return dict(
        anchor=anchor,
        m=m,
        L=L,
        P=predicted,
        basis_values=[val2(x) for x in values],
        determinant=str(det),
        image=[[str(x) for x in row] for row in image],
    )


def main():
    ds, _ = make_tape("tm", 0)
    for H in (8, 19, 64, 127, 513, 2048):
        require(
            fast_source(ds, H) == source(ds, H), "fast_source(ds, H) == source(ds, H)"
        )
        require(
            (81 * (fast_source(ds, H) + 1) + 16 * fast_series(ds, H)) % (1 << H) == 0,
            "(81 * (fast_source(ds, H) + 1) + 16 * fast_series(ds, H)) % (1 << H) == 0",
        )
    cases = []
    for anchor in (12, 20, 40):
        for m in (2, 3, 4, 6):
            for L in (1, 2, 3, 4):
                cases.append(case(anchor, m, L))
    (OUT / "folded_identity.json").write_text(json.dumps(cases))
    print(
        "exact folded identities and source images",
        len(cases),
        "source checks",
        6,
        flush=True,
    )


if __name__ == "__main__":
    main()
