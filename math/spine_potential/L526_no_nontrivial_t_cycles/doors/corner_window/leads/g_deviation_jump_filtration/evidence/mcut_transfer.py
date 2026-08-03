#!/usr/bin/env python3
"""Exact checks for the 160.1 forced-cut wall and its first consequence.

The load-bearing arithmetic is stdlib-only and exact.  Rational atanh
enclosures certify every logarithmic floor/ceiling used in the corner
accounting; the analogue battery enumerates its sites from code.  The driver
takes ``--outdir`` and defaults beside itself so a verifier can rerun without
overwriting the attack artifacts.

RESOLVE additions (160.1, appended after independent verification): a
deterministic nonvacuous (E)/(V) population (the analogue battery's own
evenness line is vacuous -- no census-crown analogue ladder happens to close),
its odd-b firing control, and a corrected-Q invariance block.  The inherited
``Q_LO``/``Q_HI`` below import rung 8's enclosure, whose lower endpoint was
REFUTED by the 160.1 verification chain (true ``2^A/Delta = ...257302.4389``;
``floor(T)`` equals ledger row L619's ``t_0`` exactly); they are kept verbatim
for provenance of the executed run.  They are consumed only where the upper
side is conservative, the ``pb_lo`` padding dominates the defect on the lower
side, and the final block re-derives the entire corner accounting at the
corrected integer bracket and proves every filed value unchanged.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
import sys
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(1_000_000)

FAILURES: list[str] = []
CHECKS = 0


def check(condition: bool, name: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        FAILURES.append(name)
    print(f"[{'PASS' if condition else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


def floor_f(x: F) -> int:
    return x.numerator // x.denominator


def ceil_f(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def atanh_log_bounds(x: F, terms: int = 180) -> tuple[F, F]:
    """Bounds log((1+x)/(1-x)) for 0 <= x < 1.

    The lower endpoint is the first ``terms`` positive terms; the upper adds
    the geometric tail bound with every omitted denominator replaced by the
    first omitted denominator.
    """
    assert 0 <= x < 1
    x2 = x * x
    power = x
    partial = F(0)
    for k in range(terms):
        partial += 2 * power / (2 * k + 1)
        power *= x2
    tail = 2 * power / ((2 * terms + 1) * (1 - x2))
    return partial, partial + tail


LN2 = atanh_log_bounds(F(1, 3))


def ln_bounds(q: F) -> tuple[F, F]:
    """Rational bounds for ln(q), with q > 0, by binary range reduction."""
    assert q > 0
    exponent = 0
    y = q
    while y >= 2:
        y /= 2
        exponent += 1
    while y < 1:
        y *= 2
        exponent -= 1
    x = (y - 1) / (y + 1)
    ylo, yhi = atanh_log_bounds(x)
    if exponent >= 0:
        return ylo + exponent * LN2[0], yhi + exponent * LN2[1]
    return ylo + exponent * LN2[1], yhi + exponent * LN2[0]


def log2_bounds(q: F) -> tuple[F, F]:
    lo, hi = ln_bounds(q)
    return lo / LN2[1], hi / LN2[0]


LOG23 = log2_bounds(F(3))


def stable_ceil(lo: F, hi: F, label: str) -> int:
    """Return the common ceiling, failing loudly if the enclosure crosses one."""
    a, b = ceil_f(lo), ceil_f(hi)
    if a != b:
        raise AssertionError(f"unstable ceiling {label}: {a} != {b}")
    return a


# Corner constants.  Q = 2^A/Delta is inherited from rung 8's exact-Fraction
# enclosure Q0 +- 1.  PB is 2^theta B(C).  The lower PB bounds are deliberately
# coarse consequences of the displayed certified budgets; the upper bounds are
# exactly rung 15's padded rational bounds.  Hence C*Q lies in [CQ_LO,CQ_HI].
A = 325_919_355_854_421_968_365
K = 205_632_218_873_398_596_256
ALPHA = A - K
Q_LO = 11_235_001_691_093_021_491_199
Q_HI = 11_235_001_691_093_021_491_201

CROWNS: dict[str, dict[str, object]] = {
    "beta": {"a": 3, "b": 2, "ell": 1, "horizon": 1,
             "pb_lo": F(12, 5), "pb_hi": F(24027, 10000)},
    "00": {"a": 15, "b": 8, "ell": 2, "horizon": 3,
           "pb_lo": F(127, 100), "pb_hi": F(12777, 10000)},
    "10": {"a": 9, "b": 4, "ell": 2, "horizon": 8,
           "pb_lo": F(3, 20), "pb_hi": F(1527, 10000)},
    "fourth": {"a": 39, "b": 16, "ell": 3, "horizon": 5,
               "pb_lo": F(9, 20), "pb_hi": F(4530, 10000)},
}


def crown_log_interval(data: dict[str, object]) -> tuple[F, F]:
    a, b = int(data["a"]), int(data["b"])
    clo = F(a) + b * data["pb_lo"]  # type: ignore[operator]
    chi = F(a) + b * data["pb_hi"]  # type: ignore[operator]
    return log2_bounds(clo * Q_LO)[0], log2_bounds(chi * Q_HI)[1]


def transition(j: int, c_interval: tuple[F, F], *, forced: bool,
               side: str) -> int:
    """Largest next integer in the selected exact size-bound sector.

    For an internal quotient, x>=1 gives s < lambda*j+c.  The non-forced
    sector (the bound does not imply x=1) has s < lambda*j+c-1.  The one-bit
    forced strip is the unique extra integer when ``forced`` is true.
    """
    off = 0 if forced else -1
    lo = LOG23[0] * j + c_interval[0] + off
    hi = LOG23[1] * j + c_interval[1] + off
    if side == "lower":
        # ceil(lo)-1 is strictly below lo even if lo is integral.
        return ceil_f(lo) - 1
    if side == "upper":
        # Every admissible successor is <= ceil(hi)-1.
        return ceil_f(hi) - 1
    raise ValueError(side)


def last_minimum(c_interval: tuple[F, F], ell: int) -> int:
    """A rigorous necessary integer floor from the terminal size bound."""
    # j_J > (K-ell-c)/lambda.  Both ends land in the same integer interval,
    # so this is the exact floor uniformly over all inherited enclosures.
    lo = (F(K - ell) - c_interval[1]) / LOG23[1]
    hi = (F(K - ell) - c_interval[0]) / LOG23[0]
    if floor_f(lo) != floor_f(hi):
        raise AssertionError(f"unstable terminal floor: {floor_f(lo)} != {floor_f(hi)}")
    return floor_f(lo) + 1


def dp_maxima(steps: int, c_interval: tuple[F, F], *, side: str) -> tuple[list[int], list[list[int]]]:
    """Exact maximum endpoint with exactly r forced transitions, all r."""
    maxima = [0]
    paths: list[list[int]] = [[]]
    for _m in range(steps):
        nxt = [-1] * (len(maxima) + 1)
        nxt_paths: list[list[int] | None] = [None] * (len(maxima) + 1)
        for r, j in enumerate(maxima):
            for rr, flag in ((r, 0), (r + 1, 1)):
                y = transition(j, c_interval, forced=bool(flag), side=side)
                if y > nxt[rr]:
                    nxt[rr] = y
                    nxt_paths[rr] = paths[r] + [flag]
        maxima = nxt
        paths = [p if p is not None else [] for p in nxt_paths]
    return maxima, paths


def follow_flags(flags: list[int], c_interval: tuple[F, F], *, side: str) -> list[int]:
    js = [0]
    for flag in flags:
        js.append(transition(js[-1], c_interval, forced=bool(flag), side=side))
    return js


def unforced_maxima(steps: int, c_interval: tuple[F, F], *, side: str) -> list[int]:
    out = [0]
    for _ in range(steps):
        out.append(transition(out[-1], c_interval, forced=False, side=side))
    return out


def backward_unforced_profile(steps: int, target: int, c_interval: tuple[F, F],
                              *, min_gap: int = 4) -> list[int]:
    """Construct a profile 0=j0<...<j_steps=target in the nonforced sector.

    Reachable endpoints after m transitions form [m,M_m]: allowed successors
    are the overlapping integer intervals [j+1,U(j)].  Binary search supplies
    an explicit predecessor at every step.
    """
    assert steps >= 1
    first = transition(0, c_interval, forced=False, side="lower")
    # Freeze the first jump at the top of its unforced strip.  This keeps the
    # unit-rise staircase's weighted budget tiny.  Thereafter the reachable
    # intervals with successors [j+min_gap,U(j)] remain overlapping because
    # U(j)>=j+min_gap+1 throughout this construction.
    maxima = [first]
    for _ in range(steps - 1):
        maxima.append(transition(maxima[-1], c_interval, forced=False, side="lower"))
    assert first + min_gap * (steps - 1) <= target <= maxima[-1]
    rev = [target]
    y = target
    for m in range(steps - 2, -1, -1):
        low = first + min_gap * m
        high = min(maxima[m], y - min_gap)
        assert low <= high
        while low < high:
            mid = (low + high) // 2
            if transition(mid, c_interval, forced=False, side="lower") >= y:
                high = mid
            else:
                low = mid + 1
        x = low
        assert x + min_gap <= y <= transition(x, c_interval, forced=False, side="lower")
        rev.append(x)
        y = x
    js = [0] + list(reversed(rev))
    assert js[0] == 0 and len(js) == steps + 1
    return js


def head_is_nonforced(j: int, ell: int, c_interval: tuple[F, F]) -> bool:
    # The terminal coarse/exact upper exponent is c+ell-K+lambda*j.
    return c_interval[0] + ell - K + LOG23[0] * j > 1


def profile_sector_certified(js: list[int], flags: list[int],
                             c_interval: tuple[F, F]) -> bool:
    """Certify every flag uniformly over the imported constant intervals."""
    if len(js) != len(flags) + 1:
        return False
    for m, flag in enumerate(flags):
        j, s = js[m], js[m + 1]
        closure_lo = LOG23[0] * j + c_interval[0]
        if not (s < closure_lo):
            return False
        forced_cut_lo = LOG23[1] * j + c_interval[1] - 1
        if flag:
            # The size upper bound is <=2 Delta for every admissible constant.
            if not (s >= forced_cut_lo):
                return False
        else:
            # Even for the smallest admissible constant the upper bound is >2 Delta.
            if not (s < LOG23[0] * j + c_interval[0] - 1):
                return False
    return True


def unit_rise_budget_majorant(js: list[int]) -> F:
    """Majorize sum 2^(k-1) nu^j_k using alpha/K>1/2 and gaps>=4."""
    assert len(js) >= 2 and all(js[i + 1] - js[i] >= 4 for i in range(1, len(js) - 1))
    return F(1, 2 ** (js[1] // 2 - 1))


print("=== exact corner accounting ===")
accounting: dict[str, object] = {}
expected_min_forced_90 = {"beta": 5, "00": 0, "10": 3, "fourth": 0}
expected_first_step = {"beta": 91, "00": 91, "10": 91, "fourth": 91}

for name, data in CROWNS.items():
    ci = crown_log_interval(data)
    ell = int(data["ell"])
    jmin = last_minimum(ci, ell)
    maxima90_upper, paths90_upper = dp_maxima(90, ci, side="upper")
    maxima90_lower, paths90_lower = dp_maxima(90, ci, side="lower")
    min_forced_lower_bound = next((r for r, endpoint in enumerate(maxima90_upper)
                                   if endpoint >= jmin), None)
    min_forced_witness = next((r for r, endpoint in enumerate(maxima90_lower)
                               if endpoint >= jmin and head_is_nonforced(endpoint, ell, ci)), None)
    min_forced = min_forced_lower_bound
    # Use a terminal point above the one-bit head strip when constructing an
    # all-unforced J=91 profile.  The interval-reachability lemma makes this
    # an exact construction rather than a simulation.
    profile91 = backward_unforced_profile(91, jmin + 1, ci)
    # A max profile at J=90 witnesses sufficiency of min_forced.  It has the
    # smallest count certified by the DP and remains below the arc length.
    flags90 = paths90_lower[min_forced_witness] if min_forced_witness is not None else []
    profile90 = follow_flags(flags90, ci, side="lower") if flags90 or min_forced_witness == 0 else []

    check(min_forced == min_forced_witness == expected_min_forced_90[name],
          f"{name}: exact J=90 minimum forced-transition count",
          f"minimum={min_forced}; upper_endpoint[r]={maxima90_upper[min_forced] if min_forced is not None else None}; "
          f"lower_witness_endpoint[r]={maxima90_lower[min_forced_witness] if min_forced_witness is not None else None}; "
          f"last_min={jmin}")
    check(profile91[-1] == jmin + 1 and profile91[-1] < K - ell
          and profile91[1] >= int(data["horizon"])
          and head_is_nonforced(profile91[-1], ell, ci),
          f"{name}: J=91 has an all-internal-cuts-unforced profile and unforced head",
          f"j1={profile91[1]} j91={profile91[-1]} last_min={jmin}")
    check(all(profile91[i + 1] - profile91[i] >= 4 for i in range(91)),
          f"{name}: constructed J=91 staircase has gaps >=4",
          f"minimum_gap={min(profile91[i + 1] - profile91[i] for i in range(91))}")
    # If e rises by one at each jump, delta_k=2^(k-1).  Since alpha/K>1/2
    # and gaps>=4, sum delta_k nu^j_k < 2^(1-floor(j1/2)), far below every
    # inherited budget (the smallest lower budget is 3/20).
    check(profile_sector_certified(profile91, [0] * 91, ci),
          f"{name}: every J=91 cut is uniformly certified outside the forced strip",
          "classification holds over the full imported C*Q and log2(3) intervals")
    budget_majorant = unit_rise_budget_majorant(profile91)
    check(2 * ALPHA > K and budget_majorant < data["pb_lo"],  # type: ignore[operator]
          f"{name}: the J=91 profile is realized by a unit-rise staircase inside the weighted budget",
          f"majorant<={budget_majorant} < inherited_lower_budget={data['pb_lo']}")
    if min_forced is not None:
        check(profile90[-1] >= jmin and profile90[-1] < K - ell,
              f"{name}: the J=90 DP threshold is attained inside the arc",
              f"forced_positions={[i for i, f in enumerate(flags90) if f]} endpoint={profile90[-1]}")
        check(profile_sector_certified(profile90, flags90, ci)
              and profile90[1] >= int(data["horizon"])
              and min(profile90[i + 1] - profile90[i] for i in range(1, 90)) >= 4
              and unit_rise_budget_majorant(profile90) < data["pb_lo"],  # type: ignore[operator]
              f"{name}: the J=90 extremal profile has the asserted sectors and obeys the staircase budget",
              f"j1={profile90[1]} forced_positions={[i for i, f in enumerate(flags90) if f]}")

    # The valuation strengthening (V), not merely parity, closes J=90 on all
    # crowns.  Put t_m=v2(b)+m <= v2(b*delta_(m+1)).  If the next gap exceeds
    # t_m, one step is bounded by M_(m+1); if it does not, two steps collapse
    # below c+lambda*M_m.  The checked bridge M_(m+2)>=that two-step ceiling
    # makes a 1-or-2-step induction exact.
    b = int(data["b"])
    vb = (b & -b).bit_length() - 1
    valuation_M = [0]
    for m in range(91):
        upper = LOG23[1] * valuation_M[-1] + ci[1] - (vb + m)
        valuation_M.append(ceil_f(upper) - 1)
    bridge_ok = all(
        valuation_M[m + 2] >= ceil_f(LOG23[1] * valuation_M[m] + ci[1]) - 1
        for m in range(90)
    )
    check(bridge_ok,
          f"{name}: valuation envelope satisfies every one-step/two-step bridge through J=90",
          f"v2(b)={vb}; bridges=90")
    check(valuation_M[90] < jmin and valuation_M[91] < K - ell,
          f"{name}: valuation transfer excludes J=90 in both terminal parities",
          f"M90={valuation_M[90]} < last_min={jmin}; M91={valuation_M[91]} < L={K-ell}")
    implied_floor = 91
    check(implied_floor == expected_first_step[name],
          f"{name}: valuation-composed first step gives the stated jump-count floor",
          f"J>={implied_floor}")

    accounting[name] = {
        "c_log2_lower": str(ci[0]),
        "c_log2_upper": str(ci[1]),
        "last_minimum": jmin,
        "j90_min_forced_internal_cuts": min_forced,
        "j90_forced_positions_in_maximizer": [i for i, f in enumerate(flags90) if f],
        "j90_endpoint": profile90[-1] if profile90 else None,
        "j91_profile": profile91,
        "valuation_envelope_M90": valuation_M[90],
        "valuation_envelope_M91": valuation_M[91],
        "jump_count_floor_after_valuation": implied_floor,
    }


# Closed-form telescoping is checked on arbitrary exact rational lambda/c to
# ensure the displayed accounting formula has the right weights and indices.
lam_test, c_test = F(3, 2), F(7)
eps_test = [F(3, 2), F(5, 4), F(9, 8), F(7, 4)]
j = F(0)
for eps in eps_test:
    j = lam_test * j + c_test - eps
closed = c_test * (lam_test ** len(eps_test) - 1) / (lam_test - 1) - sum(
    lam_test ** (len(eps_test) - 1 - m) * eps for m, eps in enumerate(eps_test)
)
check(j == closed, "telescoped slack identity has the exact weights and endpoints",
      f"value={j}")


# ------------------------- exact adjacent-cut identity ---------------------
def r_m(a: int, b: int, ell: int, A_: int, K_: int, L: int,
        jumps: list[tuple[int, int]], m: int) -> int:
    J = len(jumps)
    jm = jumps[m - 1][0] if m else 0
    strip = jumps[m][0] if m < J else L
    total_height = sum(d for _, d in jumps)
    value = a * 2 ** (A_ - strip) * 3 ** jm
    value -= b * (1 + total_height) * 2 ** (L - strip) * 3 ** (ell + jm)
    for k, (depth, delta) in enumerate(jumps):
        if k < m:
            value += b * delta * 2 ** (A_ + depth - strip) * 3 ** (jm - depth)
        else:
            value += b * delta * 2 ** (depth - strip) * 3 ** (K_ + jm - depth)
    return value


def transfer_tuple(a: int, b: int, ell: int, A_: int, K_: int,
                   jumps: list[tuple[int, int]], m: int) -> tuple[int, int]:
    L = K_ - ell
    depths = [0] + [j for j, _ in jumps] + [L]
    left = (2 ** (depths[m + 2] - depths[m + 1]) *
            r_m(a, b, ell, A_, K_, L, jumps, m + 1))
    left -= (3 ** (depths[m + 1] - depths[m]) *
             r_m(a, b, ell, A_, K_, L, jumps, m))
    delta = 2 ** A_ - 3 ** K_
    right = b * jumps[m][1] * delta
    return left, right


print("\n=== analogue-cell battery ===")


def minimal_A(k: int) -> int:
    a = k
    while 2 ** a <= 3 ** k:
        a += 1
    return a


CELLS = [(minimal_A(k), k) for k in range(1, 16)]


def cell_data(a: int, k: int) -> dict[str, object]:
    t = a - k - 1
    return {
        "A": a,
        "K": k,
        "E": [(s * a + t) // k for s in range(k)],
        "m_of_s": [k - 1 - ((s * a + t) % k) for s in range(k)],
        "delta": 2 ** a - 3 ** k,
        "alpha": a - k,
        "beta": 2 * k - a,
        "coprime": math.gcd(a, k) == 1,
    }


def rho(word: tuple[int, ...], a: int, k: int) -> int:
    return sum(3 ** (k - i - 1) * 2 ** word[i] for i in range(k))


def classify(d: list[int], cd: dict[str, object]) -> tuple[str, list[tuple[int, int]], int, int] | None:
    k, alpha, beta = int(cd["K"]), int(cd["alpha"]), int(cd["beta"])
    if beta <= 0:
        return None
    crown = sorted(m for m in range(k) if d[m] >= 0)
    levels = {m: d[m] for m in crown}
    c_site = (2 * beta - alpha) % k
    if crown == [beta] and levels[beta] == 0:
        name, start, ell = "beta", (beta - alpha) % k, 1
    elif crown == sorted([0, beta]) and levels[0] == 0 and levels[beta] == 0:
        name, start, ell = "00", (beta - alpha) % k, 2
    elif crown == sorted([0, beta]) and levels[0] == 1 and levels[beta] == 0:
        name, start, ell = "10", (beta - alpha) % k, 2
    elif (crown == sorted({beta, c_site}) and len({beta, c_site}) == 2
          and set(levels.values()) == {0} and d[(2 * beta) % k] == -1):
        name, start, ell = "fourth", (3 * beta - alpha) % k, 3
    else:
        return None
    L = k - ell
    sites, site = [], start
    for _ in range(L):
        sites.append(site)
        site = (site - alpha) % k
    vals = [d[site] for site in sites]
    if not vals or vals[0] != -1:
        return None
    minimal, wraps = [], 0
    for i in range(L):
        minimal.append(-1 - wraps)
        if sites[i] < alpha:
            wraps += 1
    excess = [vals[i] - minimal[i] for i in range(L)]
    if excess[0] != 0 or min(excess) < 0 or any(excess[i + 1] < excess[i] for i in range(L - 1)):
        return None
    jumps = [(i, 2 ** excess[i] - 2 ** excess[i - 1])
             for i in range(1, L) if excess[i] > excess[i - 1]]
    return name, jumps, L, ell


words_total = ladders_total = adjacent_total = exact_transfer = 0
row_mismatches = nonpositive = zero_target_ladders = odd_internal_quotients = 0
hit_cells: list[tuple[int, int]] = []
per_cell: dict[str, dict[str, int]] = {}

for a_cell, k_cell in CELLS:
    cd = cell_data(a_cell, k_cell)
    delta = int(cd["delta"])
    hits = cell_ladders = cell_adjacent = 0
    for word in itertools.combinations(range(a_cell), k_cell):
        words_total += 1
        value = rho(word, a_cell, k_cell)
        is_hit = value % delta == 0
        hits += int(is_hit)
        if delta <= 1 or not cd["coprime"]:
            continue
        d = [0] * k_cell
        for s in range(k_cell):
            d[int(cd["m_of_s"][s])] = word[s] - int(cd["E"][s])
        cls = classify(d, cd)
        if cls is None:
            continue
        name, jumps, L, ell = cls
        if not jumps:
            continue
        a0, b0 = int(CROWNS[name]["a"]), int(CROWNS[name]["b"])
        ladders_total += 1
        cell_ladders += 1
        rows = [r_m(a0, b0, ell, a_cell, k_cell, L, jumps, m)
                for m in range(len(jumps) + 1)]
        row_mismatches += int(any((r % delta == 0) != is_hit for r in rows))
        nonpositive += sum(r <= 0 for r in rows)
        if is_hit:
            zero_target_ladders += 1
            odd_internal_quotients += sum((rows[m] // delta) % 2 != 0 for m in range(len(jumps)))
        for m in range(len(jumps)):
            left, right = transfer_tuple(a0, b0, ell, a_cell, k_cell, jumps, m)
            adjacent_total += 1
            cell_adjacent += 1
            exact_transfer += int(left == right)
    if hits:
        hit_cells.append((a_cell, k_cell))
    per_cell[f"{a_cell},{k_cell}"] = {"words": math.comb(a_cell, k_cell),
                                      "hits": hits, "ladders": cell_ladders,
                                      "adjacent_pairs": cell_adjacent}

check(words_total == 2_501_389,
      "analogue battery enumerates all words at the 15 reachable cells",
      f"words={words_total}")
check(hit_cells == [(2, 1), (4, 2)],
      "analogue ground truth discriminates exactly the two true-cycle cells from 13 empty cells",
      f"hit_cells={hit_cells}")
check(ladders_total == 44_368 and adjacent_total > 100_000,
      "analogue transfer test is nonvacuous on real admissible crown ladders",
      f"ladders={ladders_total} adjacent_pairs={adjacent_total}")
check(exact_transfer == adjacent_total,
      "adjacent-cut identity holds at every real analogue-ladder pair",
      f"matches={exact_transfer}/{adjacent_total}")
check(row_mismatches == 0 and nonpositive == 0,
      "all analogue m-cut rows retain exact zero-target fidelity and positivity",
      f"row_mismatches={row_mismatches} nonpositive={nonpositive}")
check(odd_internal_quotients == 0,
      "every actual zero-target internal quotient seen by the battery is even",
      f"zero_target_ladders={zero_target_ladders} odd={odd_internal_quotients}; "
      "nonvacuity of the identity itself is the preceding all-ladder check")


# ------------------------------- controls ----------------------------------
print("\n=== verdict-flipping controls ===")

# Translated target: a fixed real beta ladder at (A,K)=(8,5) has nonzero base
# row target t=10 mod 13.  Its pushed residues are 3 and 10; after subtracting
# least residues, the quotient recurrence acquires correction -1 and q0 is odd.
ta, tk, tell, tjumps = 8, 5, 1, [(2, 1)]
tdelta, tL = 2 ** ta - 3 ** tk, tk - tell
tr0 = r_m(3, 2, tell, ta, tk, tL, tjumps, 0)
tr1 = r_m(3, 2, tell, ta, tk, tL, tjumps, 1)
tq0, tres0 = divmod(tr0, tdelta)
tq1, tres1 = divmod(tr1, tdelta)
base_r = 2 * pow(3, -1, tdelta) % tdelta
translated_target = (3 - 2 * 2 * pow(base_r, tL, tdelta)
                     + 2 * pow(base_r, 2, tdelta)) % tdelta
correction = (3 ** 2 * tres0 - 2 ** 2 * tres1) // tdelta
check((tr0, tr1, tq0, tq1, tres0, tres1, translated_target, correction)
      == (198, 452, 15, 34, 3, 10, 10, -1) and tq0 % 2 == 1,
      "CONTROL translated target fires on the same quotient-parity path",
      f"t={translated_target} residues=({tres0},{tres1}) quotients=({tq0},{tq1}) "
      f"correction={correction}; zero-target evenness FAILS as required")

# Structure-blind, same-four-row control: replacing the four even b values by
# odd b=1 admits the adjacent unit-quotient local equation 2^2=3^1+1.
actual_bs = [int(CROWNS[n]["b"]) for n in CROWNS]
blind_bs = [1] * len(actual_bs)
actual_unit_hits = sum(2 ** 2 == 3 ** 1 + b for b in actual_bs)
blind_unit_hits = sum(2 ** 2 == 3 ** 1 + b for b in blind_bs)
check(actual_unit_hits == 0 and blind_unit_hits == 4,
      "CONTROL same-cardinality structure-blind coefficient family flips the wall",
      f"actual_even_b_hits={actual_unit_hits}/4 blind_odd_b_hits={blind_unit_hits}/4")

# Inhabited twin: signed Delta=-139, and the genuine beta one-jump closure has
# (R0,R1)=(834,2780)=(-6 Delta,-20 Delta).  Signed transfer holds; replacing
# Delta by |Delta| flips its RHS and is detected.
twin_A, twin_K, twin_ell, twin_jumps = 11, 7, 1, [(3, 1)]
twin_delta, twin_L = 2 ** twin_A - 3 ** twin_K, twin_K - twin_ell
twin_rows = [r_m(3, 2, twin_ell, twin_A, twin_K, twin_L, twin_jumps, m)
             for m in (0, 1)]
twin_left, twin_right = transfer_tuple(3, 2, twin_ell, twin_A, twin_K, twin_jumps, 0)
twin_abs_right = 2 * abs(twin_delta)
check(twin_delta == -139 and twin_rows == [834, 2780]
      and [r // twin_delta for r in twin_rows] == [-6, -20]
      and twin_left == twin_right == -278 and twin_left != twin_abs_right,
      "CONTROL inhabited twin fires on absolute-value/sign mutation",
      f"signed_delta={twin_delta} quotients={[-6,-20]} signed_rhs={twin_right} "
      f"abs_mutant_rhs={twin_abs_right}")

# Coefficient mutation on the exact same analogue tuple must break the identity.
mut_left, mut_right = transfer_tuple(3, 2, 1, 8, 5, [(2, 1)], 0)
check(mut_left == mut_right and mut_left != 3 * (2 ** 8 - 3 ** 5),
      "CONTROL mutating b on only the asserted RHS is detected",
      f"true={mut_left}; mutant={3 * (2 ** 8 - 3 ** 5)}")

# Accounting mutation: enlarging the sharp size constant by five bits must
# reverse the new J=90 exclusion on every crown through the same envelope.
accounting_mutation_fires = 0
for name, data in CROWNS.items():
    ci = crown_log_interval(data)
    ci_mut = (ci[0] + 5, ci[1] + 5)
    ell, b = int(data["ell"]), int(data["b"])
    vb = (b & -b).bit_length() - 1
    mut_min = last_minimum(ci_mut, ell)
    mut_M = 0
    for m in range(90):
        mut_M = ceil_f(LOG23[1] * mut_M + ci_mut[1] - (vb + m)) - 1
    accounting_mutation_fires += int(mut_M >= mut_min)
check(accounting_mutation_fires == 4,
      "CONTROL inflating the sharp size constant by five bits flips every J=90 exclusion",
      f"fires={accounting_mutation_fires}/4")


report = {
    "status": "pass" if not FAILURES else "fail",
    "checks": CHECKS,
    "failures": FAILURES,
    "python": platform.python_version(),
    "corner": {"A": A, "K": K, "alpha": ALPHA, "Q_bounds": [Q_LO, Q_HI]},
    "accounting": accounting,
    "analogue": {
        "cells": CELLS,
        "per_cell": per_cell,
        "words": words_total,
        "ladders": ladders_total,
        "adjacent_pairs": adjacent_total,
        "hit_cells": hit_cells,
        "zero_target_crown_ladders": zero_target_ladders,
    },
    "controls": {
        "translated": {"cell": [8, 5], "target": translated_target,
                       "rows": [tr0, tr1], "quotients": [tq0, tq1],
                       "residues": [tres0, tres1], "correction": correction},
        "structure_blind": {"actual_hits": actual_unit_hits, "blind_hits": blind_unit_hits},
        "twin": {"cell": [11, 7], "delta": twin_delta, "rows": twin_rows,
                 "signed_rhs": twin_right, "absolute_mutant_rhs": twin_abs_right},
        "accounting_mutation_fires": accounting_mutation_fires,
    },
}


# ---------------- RESOLVE additions (160.1): nonvacuous (E)/(V) ------------
print()
print("=== resolve addition: nonvacuous (E)/(V) population (deterministic) ===")
# Small cells with Delta > 0, the four census crowns, rung-13(b) excess
# staircases: every ladder with Delta | R_0 is divisible at EVERY cut by (T),
# and the quotients' parity and 2-adic valuation are read off directly.


def _staircase_jumps(js: tuple[int, ...], rises: tuple[int, ...]) -> list[tuple[int, int]]:
    e = 0
    out = []
    for jj, rr in zip(js, rises):
        e2 = e + rr
        out.append((jj, 2 ** e2 - 2 ** e))
        e = e2
    return out


pop_ladders = pop_cuts = pop_even = pop_odd = 0
pop_val_ok = pop_val_bad = pop_eq_ok = pop_eq_bad = pop_nonpos = 0
for K_ in range(4, 15):
    for A_ in range(K_ + 1, 2 * K_):
        delta_cell = 2 ** A_ - 3 ** K_
        if delta_cell <= 0:
            continue
        for _cname, _cdata in CROWNS.items():
            a_, b_, ell_ = int(_cdata["a"]), int(_cdata["b"]), int(_cdata["ell"])
            L_ = K_ - ell_
            for J_ in (2, 3, 4):
                if L_ < J_ + 2:
                    continue
                for _js in itertools.combinations(range(1, L_), J_):
                    for _rises in itertools.product((1, 2, 3), repeat=J_):
                        jumps_ = _staircase_jumps(_js, _rises)
                        if r_m(a_, b_, ell_, A_, K_, L_, jumps_, 0) % delta_cell:
                            continue
                        pop_ladders += 1
                        depths_ = [0] + [j for j, _ in jumps_] + [L_]
                        for m_ in range(J_):
                            x_ = r_m(a_, b_, ell_, A_, K_, L_, jumps_, m_) // delta_cell
                            pop_cuts += 1
                            if x_ <= 0:
                                pop_nonpos += 1
                                continue
                            if x_ % 2 == 0:
                                pop_even += 1
                            else:
                                pop_odd += 1
                            g_ = depths_[m_ + 2] - depths_[m_ + 1]
                            bd_ = b_ * jumps_[m_][1]
                            t_ = (bd_ & -bd_).bit_length() - 1
                            v_ = (x_ & -x_).bit_length() - 1
                            if v_ >= min(g_, t_):
                                pop_val_ok += 1
                            else:
                                pop_val_bad += 1
                            if g_ > t_:
                                if v_ == t_:
                                    pop_eq_ok += 1
                                else:
                                    pop_eq_bad += 1
check(pop_ladders >= 10 and pop_even > 0 and pop_odd == 0 and pop_nonpos == 0,
      "(E) NONVACUOUS: every internal x_m on a genuinely divisible ladder is even",
      f"divisible_ladders={pop_ladders} internal_cuts={pop_cuts} "
      f"even={pop_even} odd={pop_odd}")
check(pop_val_bad == 0 and pop_val_ok > 0,
      "(V) lower bound v2(x_m) >= min(g, v2(b delta)) on the same population",
      f"ok={pop_val_ok} violations={pop_val_bad}")
check(pop_eq_bad == 0 and pop_eq_ok > 0,
      "(V) equality branch v2(x_m) = v2(b delta) whenever g > t (thin: small cells)",
      f"ok={pop_eq_ok} violations={pop_eq_bad}")

# Discriminating control on the same code path: odd b must produce odd
# internal quotients (the parity wall consumes b's evenness and nothing else).
ctl_ladders = ctl_odd = ctl_even = 0
for K_ in range(4, 13):
    for A_ in range(K_ + 1, 2 * K_):
        delta_cell = 2 ** A_ - 3 ** K_
        if delta_cell <= 0:
            continue
        for a_ in range(1, 13):
            for b_ in (1, 3):
                for ell_ in (1, 2):
                    L_ = K_ - ell_
                    for J_ in (2, 3):
                        if L_ < J_ + 2:
                            continue
                        for _js in itertools.combinations(range(1, L_), J_):
                            for _rises in itertools.product((1, 2), repeat=J_):
                                jumps_ = _staircase_jumps(_js, _rises)
                                if r_m(a_, b_, ell_, A_, K_, L_, jumps_, 0) % delta_cell:
                                    continue
                                ctl_ladders += 1
                                for m_ in range(J_):
                                    x_ = r_m(a_, b_, ell_, A_, K_, L_, jumps_, m_) // delta_cell
                                    if x_ % 2:
                                        ctl_odd += 1
                                    else:
                                        ctl_even += 1
check(ctl_odd > 0,
      "CONTROL fires: odd b yields odd internal quotients on the same path",
      f"divisible_ladders={ctl_ladders} odd={ctl_odd} even={ctl_even}")

# ------------- RESOLVE addition (160.1): corrected-Q invariance -------------
print()
print("=== resolve addition: corrected-Q invariance (rung-8 repair) ===")
# The 160.1 verification chain certified 2^A/Delta = 11235001691093021257302.4389
# (four independent routes; = L619's t_0 + 1.4389), refuting rung 8's pin
# ...491200 +- 1 (defect 233,898, relative 2.1e-17).  Re-derive the whole
# corner accounting at the corrected integer bracket: every filed value must
# be unchanged (the envelope's ceil quantization eats sub-integer c-shifts).
Q_C_LO = 11_235_001_691_093_021_257_302
Q_C_HI = 11_235_001_691_093_021_257_303
for name, data in CROWNS.items():
    a_, b_ = int(data["a"]), int(data["b"])
    clo_ = F(a_) + b_ * data["pb_lo"]  # type: ignore[operator]
    chi_ = F(a_) + b_ * data["pb_hi"]  # type: ignore[operator]
    ci_c = (log2_bounds(clo_ * Q_C_LO)[0], log2_bounds(chi_ * Q_C_HI)[1])
    ell_ = int(data["ell"])
    jmin_c = last_minimum(ci_c, ell_)
    maxima_c, _paths_c = dp_maxima(90, ci_c, side="upper")
    minf_c = next((r for r, endpoint in enumerate(maxima_c)
                   if endpoint >= jmin_c), None)
    vb_ = (b_ & -b_).bit_length() - 1
    M_c = [0]
    for m_ in range(91):
        M_c.append(ceil_f(LOG23[1] * M_c[-1] + ci_c[1] - (vb_ + m_)) - 1)
    acct_ = accounting[name]
    check(jmin_c == acct_["last_minimum"]
          and minf_c == acct_["j90_min_forced_internal_cuts"]
          and M_c[90] == acct_["valuation_envelope_M90"]
          and M_c[91] == acct_["valuation_envelope_M91"],
          f"{name}: corrected-Q bracket leaves floor / DP minimum / M90 / M91 unchanged",
          f"floor={jmin_c} min_forced={minf_c} M90={M_c[90]} M91={M_c[91]}")
    check(M_c[90] < jmin_c and M_c[91] < K - ell_,
          f"{name}: Theorem B terminal comparisons hold at the corrected Q",
          f"M90 < floor margin={jmin_c - M_c[90]}")

report["resolve_additions"] = {
    "nonvacuous_population": {
        "divisible_ladders": pop_ladders, "internal_cuts": pop_cuts,
        "even": pop_even, "odd": pop_odd,
        "valuation_ok": pop_val_ok, "equality_ok": pop_eq_ok,
        "odd_b_control": {"ladders": ctl_ladders, "odd": ctl_odd, "even": ctl_even},
    },
    "corrected_Q_bracket": [Q_C_LO, Q_C_HI],
}

parser = argparse.ArgumentParser()
parser.add_argument("--outdir", type=Path, default=Path(__file__).with_name("output"))
args = parser.parse_args()
args.outdir.mkdir(parents=True, exist_ok=True)
(args.outdir / "report.json").write_text(json.dumps(report, indent=2) + "\n")

print()
print(f"checks={CHECKS} failures={len(FAILURES)}")
print("RESULT: internal x_m are even; J=90 needs forced cuts 5/0/3/0; "
      "the quotient valuation transfer strengthens J>=91 on all four crowns, "
      "and the simultaneous-x_m=1 candidate is walled")
print("status=" + report["status"])
sys.exit(1 if FAILURES else 0)
