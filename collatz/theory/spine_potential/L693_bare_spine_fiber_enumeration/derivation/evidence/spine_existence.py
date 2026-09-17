#!/usr/bin/env python3
"""Exact certification for the bare-spine derivation.

Universal arguments live in ``../_index.md``.  This stdlib-only driver,
written from the definitions and sharing no code with the earlier probe
drivers, certifies:

* N1: the band-selected rung family L* is a cofinal admissible spine with
  Q_i == 6 at every rung, A strictly increasing with gaps >= 3, and (LC)
  holding at every consecutive pair -- all by exact integer comparisons;
* N1: the band test and the direct divmod computation of Q agree at every
  candidate K in the scanned range (two independent sides);
* N1: on L*, the reading-only lift filter equals the seed-side translate
  interval at every sampled seed and every prefix, the signed census is
  empty, and the two canonical fibers are exactly {0..6} and {-6..-1};
* N1': the Q-spectrum is realizable -- for every target Q0 in a scanned band
  the same construction produces rungs with Q == Q0;
* N2: the no-finite-stopping-oracle witness -- two seeds sharing every
  reading through a prefix whose fiber cardinalities differ at the next rung.

Exhaustive brute force is impossible on L* (its first rung already has
A = 41), so the reading-vs-seed agreement here is SAMPLED and labeled as
such; the exhaustive 2^19 agreement lives on the Stern--Brocot spine in the
earlier probe evidence, and the universal statement is proved in ../_index.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Sequence

sys.set_int_max_str_digits(0)

# Band endpoints are exact rationals: Q == Q0 iff  Q0*3^K <= (Q0+1)*2^A  and
# (Q0+2)*2^A < (Q0+1)*3^K.  No floating point appears anywhere in this file.
TARGET_Q = 6
MIN_A_GAP = 3
EXPECTED_SPINE_LENGTH = 12
EXPECTED_POSITIVE_FIBER = (0, 1, 2, 3, 4, 5, 6)
EXPECTED_NEGATIVE_FIBER = (-6, -5, -4, -3, -2, -1)
EXPECTED_Q_SPECTRUM = (1, 2, 3, 4, 5, 6, 7, 8, 12, 20, 50)

CHECKS: list[dict[str, object]] = []
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: object) -> None:
    status = "PASS" if condition else "FAIL"
    print(f"{status} {name}: {detail}")
    CHECKS.append({"name": name, "status": status, "detail": detail})
    if not condition:
        FAILURES.append(name)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--k-scan", type=int, default=4000)
    p.add_argument("--spectrum-scan", type=int, default=12000)
    p.add_argument("--samples", type=int, default=400)
    return p.parse_args()


# ---------------------------------------------------------------- band search

_POW3: list[int] = [1]


def pow3(k: int) -> int:
    """3**k, extended incrementally so a long scan stays linear."""
    while len(_POW3) <= k:
        _POW3.append(_POW3[-1] * 3)
    return _POW3[k]


def floor_log2_pow3(k: int) -> int:
    """A(K) = floor(K*log2(3)), by bit length -- exact, no floats."""
    return pow3(k).bit_length() - 1


def band_admits(k: int, q0: int) -> bool:
    """Exact band test: {K*log2 3} lies in ( log2(1+1/(q0+1)), log2(1+1/q0) ]."""
    a = floor_log2_pow3(k)
    lo = (q0 + 2) * (1 << a) < (q0 + 1) * pow3(k)
    hi = q0 * pow3(k) <= (q0 + 1) * (1 << a)
    return lo and hi


def direct_q(k: int) -> tuple[int, int, int, int]:
    """Independent side: build the rung and read Q, S off a real divmod."""
    a = floor_log2_pow3(k)
    m = 1 << a
    d = pow3(k) - m
    q, s = divmod(m, d)
    return a, d, q, s


def band_scan(k_scan: int, q0: int) -> list[int]:
    return [k for k in range(1, k_scan + 1) if band_admits(k, q0)]


# ------------------------------------------------------------ rung arithmetic

_RUNG_CACHE: dict[tuple[int, int], tuple[int, int, int, int]] = {}


def rung_data(rung: tuple[int, int]) -> tuple[int, int, int, int]:
    cached = _RUNG_CACHE.get(rung)
    if cached is not None:
        return cached
    a, k = rung
    m = 1 << a
    d = abs(m - 3**k)
    q, s = divmod(m, d)
    _RUNG_CACHE[rung] = (m, d, q, s)
    return m, d, q, s


def reading(seed: int, rung: tuple[int, int]) -> int:
    m, d, _, _ = rung_data(rung)
    return (d * (seed % m)) % m % d


def lift_count(r: int, rung: tuple[int, int]) -> int:
    _, d, q, s = rung_data(rung)
    if not 0 <= r < d:
        return 0
    return q + (1 if r < s else 0)


def filter_side(readings: Sequence[int], rungs: Sequence[tuple[int, int]]) -> set[int]:
    """Reading-only side: enumerate canonical numerators, keep compatible ones."""
    m0, d0, _, _ = rung_data(rungs[0])
    inv0 = pow(d0, -1, m0)
    current = {((readings[0] + t * d0) * inv0) % m0 for t in range(lift_count(readings[0], rungs[0]))}
    below = m0
    for r, rung in zip(readings[1:], rungs[1:]):
        m, d, _, _ = rung_data(rung)
        inv = pow(d, -1, m)
        current = {
            cand
            for t in range(lift_count(r, rung))
            for cand in [((r + t * d) * inv) % m]
            if cand % below in current
        }
        below = m
    return current


def translate_side(seed: int, rungs: Sequence[tuple[int, int]]) -> set[int]:
    """Seed-side: intersect the per-rung translate windows of Lemma 1."""
    lo, hi = -(1 << 64), 1 << 64
    for rung in rungs:
        m, d, q, s = rung_data(rung)
        canonical = (d * (seed % m)) % m
        r, index = canonical % d, canonical // d
        ell = q + (1 if r < s else 0)
        lo = max(lo, -index)
        hi = min(hi, ell - 1 - index)
    top = 1 << rungs[-1][0]
    return {(seed + delta) % top for delta in range(lo, hi + 1)}


def sample_seed(n: int, top: int) -> int:
    """Deterministic spread; no randomness, no seeding dependence."""
    return (
        (n + 1) * 0x2545F4914F6CDD1D
        + 0x9E3779B97F4A7C15 * (n * n + 1)
        + (n % 31) * (top // 31 + 1)
    ) % top


# --------------------------------------------------------------------- checks

def main() -> int:
    ns = parse_args()
    out = ns.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)

    # ---- N1a: band test vs direct divmod, over the whole scanned range.
    disagreements = []
    for k in range(1, ns.k_scan + 1):
        a, d, q, s = direct_q(k)
        if (q == TARGET_Q) != band_admits(k, TARGET_Q):
            disagreements.append(k)
    check(
        "band test equals direct divmod over the scanned range",
        not disagreements,
        {"k_scan": ns.k_scan, "disagreements": disagreements[:8]},
    )

    hex_k = band_scan(ns.k_scan, TARGET_Q)
    check(
        "band is nonempty and infinite-looking over the scan",
        len(hex_k) >= EXPECTED_SPINE_LENGTH,
        {"count": len(hex_k), "first": hex_k[:6], "last": hex_k[-3:]},
    )

    # ---- N1b: thin to A-gaps >= MIN_A_GAP and build L*.
    spine: list[tuple[int, int]] = []
    for k in hex_k:
        a = floor_log2_pow3(k)
        if not spine or a - spine[-1][0] >= MIN_A_GAP:
            spine.append((a, k))
        if len(spine) == EXPECTED_SPINE_LENGTH:
            break
    check("constructed spine length", len(spine) == EXPECTED_SPINE_LENGTH, len(spine))

    rows = []
    prev = None
    ok_q = ok_gap = ok_lc = ok_nondeg = True
    for rung in spine:
        m, d, q, s = rung_data(rung)
        ok_q &= q == TARGET_Q
        ok_nondeg &= 1 < d < m
        row = {"rung": list(rung), "D_bits": d.bit_length(), "Q": q, "S_bits": s.bit_length()}
        if prev is not None:
            pm, _, pq, _ = rung_data(prev)
            lhs = (pq + 1) + (q + 1) - 2
            row["A_gap"] = rung[0] - prev[0]
            row["LC_lhs_max"] = lhs
            row["LC_holds"] = lhs < pm
            ok_gap &= rung[0] - prev[0] >= MIN_A_GAP
            ok_lc &= lhs < pm
        rows.append(row)
        print(
            f"ROW Lstar rung=({rung[0]},{rung[1]}) D_bits={d.bit_length()} "
            f"Q={q} S_bits={s.bit_length()} max_lifts={q + 1}"
        )
        prev = rung
    check("every L* rung is nondegenerate (1 < D < 2^A)", ok_nondeg, {"rungs": len(spine)})
    check("every L* rung has Q == 6", ok_q, {"target": TARGET_Q})
    check("A strictly increasing with gap >= 3", ok_gap, {"min_gap": MIN_A_GAP})
    check("(LC) holds at every consecutive L* pair", ok_lc, {"pairs": len(spine) - 1})

    # ---- N1c: reading-only filter == seed-side translate interval (sampled).
    sampled = []
    for end in range(1, len(spine) + 1):
        prefix = spine[:end]
        top = 1 << prefix[-1][0]
        mismatch = 0
        biggest = 0
        for n in range(ns.samples):
            seed = sample_seed(n, top)
            rds = tuple(reading(seed, rung) for rung in prefix)
            left = filter_side(rds, prefix)
            right = translate_side(seed, prefix)
            mismatch += left != right
            biggest = max(biggest, len(left))
        sampled.append(
            {"through": list(prefix[-1]), "samples": ns.samples,
             "mismatch_count": mismatch, "max_fiber": biggest}
        )
        check(
            f"L* sampled reconstruction through {tuple(prefix[-1])}",
            mismatch == 0 and biggest <= TARGET_Q + 1,
            sampled[-1],
        )

    # ---- N1d: signed census and the two canonical fibers on L*.
    groups: dict[tuple[int, ...], list[int]] = {}
    for seed in range(-(TARGET_Q), TARGET_Q):
        groups.setdefault(tuple(reading(seed, rung) for rung in spine), []).append(seed)
    mixed = [v for v in groups.values() if min(v) < 0 <= max(v)]
    check("L* signed census is empty", not mixed, {"groups": sorted(groups.values()), "mixed": mixed})

    zero_key = tuple(reading(0, rung) for rung in spine)
    check("L* zero reading is all zeros", set(zero_key) == {0}, {"distinct": sorted(set(zero_key))})
    check(
        "L* r(-1) == S at every rung",
        all(reading(-1, rung) == rung_data(rung)[3] for rung in spine),
        {"rungs": len(spine)},
    )
    m1, d1, _, s1 = rung_data(spine[0])
    inv1 = pow(d1, -1, m1)
    zero_fiber = sorted(((0 + t * d1) * inv1) % m1 for t in range(lift_count(0, spine[0])))
    s_fiber = sorted(((s1 + t * d1) * inv1) % m1 for t in range(lift_count(s1, spine[0])))
    s_signed = tuple(sorted(v - m1 if v > m1 // 2 else v for v in s_fiber))
    check("L* first-rung zero fiber", tuple(zero_fiber) == EXPECTED_POSITIVE_FIBER, zero_fiber)
    check("L* first-rung S fiber (signed)", s_signed == EXPECTED_NEGATIVE_FIBER, list(s_signed))
    survive_pos = all(reading(n, rung) == 0 for n in range(7) for rung in spine)
    survive_neg = all(
        reading(-m, rung) == rung_data(rung)[3] for m in range(1, 7) for rung in spine
    )
    check("the seven nonnegative members survive every L* rung", survive_pos, {"members": 7})
    check("the six negative members survive every L* rung", survive_neg, {"members": 6})

    # ---- the spread condition 2^{A_J} <= D_{J+1} that N6 leans on.
    spread = [
        {"J": i + 1, "holds": (1 << spine[i][0]) <= rung_data(spine[i + 1])[1]}
        for i in range(len(spine) - 1)
    ]
    check(
        "spread condition 2^{A_J} <= D_{J+1} at every L* pair",
        all(row["holds"] for row in spread),
        {"pairs": len(spread)},
    )

    # ---- N7: 0 and 1 read alike at EVERY rung, so no spine coordinate is
    #      injective.  Checked on L*, on the tracked Stern--Brocot rungs, and
    #      on an unrelated sweep of (A,K) pairs.
    foreign = [
        (a, k)
        for k in range(1, 40)
        for a in range(1, 64)
        if 1 < abs((1 << a) - 3**k) < (1 << a)
    ]
    everywhere = spine + [(5, 3), (8, 5), (19, 12), (27, 17), (46, 29), (65, 41)] + foreign
    collide = all(reading(0, rung) == 0 == reading(1, rung) for rung in everywhere)
    check(
        "0 and 1 share the reading at every rung (no coordinate is injective)",
        collide,
        {"rungs_tested": len(everywhere), "foreign_rungs": len(foreign)},
    )
    tight_k = [k for k in range(1, ns.k_scan + 1) if band_admits(k, 1) and direct_q(k)[1] > 1]
    tight: list[tuple[int, int]] = []
    for k in tight_k:
        a = floor_log2_pow3(k)
        if not tight or a - tight[-1][0] >= MIN_A_GAP:
            tight.append((a, k))
        if len(tight) == 6:
            break
    m_t, d_t, q_t, s_t = rung_data(tight[0])
    inv_t = pow(d_t, -1, m_t)
    tight_zero = sorted(((0 + t * d_t) * inv_t) % m_t for t in range(lift_count(0, tight[0])))
    check(
        "the Q==1 tight spine exists and its zero fiber is exactly {0,1}",
        all(rung_data(r)[2] == 1 for r in tight) and tight_zero == [0, 1],
        {"tight_spine": [list(r) for r in tight], "zero_fiber": tight_zero},
    )

    # ---- N1': the Q spectrum is realizable at every scanned target.
    spectrum = []
    ok_spec = True
    for q0 in EXPECTED_Q_SPECTRUM:
        # D = 1 at K = 1 and K = 2 (3 - 2 and 9 - 8); those rungs are degenerate
        # and are excluded from the spine vocabulary, so the witness skips them.
        hits = [
            k
            for k in range(1, ns.spectrum_scan + 1)
            if band_admits(k, q0) and direct_q(k)[1] > 1
        ]
        witness = None
        if hits:
            a, d, q, s = direct_q(hits[0])
            witness = {"K": hits[0], "A": a, "Q": q}
            ok_spec &= q == q0 and 1 < d < (1 << a)
        else:
            ok_spec = False
        spectrum.append({"target_Q": q0, "hits_in_scan": len(hits), "witness": witness})
        print(f"ROW Q-spectrum target={q0} hits<={ns.spectrum_scan}: {len(hits)} witness={witness}")
    check("Q spectrum realizable at every scanned target", ok_spec, {"targets": list(EXPECTED_Q_SPECTRUM)})

    # ---- N2: no-finite-stopping witness on L*.
    #  Two seeds agreeing on every reading through a prefix, whose fibers have
    #  different cardinality one rung later.
    #  Members of one prefix fiber share every reading through that prefix by
    #  definition; so it suffices to find a prefix fiber whose members do not
    #  all keep the same fiber cardinality one rung deeper.
    witness = None
    for end in range(1, len(spine)):
        prefix, nxt = spine[:end], spine[: end + 1]
        top = 1 << nxt[-1][0]
        for n in range(4 * ns.samples):
            seed = sample_seed(n, top)
            members = sorted(translate_side(seed, prefix))
            if len(members) < 3:
                continue
            sizes: dict[int, int] = {}
            for member in members:
                deeper = tuple(reading(member, rung) for rung in nxt)
                sizes.setdefault(len(filter_side(deeper, nxt)), member)
            if len(sizes) >= 2:
                lo_size, hi_size = min(sizes), max(sizes)
                witness = {
                    "prefix_through": list(prefix[-1]),
                    "next_rung": list(nxt[-1]),
                    "shared_readings_depth": len(prefix),
                    "fiber_size_at_prefix": len(members),
                    "seed_keeping": sizes[hi_size],
                    "size_keeping": hi_size,
                    "seed_dropping": sizes[lo_size],
                    "size_dropping": lo_size,
                }
                break
        if witness:
            break
    check(
        "no-finite-stopping witness found on L*",
        witness is not None and witness["size_keeping"] > witness["size_dropping"],
        witness,
    )
    if witness:
        a, b = witness["seed_keeping"], witness["seed_dropping"]
        depth = witness["shared_readings_depth"]
        same = all(reading(a, rung) == reading(b, rung) for rung in spine[:depth])
        check("the two witness seeds share every reading through the prefix", same, {"depth": depth})

    result = {
        "scope": {
            "arithmetic": "exact Python integers; stdlib only; no floating point",
            "k_scan": ns.k_scan,
            "samples_per_prefix": ns.samples,
            "reconstruction_scope": "SAMPLED on L* (A_1 = 41 forbids exhaustion); "
            "the exhaustive 2^19 agreement is on the Stern--Brocot spine in the "
            "earlier probe evidence; the universal statement is proved in ../_index.md",
        },
        "hex_admissible_K": hex_k[:40],
        "spine": [list(r) for r in spine],
        "spine_rows": rows,
        "sampled_rows": sampled,
        "q_spectrum": spectrum,
        "stopping_witness": witness,
        "checks": CHECKS,
        "failure_count": len(FAILURES),
        "failures": FAILURES,
    }
    path = out / "certificate.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"artifact: {path}")
    if FAILURES:
        print(f"L-STAR CERTIFICATE: FAIL ({len(FAILURES)} checks)")
        return 1
    print(f"L-STAR CERTIFICATE: PASS ({len(CHECKS)} checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
