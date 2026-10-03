#!/usr/bin/env python3
# evidence: entry historical 2026-07-31
"""Independent exact attacks on the frozen bare-spine composition card.

This is verifier code, not an import of the author's evidence.  The only
parsed datum is the public ``SPINE`` assignment in the pinned rigidity driver.
All decisions use integers or ``fractions.Fraction``.  In particular, the
three-million-step screen brackets log_2(3) by rational logarithm series and
never uses a floating-point value.
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)

SUBJECT_DATE = "2026-07-31T18:18:40Z"  # the subject's date; its text is retained under ../../assets/frozen_subject/
EXPECTED_L6 = [
    (41, 26), (125, 79), (190, 120), (209, 132), (274, 173),
    (293, 185), (358, 226), (377, 238), (442, 279), (526, 332),
    (610, 385), (675, 426),
]
EXPECTED_H = [284075, 474612, 665149, 855686]


def args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--artifact-root", type=Path, required=True)
    p.add_argument("--max-k", type=int, default=3_000_000)
    p.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2] / "output" / "l315_result.json")
    return p.parse_args()


def conductor(rung: tuple[int, int]) -> int:
    a, k = rung
    return abs((1 << a) - pow(3, k))


def data(rung: tuple[int, int]) -> tuple[int, int, int, int]:
    m = 1 << rung[0]
    d = conductor(rung)
    q, s = divmod(m, d)
    return m, d, q, s


def read(seed: int, rung: tuple[int, int]) -> int:
    m, d, _, _ = data(rung)
    return (d * (seed % m) % m) % d


def candidates(r: int, rung: tuple[int, int]) -> set[int]:
    m, d, q, s = data(rung)
    ell = q + (r < s)
    return {((r + t * d) * pow(d, -1, m)) % m for t in range(ell)}


def reconstruct(rs: tuple[int, ...], rungs: list[tuple[int, int]]) -> set[int]:
    cur = candidates(rs[0], rungs[0])
    below = 1 << rungs[0][0]
    for r, rung in zip(rs[1:], rungs[1:]):
        cur = {x for x in candidates(r, rung) if x % below in cur}
        below = 1 << rung[0]
    return cur


def translate_fiber(seed: int, rungs: list[tuple[int, int]]) -> set[int]:
    lo, hi = -10**9, 10**9
    for rung in rungs:
        m, d, q, s = data(rung)
        x = d * (seed % m) % m
        r, i = x % d, x // d
        ell = q + (r < s)
        lo, hi = max(lo, -i), min(hi, ell - 1 - i)
    top = 1 << rungs[-1][0]
    return {(seed + delta) % top for delta in range(lo, hi + 1)}


def load_spine(root: Path) -> list[tuple[int, int]]:
    p = root / (
        "math/spine_potential/L315_reaching_one_iff_kills/leads/"
        "keyhole_ladder_rigidity/evidence/main.py"
    )
    tree = ast.parse(p.read_text())
    for node in tree.body:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(t, ast.Name) and t.id == "SPINE" for t in targets):
                return [tuple(row) for row in ast.literal_eval(node.value)]
    raise AssertionError("SPINE assignment absent")


def exhaustive_fibers(rungs: list[tuple[int, int]]) -> dict[str, object]:
    top = 1 << rungs[-1][0]
    groups: dict[tuple[int, ...], set[int]] = defaultdict(set)
    for seed in range(top):
        groups[tuple(read(seed, r) for r in rungs)].add(seed)
    mismatches = nonruns = oversize = 0
    hist: Counter[int] = Counter()
    cap = min(data(r)[2] + 1 for r in rungs)
    for rs, members in groups.items():
        recovered = reconstruct(rs, rungs)
        if recovered != members:
            mismatches += 1
        anchor = next(iter(members))
        if translate_fiber(anchor, rungs) != members:
            nonruns += 1
        oversize += len(members) > cap
        hist[len(members)] += 1
    assert not mismatches and not nonruns and not oversize
    return {
        "residues": top, "reading_groups": len(groups),
        "mismatches": mismatches, "non_translate_runs": nonruns,
        "oversize": oversize, "cap": cap, "histogram": dict(sorted(hist.items())),
    }


def fresh_ladders() -> list[list[tuple[int, int]]]:
    choices: dict[int, list[tuple[int, int]]] = {}
    for a in (4, 8, 12):
        choices[a] = [
            (a, k) for k in range(1, 2 * a)
            if 1 < abs((1 << a) - pow(3, k)) < (1 << a)
        ]
    out: list[list[tuple[int, int]]] = []
    for x in choices[4]:
        for y in choices[8]:
            for z in choices[12]:
                ladder = [x, y, z]
                if all(data(ladder[i])[2] + data(ladder[i + 1])[2] < (1 << ladder[i][0])
                       for i in range(2)):
                    out.append(ladder)
                    if len(out) == 4:
                        return out
    raise AssertionError("four small LC ladders not found")


def find_lc_counterprobe() -> dict[str, object]:
    """Find a real reduction collision once the maximal LC bound is removed."""
    for a1 in range(2, 9):
        for a2 in range(a1 + 1, 11):
            lows = [(a1, k) for k in range(1, 2 * a1 + 1)
                    if 1 < abs((1 << a1) - pow(3, k)) < (1 << a1)]
            ups = [(a2, k) for k in range(1, 2 * a2 + 1)
                   if 1 < abs((1 << a2) - pow(3, k)) < (1 << a2)]
            for low in lows:
                for up in ups:
                    if data(low)[2] + data(up)[2] < (1 << a1):
                        continue
                    buckets: dict[tuple[int, int], list[int]] = defaultdict(list)
                    for seed in range(1 << a2):
                        buckets[(read(seed, up), seed % (1 << a1))].append(seed)
                    hit = next((v for v in buckets.values() if len(v) > 1), None)
                    if hit:
                        x, y = hit[:2]
                        rs = (read(x, low), read(x, up))
                        assert rs == (read(y, low), read(y, up))
                        return {
                            "lower": low, "upper": up,
                            "Q_sum": data(low)[2] + data(up)[2],
                            "lower_modulus": 1 << a1,
                            "colliding_top_seeds": [x, y], "readings": rs,
                        }
    raise AssertionError("no non-LC reduction collision found in bounded search")


def orbit(seed: int) -> tuple[list[int], int, int, list[int]]:
    seen: dict[int, int] = {}
    bits: list[int] = []
    states: list[int] = []
    x = seed
    for _ in range(100):
        if x in seen:
            return bits, seen[x], len(bits) - seen[x], states
        seen[x] = len(bits)
        states.append(x)
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    raise AssertionError("small signed orbit did not repeat")


def orbit_vector() -> dict[int, dict[str, object]]:
    out = {}
    for seed in range(-6, 0):
        bits, pre, period, states = orbit(seed)
        word = bits[pre:pre + period]
        out[seed] = {
            "states": states, "preperiod": pre, "period_word": "".join(map(str, word)),
            "H1": all(word), "DIV*": pow(3, sum(word)) > (1 << period),
        }
    expected = [(True, True), (False, True)] + [(True, True)] * 4
    assert [(out[s]["H1"], out[s]["DIV*"]) for s in range(-6, 0)] == expected
    return out


def ln_one_minus_inverse(b: int, terms: int) -> tuple[F, F]:
    """Bracket -log(1-1/b) by its positive power series."""
    lo = sum((F(1, k * pow(b, k)) for k in range(1, terms + 1)), F(0))
    tail = F(b, (b - 1) * (terms + 1) * pow(b, terms + 1))
    return lo, lo + tail


def ln_atanh(x: F, terms: int = 100) -> tuple[F, F]:
    assert x > 1
    z = (x - 1) / (x + 1)
    lo = 2 * sum((z ** (2 * n + 1) / (2 * n + 1) for n in range(terms)), F(0))
    tail = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return lo, lo + tail


def quotient_interval(a: tuple[F, F], b: tuple[F, F]) -> tuple[F, F]:
    return a[0] / b[1], a[1] / b[0]


def ceil_f(x: F) -> int:
    return -((-x.numerator) // x.denominator)


def scaled_bounds(x: tuple[F, F], scale: int) -> tuple[int, int]:
    return (x[0] * scale).numerator // (x[0] * scale).denominator, ceil_f(x[1] * scale)


def normalize(lo: F, hi: F) -> tuple[F, F, int]:
    e = 0
    while lo * (1 << e) < 1:
        e += 1
    while lo * (1 << e) >= 2:
        e -= 1
    a, b = lo * (1 << e), hi * (1 << e)
    assert 1 <= a < b < 2
    return a, b, e


def rational_screen(max_k: int) -> dict[str, object]:
    """Certified band and H-window scan, structurally unlike shift-and-square."""
    ln2 = ln_one_minus_inverse(2, 420)
    ln43 = ln_one_minus_inverse(4, 220)
    ratio = quotient_interval(ln43, ln2)
    alpha = (F(2) - ratio[1], F(2) - ratio[0])
    assert alpha[1] - alpha[0] < F(1, 1 << 400)

    band_rho = (F(8, 7), F(7, 6))
    h_rho = (F(7 * (1 << 19) - 1, 6 * (1 << 19)), F(7, 6))
    band_f = (quotient_interval(ln_atanh(band_rho[0]), ln2),
              quotient_interval(ln_atanh(band_rho[1]), ln2))
    h_f = (quotient_interval(ln_atanh(h_rho[0]), ln2), band_f[1])

    bits = 300
    scale = 1 << bits
    alo = (alpha[0] * scale).numerator // (alpha[0] * scale).denominator
    ahi = ceil_f(alpha[1] * scale)

    def endpoint_ints(ep: tuple[tuple[F, F], tuple[F, F]]) -> tuple[int, int, int, int]:
        lo_i = scaled_bounds(ep[0], scale)
        hi_i = scaled_bounds(ep[1], scale)
        return lo_i[0], lo_i[1], hi_i[0], hi_i[1]

    band_e = endpoint_ints(band_f)
    h_e = endpoint_ints(h_f)
    band_hits: list[tuple[int, int]] = []
    h_candidates: list[int] = []
    ambiguous_band = ambiguous_h = 0

    def classify(k: int, ep: tuple[int, int, int, int]) -> tuple[str, int | None]:
        kl, ku = k * alo, k * ahi
        ql, qh = kl // scale, ku // scale
        if ql != qh:
            return "ambiguous", None
        fl, fu = kl - ql * scale, ku - ql * scale
        low_floor, low_ceil, hi_floor, hi_ceil = ep
        if fu <= low_floor or fl > hi_ceil:
            return "outside", ql
        if fl > low_ceil and fu <= hi_floor:
            return "inside", ql
        return "ambiguous", ql

    for k in range(1, max_k + 1):
        bc, ba = classify(k, band_e)
        if bc == "inside":
            band_hits.append((ba, k))
        elif bc == "ambiguous":
            ambiguous_band += 1
            p3 = pow(3, k)
            a = p3.bit_length() - 1
            m = 1 << a
            if 8 * m < 7 * p3 and 6 * p3 <= 7 * m:
                band_hits.append((a, k))

        hc, _ = classify(k, h_e)
        if hc != "outside":
            if hc == "ambiguous":
                ambiguous_h += 1
            h_candidates.append(k)

    exact_h = []
    exact_rows = []
    for k in h_candidates:
        p3 = pow(3, k)
        a = p3.bit_length() - 1
        s = 7 * (1 << a) - 6 * p3
        if a >= 19 and 0 < s < (1 << (a - 19)):
            exact_h.append(k)
            exact_rows.append({"K": k, "A": a, "S_bits": s.bit_length()})
    if max_k == 3_000_000:
        assert exact_h == EXPECTED_H

    greedy: list[tuple[int, int]] = []
    for rung in band_hits:
        if not greedy:
            if rung[0] >= 4:
                greedy.append(rung)
        elif rung[0] >= greedy[-1][0] + 3:
            greedy.append(rung)
    assert max_k < 426 or greedy[:12] == EXPECTED_L6
    for k in exact_h:
        idx = next(i for i, row in enumerate(greedy) if row[1] == k)
        assert idx and greedy[idx - 1][1] == k - 12
        assert greedy[idx][0] - greedy[idx - 1][0] == 19

    # Independently certify every clause of window (H), with Fractions only.
    lo, hi = h_rho
    blo, bhi = band_rho
    assert lo > blo and hi <= bhi
    rlo, rhi = lo * F(1 << 19, pow(3, 12)), hi * F(1 << 19, pow(3, 12))
    assert 1 < rlo < rhi < 2 and rlo > blo and rhi <= bhi
    interior = []
    for j in range(1, 12):
        a, b, _ = normalize(lo / pow(3, j), hi / pow(3, j))
        if not (b <= blo or a > bhi):
            interior.append(j)
    assert not interior
    return {
        "method": "positive rational log series; 300-bit fixed point with certified endpoints",
        "alpha_width_lt_2^-400": True,
        "max_k": max_k, "band_hits": len(band_hits),
        "ambiguous_band_cases_exactly_decided": ambiguous_band,
        "H_screen_candidates_exactly_confirmed": len(h_candidates),
        "ambiguous_H_cases": ambiguous_h, "H_exact": exact_rows,
        "greedy_prefix": greedy[:12], "window_interior_hits": interior,
    }


def boundary_witnesses() -> dict[str, object]:
    r1, r2 = (41, 26), (125, 79)
    seeds = (321295702321, 321295702319)
    shared = read(seeds[0], r1)
    assert read(seeds[1], r1) == shared
    sizes = {s: len(translate_fiber(s, [r1, r2])) for s in seeds}
    assert list(sizes.values()) == [5, 2]
    m1, d1, _, _ = data(r1)
    m2, d2, _, s2 = data(r2)
    z0 = shared * pow(d1, -1, m1) % m1
    c = d2 * z0 % m1
    # Multiplication by odd d2 sends the lifts of z0 bijectively to the grid
    # c + n*m1 in [0,m2).  Count its intersection with [0,S') symbolically;
    # enumerating 2^(125-41) lifts would itself be an audit bug.
    keeper_lift_count = 0 if c >= s2 else (s2 - 1 - c) // m1 + 1
    assert bool(keeper_lift_count) == (c < s2)
    keeper = c * pow(d2, -1, m2) % m2
    assert len(translate_fiber(keeper, [r1, r2])) == 7
    assert keeper == 34265571280700536290052764619540748591

    return {"junction_sizes": sizes, "c": c, "S_prime": s2, "keeper": keeper,
            "keeper_lift_count": keeper_lift_count}


def theorem6_both_continuations() -> dict[str, object]:
    """Attack Theorem 6 at every realized k=3,...,Q' in one spread junction."""
    r1, r2, r3 = (41, 26), (125, 79), (190, 120)
    m2 = 1 << r2[0]
    m3, d3, q3, _ = data(r3)
    assert d3 >= m2 and q3 == 6

    found: dict[int, int] = {}
    for seed in range(20_000):
        k = len(translate_fiber(seed, [r1, r2]))
        if 3 <= k <= 6 and k not in found:
            found[k] = seed
        if len(found) == 4:
            break
    assert sorted(found) == [3, 4, 5, 6]
    m3, d3, q3, s3 = data(r3)
    table = {}
    for k, seed in sorted(found.items()):
        fiber = sorted(translate_fiber(seed, [r1, r2]))
        z = fiber[0]
        c3 = d3 * z % m2
        # The block i=0 is realized because c3<m2<=d3 and keeps k.
        keep_xhat = c3
        keep = keep_xhat * pow(d3, -1, m3) % m3
        # Independently solve the grid congruence for the first point in
        # block i=Q'-1.  Moving this target to Q'-2 is a planted mutation:
        # at k=3 that block can keep rather than drop.
        target = (q3 - 1) * d3
        u = (target - c3 + m2 - 1) // m2
        xhat = c3 + u * m2
        assert target <= xhat < q3 * d3
        drop = xhat * pow(d3, -1, m3) % m3
        keep_size = len(translate_fiber(keep, [r1, r2, r3]))
        drop_size = len(translate_fiber(drop, [r1, r2, r3]))
        assert keep_size == k and drop_size < k
        assert keep % m2 == z and drop % m2 == z
        table[k] = {
            "base": seed, "E_J": fiber, "left_endpoint": z,
            "keeper": keep, "dropper": drop,
            "lift_blocks": [0, q3 - 1], "sizes": [keep_size, drop_size],
        }
    return {
        "junction": [r2, r3], "spread": f"2^{r2[0]} <= D{r3}",
        "Q_prime": q3, "tested_sizes": sorted(table), "witnesses": table,
    }


def grid_count_below(c: int, step: int, stop: int, total: int) -> int:
    """Count c+n*step < stop for 0<=n<total, with a fail-loud domain."""
    assert 0 <= c < step and step > 0 and stop >= 0 and total > 0
    if c >= stop:
        return 0
    return min(total, (stop - 1 - c) // step + 1)


def k2_extension_summary(
    current_rungs: list[tuple[int, int]], left: int, upper: tuple[int, int]
) -> dict[str, object]:
    """Classify every next reading from the two-point fiber {left,left+1}.

    This is a symbolic modular-inverse route, not cross-rung lift filtering.
    The lifts of ``left`` have canonical numerators ``c+n*M_J``.  Adding one
    to the seed adds D' to that numerator.  Hence a reading keeps both points
    exactly below ``M'-D'``; at or above that threshold the canonical wrap
    separates them.  Each keeper reading consumes two compatible top residues,
    while every remaining compatible residue is a distinct singleton reading.
    """
    lower_m = 1 << current_rungs[-1][0]
    current_readings = tuple(read(left, rung) for rung in current_rungs)
    current = reconstruct(current_readings, current_rungs)
    assert current == {left % lower_m, (left + 1) % lower_m}
    m_top, d_top, q_top, s_top = data(upper)
    assert m_top % lower_m == 0
    grid_size = m_top // lower_m
    c = d_top * (left % lower_m) % lower_m
    threshold = m_top - d_top
    keeper_readings = grid_count_below(c, lower_m, threshold, grid_size)
    singleton_readings = 2 * (grid_size - keeper_readings)
    inv = pow(d_top, -1, m_top)

    witnesses: dict[str, object] = {}
    if keeper_readings:
        xhat = c
        seed = xhat * inv % m_top
        readings = current_readings + (read(seed, upper),)
        fiber = reconstruct(readings, current_rungs + [upper])
        assert seed % lower_m == left % lower_m and len(fiber) == 2
        witnesses["keeper"] = {"grid_index": 0, "seed": seed,
                                 "reading": readings[-1], "fiber": sorted(fiber)}
    if keeper_readings < grid_size:
        n = keeper_readings
        xhat = c + n * lower_m
        assert threshold <= xhat < m_top
        seed = xhat * inv % m_top
        readings = current_readings + (read(seed, upper),)
        fiber = reconstruct(readings, current_rungs + [upper])
        assert seed % lower_m == left % lower_m and len(fiber) == 1
        witnesses["dropper"] = {"grid_index": n, "seed": seed,
                                  "reading": readings[-1], "fiber": sorted(fiber)}

    return {
        "current_rungs": current_rungs, "upper": upper,
        "current_readings": current_readings, "E_J": sorted(current),
        "Q_prime": q_top, "S_prime": s_top, "left_endpoint": left,
        "c": c, "grid_size": grid_size, "wrap_threshold_M_minus_D": threshold,
        "keeper_readings": keeper_readings,
        "singleton_readings": singleton_readings, "witnesses": witnesses,
    }


def brute_k2_census(
    current_rungs: list[tuple[int, int]], readings: tuple[int, ...],
    upper: tuple[int, int]
) -> dict[str, object]:
    """Exhaust every compatible top residue for small moduli only."""
    current = reconstruct(readings, current_rungs)
    assert len(current) == 2
    lower_m = 1 << current_rungs[-1][0]
    m_top = 1 << upper[0]
    assert m_top <= 64
    groups: dict[int, list[int]] = defaultdict(list)
    for seed in range(m_top):
        if seed % lower_m in current:
            groups[read(seed, upper)].append(seed)
    histogram = Counter(map(len, groups.values()))
    assert set(histogram) <= {1, 2}
    return {
        "extensions": len(groups), "fiber_size_histogram": dict(sorted(histogram.items())),
        "groups": {r: seeds for r, seeds in sorted(groups.items())},
    }


def k2_dropper_census() -> dict[str, object]:
    """Close the lossy k=2 gap and attack the global stopping consequence."""
    low, lossy = (3, 1), (6, 4)
    assert data(lossy)[1] >= (1 << low[0]) and data(lossy)[2] == 3
    lossy_rows = []
    for reading in range(3):
        pair = candidates(reading, low)
        assert len(pair) == 2
        left = min(pair)
        row = k2_extension_summary([low], left, lossy)
        brute = brute_k2_census([low], (reading,), lossy)
        assert brute["fiber_size_histogram"] == {
            1: row["singleton_readings"], 2: row["keeper_readings"]
        }
        row["brute_census"] = brute
        lossy_rows.append(row)

    # A live k=2 fiber on the card's greedy L(6), decided without enumerating
    # the 2^(190-125) lifts.  Direct RF is used only for the two witness fibers.
    r1, r2, r3 = (41, 26), (125, 79), (190, 120)
    l6_left = 321295702319
    l6 = k2_extension_summary([r1, r2], l6_left, r3)
    assert 0 < l6["keeper_readings"] < l6["grid_size"]

    # Decisive boundary counterexample.  The tight cofinal ladder is
    # (3,1),(4,3),(A,1) for A>=5.  Reading r1=1 has E1={5,6}; R1's own
    # c<S' test fails, so every valid next reading is already a singleton.
    tight_upper = (4, 3)
    tight_pair = candidates(1, low)
    assert tight_pair == {5, 6}
    tight = k2_extension_summary([low], 5, tight_upper)
    tight_brute = brute_k2_census([low], (1,), tight_upper)
    assert tight["c"] == 7 and tight["S_prime"] == 5
    assert tight["keeper_readings"] == 0 and tight["singleton_readings"] == 4
    assert tight_brute["fiber_size_histogram"] == {1: 4}
    finite_prefix = [low, tight_upper] + [(a, 1) for a in range(5, 21)]
    assert all(1 < conductor(r) < (1 << r[0]) for r in finite_prefix)
    assert all(data(finite_prefix[i])[2] + data(finite_prefix[i + 1])[2]
               < (1 << finite_prefix[i][0]) for i in range(len(finite_prefix) - 1))
    tight["brute_census"] = tight_brute
    tight["cofinal_extension"] = "(3,1),(4,3),(A,1) for every A>=5"
    tight["tail_proof"] = "for A>=5: D=2^A-3, Q=1, S=3; admissible, LC, cofinal"
    tight["all_extensions_singleton"] = True
    tight["consequence"] = (
        "the nonsingleton prefix r1=1 determines final fiber size 1"
    )
    return {
        "criterion": "keeper iff c+n*2^A < 2^A'-D'; wrap gives singleton",
        "lossy_small_exhaustive": lossy_rows, "lossy_L6_symbolic": l6,
        "tight_boundary_counterexample": tight,
    }


def main() -> int:
    ns = args()
    root = ns.artifact_root.resolve()
    spine = [r for r in load_spine(root) if conductor(r) > 1]
    prefix = [r for r in spine if r[0] <= 19]
    exhaustive = exhaustive_fibers(prefix)
    small = [{"ladder": ladder, "result": exhaustive_fibers(ladder)} for ladder in fresh_ladders()]
    lc_probe = find_lc_counterprobe()
    support = [{"rung": r, "r0": read(0, r), "r_minus1": read(-1, r), "S": data(r)[3]}
               for r in spine]
    assert all(row["r0"] == 0 and row["r_minus1"] == row["S"] != 0 for row in support)
    vector = orbit_vector()
    l6_prefix = EXPECTED_L6
    zeros = reconstruct(tuple(read(0, r) for r in l6_prefix), l6_prefix)
    negs = reconstruct(tuple(read(-1, r) for r in l6_prefix), l6_prefix)
    top = 1 << l6_prefix[-1][0]
    neg_signed = sorted(x - top if x > top // 2 else x for x in negs)
    assert sorted(zeros) == list(range(7)) and neg_signed == list(range(-6, 0))
    screen = rational_screen(ns.max_k)
    boundary = boundary_witnesses()
    theorem6 = theorem6_both_continuations()
    k2 = k2_dropper_census()
    result = {
        "subject_date": SUBJECT_DATE, "arithmetic": "exact integers and Fraction; no float",
        "transport_exhaustive": exhaustive, "small_LC_ladders": small,
        "non_LC_counterprobe": lc_probe, "support_separation": support,
        "negative_orbit_vector": vector, "L6_exact_fibers": {
            "zero": sorted(zeros), "S": neg_signed,
        }, "rational_screen": screen, "boundary": boundary,
        "theorem6_both_continuations": theorem6,
        "k2_dropper_census": k2,
        "status": "PASS",
        "failing_inputs": {
            "filter": "invert the cross-rung membership test",
            "support": "force r(-1)=0",
            "screen": "delete any exact H hit or perturb either band endpoint",
            "boundary": "replace c<S' by c<=S' or alter a keeper size",
            "theorem6_both_continuations": "move the constructed dropper from block Q'-1 to Q'-2",
            "k2_dropper_census": "shift the canonical-wrap threshold by one lower modulus",
        },
    }
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(f"L315 INDEPENDENT HARNESS: PASS")
    print(f"transport: {exhaustive['residues']} residues, {exhaustive['reading_groups']} fibers")
    print(f"non-LC reduction collision: {lc_probe}")
    print(f"H violations through K={ns.max_k}: {[r['K'] for r in screen['H_exact']]}")
    print(f"boundary: c={boundary['c']} < S'={boundary['S_prime']}; keeper={boundary['keeper']}")
    print(f"Theorem 6 continuation sizes tested: {theorem6['tested_sizes']}")
    tight = k2["tight_boundary_counterexample"]
    print("REFUTATION: " + tight["consequence"] + " on " + tight["cofinal_extension"])
    print(f"artifact: {ns.output.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
