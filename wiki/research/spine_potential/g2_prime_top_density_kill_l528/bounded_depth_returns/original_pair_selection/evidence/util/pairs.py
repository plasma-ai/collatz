"""Complete threshold search for dyadic weights on fixed actual prefix pairs.

Each source stays fixed. The finite fixtures stop at first descent and have
their entire positive future checked for pd labels. No infinite supplier is
inferred. Omitted dyadic weights have a proved upper quality below one.
"""

import importlib.util
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file()
)
ENTRY = ROOT / Path(
    "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_phase_content/evidence/main.py"
)
spec = importlib.util.spec_from_file_location("terminal_evidence", ENTRY)
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def v2(x):
    if not x:
        raise ArithmeticError("valuation of zero")
    x = abs(x)
    return (x & -x).bit_length() - 1


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def prefixes(n):
    xs, ds, envelopes = core.orbit_envelope(n)
    s, c = 1, 1
    rr = []
    for t, x in enumerate(xs[1:]):
        if x < n:
            return rr
        nn = t + 1
        check(3**s * n + c == 2**nn * x, "original row")
        rr.append(dict(t=t, N=nn, s=s, C=c, X=x, D=envelopes[nn], depth=ds[nn]))
        if x % 2:
            c = 3 * c + 2**nn
            s += 1
    raise ArithmeticError("no first descent in certified orbit")


def data(u, v, d):
    ni, nj, si = u["N"], v["N"], u["s"]
    o = v["s"] - si
    power = 3**o
    cnum = v["C"] - power * u["C"]
    check(cnum % 2**ni == 0, "intervening deposit")
    c = cnum // 2**ni
    dp, dm = max(d, 0), max(-d, 0)
    delta = 2**dp - 2**dm * power
    a = 3**si * delta
    b = delta * u["C"] - 2 ** (ni + dm) * c
    e = 2 ** (ni + dp) * u["X"] - 2 ** (nj + dm) * v["X"]
    check(e != 0, "finite fixture has an unexpected vanishing pair")
    g = gcd(a, b)
    nu = v2(e // g)
    height = (abs(a) + abs(b)) // g
    return a // g, b // g, nu, F(2**nu, height), g


def bounds(u, v):
    ni, nj = u["N"], v["N"]
    vi, vj = v2(u["X"]), v2(v["X"])
    o = v["s"] - u["s"]
    power = 3**o
    c = (v["C"] - power * u["C"]) // 2**ni
    check(o > 0 and c > 0, "positive odd segment")
    # For d>=positive_cut, v2(E)=Nj+vj and |Delta|=2^d-3^O.
    positive_cut = max(
        1, nj - ni + vj - vi + 1, (power + 2 ** (nj + vj) * c).bit_length()
    )
    # For d=-e<=-negative_cut, v2(E)=Ni+vi and |Delta|=2^e*3^O-1.
    negative_cut = max(1, ni + vi - nj - vj + 1)
    while 2**negative_cut * power <= 1 + 2 ** (ni + vi) * c:
        negative_cut += 1
    check(2**positive_cut - power > 2 ** (nj + vj) * c, "upper cutoff")
    check(2**negative_cut * power - 1 > 2 ** (ni + vi) * c, "lower cutoff")
    return negative_cut, positive_cut


def census(n):
    rr = prefixes(n)
    quiet = [u for u in rr if u["D"] == 3 * u["depth"] and u["depth"] <= 3]
    available = {u["t"]: u for u in core.rows(n)}
    best = None
    counts = dict(pairs=0, weights=0, beyond_checks=0, free_only_pairs=0)
    best_by_pair = []
    for u, v in combinations(quiet, 2):
        if u["s"] == v["s"]:
            continue
        counts["pairs"] += 1
        without = u["t"] not in available or v["t"] not in available
        counts["free_only_pairs"] += without
        neg, pos = bounds(u, v)
        selected = None
        for d in range(1 - neg, pos):
            counts["weights"] += 1
            a, b, nu, quality, g = data(u, v, d)
            check(
                a * n + b != 0 and F(2**nu, abs(a) + abs(b)) == quality,
                "primitive original quality",
            )
            if quality >= 1 and (selected is None or quality > selected["Q"]):
                selected = dict(
                    n=n,
                    t=[u["t"], v["t"]],
                    N=[u["N"], v["N"]],
                    X=[u["X"], v["X"]],
                    depth=[u["depth"], v["depth"]],
                    s=[u["s"], v["s"]],
                    d=d,
                    A=a,
                    B=b,
                    nu=nu,
                    Q=quality,
                    g=g,
                    outside_clearing_bank=without,
                    interval=[1 - neg, pos - 1],
                )
        for d in (-neg, -neg - 1, -neg - 8, pos, pos + 1, pos + 8):
            counts["beyond_checks"] += 1
            check(data(u, v, d)[3] < 1, "tail quality cutoff")
        if selected is not None:
            best_by_pair.append(selected)
            if best is None or selected["Q"] > best["Q"]:
                best = selected
    existing_best = None
    for u, v in combinations(quiet, 2):
        if u["t"] not in available or v["t"] not in available:
            continue
        p = core.pair(n, available[u["t"]], available[v["t"]], phase=True)
        if p is not None and (
            existing_best is None or p["primitive"][3] > existing_best
        ):
            existing_best = p["primitive"][3]

    def encode(r):
        return {k: (str(v) if isinstance(v, F) else v) for k, v in r.items()}

    return dict(
        n=n,
        cuts=len(rr),
        shallow_cuts=len(quiet),
        counts=counts,
        best=encode(best) if best else None,
        terminal_best=str(existing_best),
        best_by_pair=[encode(z) for z in best_by_pair],
    )
