"""Plateau blocks: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from math import gcd, isqrt
import json

HERE = OUT
from bootstrap import cs, norms, exchange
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


def run(kind, Nmax):
    original = norms.setup
    word = None
    if kind in ("log", "logburst"):
        word = letters(kind)
        f = cs.word_coefficients(word, Nmax + 1)

        def new_setup(_, N):
            old_burst = cs.burst_word
            cs.burst_word = lambda _: word
            try:
                return original("burst", N)
            finally:
                cs.burst_word = old_burst

        norms.setup = new_setup
    elif kind == "tm":
        f = cs.coefficients(norms.forms.depths("tm", 2000), Nmax + 1)
    elif kind == "quadratic":
        f = cs.coefficients([4 + i * i for i in range(1000)], Nmax + 1)
    else:
        f = cs.word_coefficients(cs.burst_word(300), Nmax + 1)
    try:
        schedule = normal_schedule(f, Nmax)
        chosen = sorted(
            set(
                (
                    next((v for v in schedule if v >= target), schedule[-1])
                    for target in (100, 200, 400, 800, 1600)
                    if target <= Nmax
                )
            )
        )
        print(
            kind,
            "normal count",
            len(schedule),
            "chosen",
            chosen,
            "max gap",
            max((b - a for a, b in zip(schedule, schedule[1:]))),
            flush=True,
        )
        cuts = []
        summary = []
        for N in chosen:
            S = exchange.setup(kind, N)
            _require(
                S is not None and S["N"] == 2 * S["n"],
                "S is not None and S['N'] == 2 * S['n']",
            )
            checks = exchange.full_lift_checks(S)
            summary.append(
                dict(
                    N=N,
                    H=S["H"],
                    n=S["n"],
                    first_gain_bits=exchange.lg(S["first_gain"]),
                    pair_gain_bits=exchange.lg(S["pair_gain"]),
                    root_signs=[r["root_sign"] for r in checks],
                    valuation=[r["actual_value_v2"] for r in checks],
                    lifts=checks,
                )
            )
            cuts.append(S)
            print(
                kind,
                "cut",
                {k: v for k, v in summary[-1].items() if k != "lifts"},
                flush=True,
            )
        comparisons = []
        for a, b in zip(cuts, cuts[1:]):
            row = exchange.comparison(a, b)
            comparisons.append(row)
            print(kind, "block", row, flush=True)
        result = dict(
            kind=kind, Nmax=Nmax, normals=schedule, cuts=summary, blocks=comparisons
        )
        (OUT / f"blocks_{kind}_{Nmax}.json").write_text(
            json.dumps(result, indent=2) + "\n"
        )
    finally:
        norms.setup = original
