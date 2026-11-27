"""Formal logarithmic-depth words and exact normal-cut schedules."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from math import gcd, isqrt

HERE = OUT
from bootstrap import cs
from flint import fmpz_poly as Poly


def letters(kind, count=2400):
    ds = [4 + (i + 1).bit_length() - 1 for i in range(count + 1)]
    if kind == "log":
        return [a for d in ds for a in [1] * d + [0]]
    if kind == "logburst":
        ds = [d + 12 for d in ds]
        out = []
        for i, d in enumerate(ds[:-1]):
            b = (3 * ds[i + 1] - (isqrt(d - 1) + 1) - 2) // 4
            Q = 3 * ds[i + 1] - 2 * (1 + 2 * b)
            _require(1 < Q <= 5 * d, "1 < Q <= 5 * d")
            out += [1] * d + [0] + [1, 0] * b
        return out
    raise ValueError(kind)


def normal_schedule(f, Nmax):
    """Same fraction-free update as retained module(), recording degrees only."""
    q = Poly([0, 1])
    basis = [(Poly([1]), Poly([])), (Poly([]), Poly([1]))]
    items = sorted(f.items())
    active = []
    idx = 0
    cuts = []
    for k in range(Nmax):
        while idx < len(items) and items[idx][0] <= k:
            active.append(items[idx])
            idx += 1
        e = [
            sum((int(row[0][k - j]) * c for j, c in active if k - j <= row[0].degree()))
            - int(row[1][k])
            for row in basis
        ]
        choices = [i for i in (0, 1) if e[i]]
        _require(choices, "choices")
        pivot = min(choices, key=lambda i: (cs.degree(basis[i]), cs.position(basis[i])))
        other = 1 - pivot
        old = basis[:]
        basis[pivot] = tuple((q * p for p in old[pivot]))
        if e[other]:
            g = gcd(e[pivot], e[other])
            basis[other] = cs.primitive(
                tuple(
                    (
                        e[pivot] // g * old[other][j] - e[other] // g * old[pivot][j]
                        for j in (0, 1)
                    )
                )
            )
        _require(
            sum((cs.degree(row) for row in basis)) == k + 1,
            "sum((cs.degree(row) for row in basis)) == k + 1",
        )
        if cs.degree(basis[0]) == cs.degree(basis[1]):
            cuts.append(k + 1)
    return cuts
