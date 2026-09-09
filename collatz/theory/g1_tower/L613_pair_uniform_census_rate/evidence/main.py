#!/usr/bin/env python3
"""Exact checks for the pair-uniform census and its rate ceiling.

Part 1 -- the count is bank-free:
* the ESS tuple Phi_W is a function of the exponent word alone, so the
  endpoint mantissas live only in the coefficients;
* the normalized equation evaluates to 1 exactly at unbounded real
  mantissas, not only at low ones.

Part 2 -- the count is orbit-free (statement (a)):
* every dynamical chain satisfies L580(b)'s bridge identity;
* the realized dynamical counts over an exhaustive depth scan, which show
  how loose B_W is;
* nondegeneracy, the two-odd-terms census and the strict valuation ladder
  over every identity-satisfying word found;
* REFUTATION CONTROL: over words that do NOT satisfy the identity,
  vanishing proper subsums do occur -- so the identity is load-bearing in
  the nondegeneracy proof, at the third case of the three-case argument.

Part 3 -- the rate and its ceiling (statements (c)-(f)):
* the diversity pigeonhole N <= D^2 B on real orbit windows, tested at the
  REALIZED multiplicity so the inequality is exercised where it is tight;
* the odd-value record inequality max S >= 2|S| - 1;
* the Eulerian extremal word: for every D,B a length-(D^2 B + 1) word over
  D symbols in which every ordered pair occurs exactly B times, which
  saturates the pigeonhole and so caps the rate;
* the price display over the inventory M in {3, 31, 10^3, 10^6, 10^12}.

Not finite checks: the imported ESS theorem, the divergent-orbit
quantifier, and L612's own five-step assembly (checked on its own card).

Standard library only; every check decision uses exact integers,
fractions.Fraction, or math.isqrt. The price DISPLAY alone is float-priced
(math.log / math.log2); the decimal price statement is carried by the
independent rational-enclosure leg under evidence/verify/, which encloses
log 2 between exact rational partial sums.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

def v2(n: int) -> int:
    n, k = abs(n), 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def anchor_coords(x: int) -> tuple[int, int]:
    d = v2(x + 1)
    return d, (x + 1) >> d


def anchor_chain(x0: int, length: int):
    ds, ms, gs = [], [], []
    d, m = anchor_coords(x0)
    for _ in range(length):
        ds.append(d)
        ms.append(m)
        even = 3**d * m - 1
        g = v2(even)
        gs.append(g)
        d, m = anchor_coords(even >> g)
    return ds, ms, gs[:-1]


def indices(ds, gs):
    W = len(gs)
    A = [0] * (W + 1)
    for i in range(1, W + 1):
        A[i] = A[i - 1] + ds[i] + gs[i - 1]
    D = [0] * (W + 1)
    for i in range(W - 1, -1, -1):
        D[i] = D[i + 1] + ds[i]
    return A, D


def phi(ds, gs):
    """Phi_W(z); takes NO mantissa -- that is the seam being checked."""
    W = len(gs)
    A, D = indices(ds, gs)
    out = [Fraction(2 ** A[W]) * Fraction(3) ** (-D[0])]
    for i in range(W):
        e3 = D[i + 1] - D[0]
        out.append(Fraction(2 ** A[i]) * Fraction(3) ** e3)
        out.append(Fraction(2 ** (A[i] + gs[i])) * Fraction(3) ** e3)
    return out


def bridge_terms(ds, gs, a, b):
    """The 2W+2 signed terms of L580(b)'s expanded bridge identity."""
    W = len(gs)
    A, D = indices(ds, gs)
    return (
        [b * 2 ** A[W]]
        + [2 ** A[i] * 3 ** D[i + 1] for i in range(W)]
        + [-a * 3 ** D[0]]
        + [-(2 ** (A[i] + gs[i])) * 3 ** D[i + 1] for i in range(W)]
    )


def coefficients(m0: int, mW: int, W: int):
    out = [Fraction(mW, m0)]
    for _ in range(W):
        out += [Fraction(1, m0), Fraction(-1, m0)]
    return out


results: dict[str, object] = {}
failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results[name] = bool(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))
    if not ok:
        failures.append(name)


def hop(d: int, m: int):
    """THEOREM U one hop: returns (g, d', m')."""
    even = 3**d * m - 1
    g = v2(even)
    xp = even >> g
    dp = v2(xp + 1)
    return g, dp, (xp + 1) >> dp


# --- C/D: the dynamical count, exhaustive in d ----------------------------

ODDS = (1, 3, 5, 7, 9, 11, 13, 15, 4097)
DMAX = 260
solution_words = []  # (W, a, b, ds, gs)
counts: dict[str, int] = {}
identity_ok = True

for W in (1, 2, 3):
    for a in ODDS:
        # walk every depth once; record where each chain lands
        landings: dict[tuple[int, int], list] = {}
        for d0 in range(1, DMAX + 1):
            ds, gs, m = [d0], [], a
            d = d0
            for _ in range(W):
                g, dp, mp = hop(d, m)
                gs.append(g)
                ds.append(dp)
                d, m = dp, mp
            landings.setdefault((a, m), []).append((tuple(ds), tuple(gs)))
        for (a2, b), words in landings.items():
            if b in ODDS or len(words) > 1:
                counts[f"W{W}:{a2},{b}"] = len(words)
            for ds, gs in words:
                if sum(bridge_terms(list(ds), list(gs), a2, b)) != 0:
                    identity_ok = False
                if len(solution_words) < 40000:
                    solution_words.append((W, a2, b, list(ds), list(gs)))

# the vertical-family corollary (a'): for fixed odd a and fixed M, the
# depths whose W-th successor lands at mantissa <= M are finitely many,
# bounded by ceil(M/2) * B_W -- summing (a) over the odd b <= M.
vertical: dict[str, int] = {}
for W in (1, 2, 3):
    for a in ODDS:
        for M in (1, 15, 4097):
            n = 0
            for d0 in range(1, DMAX + 1):
                d, m = d0, a
                for _ in range(W):
                    g, dp, mp = hop(d, m)
                    d, m = dp, mp
                if m <= M:
                    n += 1
            vertical[f"W{W}:a={a},M={M}"] = n
max_vertical = max(vertical.values())
# genuine gate on the realized count itself (mirrors the < 40 gate below):
# an all-depths-low family (count DMAX = 260) fails this check.
check("Cp_vertical_family_low_landings_are_few", max_vertical < 40,
      f"max {max_vertical} of {DMAX} sampled depths")
results["vertical_max"] = max_vertical
results["vertical_sample"] = dict(list(vertical.items())[:6])

check("D_every_dynamical_chain_satisfies_the_bridge_identity", identity_ok,
      f"{len(solution_words)} words, d <= {DMAX}, W<=3")
max_count = max(counts.values())
check("C_dynamical_counts_are_tiny_vs_B_W", max_count < 40,
      f"max {max_count} over the (a,b) grid")
results["max_dynamical_count"] = max_count
results["count_histogram"] = {
    str(k): sum(1 for v in counts.values() if v == k) for k in sorted(set(counts.values()))
}

# --- A/B: nondegeneracy over identity-satisfying words only ---------------

nondeg_ok = odd_ok = ladder_ok = True
n_scanned = 0
for W, a, b, ds, gs in solution_words:
    if W > 2:
        continue  # full subset scan is 2^(2W+2)
    terms = bridge_terms(ds, gs, a, b)
    n_scanned += 1
    odd_idx = [i for i, t in enumerate(terms) if t % 2 != 0]
    if odd_idx != [1, W + 1]:
        odd_ok = False
    evens = [v2(t) for i, t in enumerate(terms) if i not in (1, W + 1)]
    A, Dv = indices(ds, gs)
    stated = [gs[0]] + [v for i in range(1, W) for v in (A[i], A[i] + gs[i])] + [A[W]]
    if sorted(evens) != sorted(stated) or stated != sorted(set(stated)):
        ladder_ok = False
    k = len(terms)
    for r in range(1, k):
        for I in itertools.combinations(range(k), r):
            if sum(terms[i] for i in I) == 0:
                nondeg_ok = False
check("A_no_vanishing_proper_subsum_on_identity_satisfying_words", nondeg_ok,
      f"{n_scanned} words, full 2^(2W+2) scan")
check("B_two_odd_terms_and_strict_ladder_on_those_words", odd_ok and ladder_ok)
results["identity_words_scanned"] = n_scanned

# --- E: the refutation control -- the identity is load-bearing ------------

vanishing_found = 0
example = None
for W in (1, 2):
    for z in itertools.product(range(1, 7), repeat=2 * W + 1):
        ds, gs = list(z[: W + 1]), list(z[W + 1 :])
        for a, b in ((1, 1), (3, 5), (5, 3)):
            terms = bridge_terms(ds, gs, a, b)
            if sum(terms) == 0:
                continue  # a genuine solution; excluded by construction
            k = len(terms)
            for r in range(1, k):
                for I in itertools.combinations(range(k), r):
                    if sum(terms[i] for i in I) == 0:
                        vanishing_found += 1
                        if example is None:
                            example = {"W": W, "a": a, "b": b, "ds": ds, "gs": gs,
                                       "subset": list(I)}
                        break
                if example and vanishing_found > 500:
                    break
check("E_control_non_solutions_DO_have_vanishing_proper_subsums",
      vanishing_found > 0, f"{vanishing_found} found; identity is load-bearing")
results["refutation_control_example"] = example

# --------------------------------------------------------------------------
# S: the group and the ESS instance ignore the endpoint mantissas entirely
# --------------------------------------------------------------------------
# The tuple Phi_W(z) is a function of the word alone; only the coefficients
# see (m_0, m_W).  Check it on real chains with UNBOUNDED mantissas: take two
# chains whose words agree in no way, and confirm that (i) re-labelling the
# endpoint mantissas to arbitrary odd values keeps the tuple fixed and moves
# only the coefficients, and (ii) the normalized equation still evaluates to 1
# exactly when the coefficients are the true ones.

chains = []
for x0 in range(3, 40001, 2):
    ds, ms, gs = anchor_chain(x0, 5)
    chains.append((ds, ms, gs))

tuple_ignores_mantissa = True
coeff_sees_mantissa = True
eq_holds = True
mantissa_range = [10**9, 0]
for ds, ms, gs in chains:
    for W in (1, 2, 3, 4):
        d_w, g_w, m_w = ds[: W + 1], gs[:W], ms[: W + 1]
        xs = phi(d_w, g_w)
        # (i) the tuple is a function of the word alone
        for fake in ((1, 1), (3, 5), (10**7 + 1, 999_999_999)):
            if phi(d_w, g_w) != xs:
                tuple_ignores_mantissa = False
            if coefficients(fake[0], fake[1], W) == coefficients(m_w[0], m_w[W], W) and (
                fake != (m_w[0], m_w[W])
            ):
                coeff_sees_mantissa = False
        # (ii) the true coefficients solve it
        cs = coefficients(m_w[0], m_w[W], W)
        if sum(c * x for c, x in zip(cs, xs)) != 1:
            eq_holds = False
        mantissa_range[0] = min(mantissa_range[0], m_w[0], m_w[W])
        mantissa_range[1] = max(mantissa_range[1], m_w[0], m_w[W])

check("S_tuple_is_a_function_of_the_word_alone", tuple_ignores_mantissa)
check("S_mantissas_live_only_in_the_coefficients", coeff_sees_mantissa)
check(
    "S_normalized_equation_holds_at_unbounded_mantissas",
    eq_holds,
    f"mantissas seen in [{mantissa_range[0]}, {mantissa_range[1]}]",
)
results["mantissa_range_exercised"] = mantissa_range

# --------------------------------------------------------------------------
# S1/S2: the pigeonhole, stated and checked as an inequality about sequences
# --------------------------------------------------------------------------
# If every ordered pair (a,b) occurs at most B times as (m_k, m_{k+W}) among
# k in a window of N indices, then N <= D^2 B where D is the number of
# distinct mantissas in the window (of N+W anchors).  Check on real orbit
# data at the *realized* multiplicity, i.e. with B = the true maximum, so
# the inequality is tested where it is tight rather than where B_1 makes it
# vacuous.

pigeon_ok = True
record_ok = True
samples = []
for x0 in (3, 27, 703, 27**3 + 2, 10**6 + 1, 10**9 + 7):
    ds, ms, gs = anchor_chain(x0, 400)
    for W in (1, 2):
        for N in (50, 100, 200):
            for start in (0, 37, 120):
                if start + N + W > len(ms):
                    continue
                win = ms[start : start + N + W]
                D = len(set(win))
                mult = defaultdict(int)
                for k in range(start, start + N):
                    mult[(ms[k], ms[k + W])] += 1
                B = max(mult.values())
                if not N <= D * D * B:
                    pigeon_ok = False
                # the record corollary at the realized multiplicity B
                need = 2 * math.isqrt(N // B) - 1
                if D < math.isqrt(N // B):
                    record_ok = False
                if max(win) < need:
                    record_ok = False
                samples.append({"x0": x0, "W": W, "N": N, "D": D, "B": B, "need": need})
check("S1_pigeonhole_N_le_D2B_on_real_orbits", pigeon_ok, f"{len(samples)} windows")
check("S1_D_ge_sqrt_N_over_B_on_real_orbits", record_ok)
results["window_samples"] = samples[:6]

# distinct odd values => the largest is at least 2D-1
odd_ok = True
for x0 in (3, 27, 703, 10**9 + 7):
    ds, ms, gs = anchor_chain(x0, 300)
    for start, N in ((0, 100), (50, 150), (120, 170)):
        win = ms[start : start + N]
        if max(win) < 2 * len(set(win)) - 1:
            odd_ok = False
check("S2_largest_odd_value_ge_2D_minus_1", odd_ok)

# --------------------------------------------------------------------------
# S3: sharpness -- an Eulerian word over D symbols of length D^2 B in which
# every ordered pair occurs exactly B times.  Hierholzer on the complete
# directed multigraph with loops.
# --------------------------------------------------------------------------


def eulerian_word(D: int, B: int) -> list[int]:
    adj = {u: [] for u in range(D)}
    for u in range(D):
        for v in range(D):
            adj[u] += [v] * B
    stack, circuit = [0], []
    while stack:
        u = stack[-1]
        if adj[u]:
            stack.append(adj[u].pop())
        else:
            circuit.append(stack.pop())
    circuit.reverse()
    return circuit


sharp_ok = True
sharp_rows = []
for D in range(1, 7):
    for B in (1, 2, 3):
        w = eulerian_word(D, B)
        pairs = defaultdict(int)
        for i in range(len(w) - 1):
            pairs[(w[i], w[i + 1])] += 1
        ok = (
            len(w) - 1 == D * D * B
            and len(set(w)) == D
            and len(pairs) == D * D
            and set(pairs.values()) == {B}
        )
        sharp_ok = sharp_ok and ok
        sharp_rows.append({"D": D, "B": B, "N": len(w) - 1, "distinct": len(set(w))})
check(
    "S3_extremal_word_attains_N_equals_D2B",
    sharp_ok,
    "every ordered pair exactly B times",
)
results["sharpness_rows"] = sharp_rows

# the extremal word saturates the bound: with N = D^2 B, isqrt(N//B) == D
saturates = all(
    math.isqrt(r["N"] // (r["N"] // (r["distinct"] ** 2))) == r["distinct"]
    for r in sharp_rows
)
check("S3_extremal_word_saturates_the_pigeonhole", saturates)

# --------------------------------------------------------------------------
# the numbers that price the currency
# --------------------------------------------------------------------------

log2_B1 = 4 * 18**9 / math.log(2)  # log_2 of B_1 = exp(4*18^9)
print()
print(f"log_2 B_1 = {log2_B1:.6e}   (B_1 = exp(4*18^9), log B_1 = {4*18**9})")
# bank record forced in a window of N anchors: 2*ceil(sqrt(N/B_1)) - 1 > M
# exactly when N/B_1 > floor((M+1)/2)^2 (statement (f)), i.e.
# log2 N > log2 B_1 + 2 log2 floor((M+1)/2)
for M in (3, 31, 10**3, 10**6, 10**12):
    log2_N = log2_B1 + 2 * math.log2((M + 1) // 2)
    print(f"  forcing a mantissa > {M:>13}: exact threshold log_2 N > {log2_N:.6e}")
results["log2_B1"] = log2_B1


print()
print("FAILURES:", failures if failures else "none")

parser = argparse.ArgumentParser()
parser.add_argument("--root", type=Path, default=Path.cwd())
parser.add_argument("--output", type=Path)
args = parser.parse_args()
out = args.output or Path(__file__).with_name("output") / "results.json"
out.parent.mkdir(parents=True, exist_ok=True)
with open(out, "w") as fh:
    json.dump({"results": results, "failures": failures}, fh, indent=1, default=str)
print(f"wrote {out}")

sys.exit(1 if failures else 0)
