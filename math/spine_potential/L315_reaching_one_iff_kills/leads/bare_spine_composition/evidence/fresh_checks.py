#!/usr/bin/env python3
"""61.6 RESOLVE fresh exhaustions — heights, moduli, and probes no prior seat used.

Stdlib only, exact integers, no floating point. Sections:

1. THREE-WAY exhaustive agreement at A=19 on the imported Stern--Brocot prefix:
   reading-only reconstruction == direct exhaustive grouping == seed-side
   translate interval, for EVERY member of EVERY fiber (prior seats compared
   the third side on samples only).
2. Deep sampled prefixes through (149,94) with FRESH sampling constants and
   320 samples per prefix (prior: 160 with different constants).
3. Wide signed census over [-64, 64) at all eight imported rungs
   (prior window: [-6, 5)).
4. Universality probe: 20 deterministic fresh admissible (LC) ladders that are
   NOT the transport spine, each exhausted at its top height (<= 2^16) with the
   same three-way agreement (all prior exhaustion lived on one ladder).
5. L(6) band regeneration from the integer band test, extended to K <= 2000
   (prior scan: 1200); cross-check of the 12 recorded rungs; per-pair (LC),
   spread, and the S_{i+1} >= 2^{A_i} data column.
6. L(6) sampled reconstruction agreement, 500 fresh-constant samples per
   prefix (prior: 200).
7. N6 EDGE PROBE at the recorded witness junction (41,26)->(125,79), k = 7 =
   Q+1: exact keeper criterion c = D'z0 mod 2^{A_J} < S', keeper constructed
   and verified if it exists (decides the k = Q+1 edge the stated hypothesis
   leaves ambiguous).
8. Constructive Q-form N6 at the junction (125,79)->(190,120): for each
   realized depth-2 fiber size k in {3..6}, construct an explicit
   size-keeping and a size-dropping continuation and verify both.
9. Fresh Q-spectrum targets Q0 in {30, 100} (prior targets topped at 50 with
   different values).
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.set_int_max_str_digits(0)

CHECKS: list[dict[str, object]] = []
FAILURES: list[str] = []


def check(name: str, condition: bool, detail: object) -> None:
    status = "PASS" if condition else "FAIL"
    print(f"{status} {name}: {detail}")
    CHECKS.append({"name": name, "status": status, "detail": str(detail)})
    if not condition:
        FAILURES.append(name)


def default_root() -> Path:
    """The repository root, found from this file's own location so the
    canonical bare invocation `python3 evidence/main.py` runs with no
    arguments (the fleet battery's evidence-leg contract); called only
    when --root is not supplied, so relocated copies with explicit --root
    never walk."""
    p = Path(__file__).resolve().parent
    while p != p.parent:
        if (p / "math" / "lemmas.md").exists():
            return p
        p = p.parent
    raise AssertionError(f"repository root not found above {__file__}")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=None)
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--brute-height", type=int, default=19)
    p.add_argument("--deep-samples", type=int, default=320)
    p.add_argument("--census-halfwidth", type=int, default=64)
    p.add_argument("--fresh-ladders", type=int, default=20)
    p.add_argument("--k-scan", type=int, default=2000)
    p.add_argument("--l6-samples", type=int, default=500)
    p.add_argument("--hunt-cap", type=int, default=20000)
    p.add_argument("--quick", action="store_true")
    return p.parse_args()


# ---- coordinate primitives (this seat's own implementations) ----

def conductor(a: int, k: int) -> int:
    return abs((1 << a) - 3**k)


def rung_data(rung: tuple[int, int]) -> tuple[int, int, int, int]:
    a, k = rung
    m = 1 << a
    d = conductor(a, k)
    q, s = divmod(m, d)
    return m, d, q, s


def direct_read(seed: int, rung: tuple[int, int]) -> int:
    m, d, _, _ = rung_data(rung)
    return ((d * (seed % m)) % m) % d


def lift_count(reading: int, rung: tuple[int, int]) -> int:
    _, d, q, s = rung_data(rung)
    if not 0 <= reading < d:
        return 0
    return q + (1 if reading < s else 0)


def one_rung_candidates(reading: int, rung: tuple[int, int]) -> set[int]:
    m, d, _, _ = rung_data(rung)
    inverse = pow(d, -1, m)
    return {((reading + t * d) * inverse) % m for t in range(lift_count(reading, rung))}


def reconstruct(readings, rungs) -> set[int]:
    if len(readings) != len(rungs) or not rungs:
        return set()
    current = one_rung_candidates(readings[0], rungs[0])
    previous_modulus = 1 << rungs[0][0]
    for reading, rung in zip(readings[1:], rungs[1:]):
        current = {
            c for c in one_rung_candidates(reading, rung)
            if c % previous_modulus in current
        }
        previous_modulus = 1 << rung[0]
    return current


def interval_fiber(seed: int, rungs) -> set[int]:
    lo, hi = -(10**12), 10**12
    for rung in rungs:
        m, d, q, s = rung_data(rung)
        canonical = d * (seed % m) % m
        reading, index = canonical % d, canonical // d
        ell = q + (1 if reading < s else 0)
        lo = max(lo, -index)
        hi = min(hi, ell - 1 - index)
    top = 1 << rungs[-1][0]
    return {(seed + delta) % top for delta in range(lo, hi + 1)}


def orbit_tail(seed: int, limit: int = 200) -> tuple[list[int], int, int]:
    seen: dict[int, int] = {}
    bits: list[int] = []
    x = seed
    for _ in range(limit):
        if x in seen:
            return bits, seen[x], len(bits) - seen[x]
        seen[x] = len(bits)
        bit = x & 1
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit else x // 2
    raise RuntimeError(f"orbit did not repeat within {limit}: seed {seed}")


def h1_div_surrogate(seed: int) -> tuple[bool, bool]:
    bits, pre, period = orbit_tail(seed)
    tail = bits[pre: pre + period]
    return all(tail), 3 ** sum(tail) > 1 << period


def load_imported_spine(root: Path) -> tuple[list[tuple[int, int]], str]:
    source = root / (
        "math/spine_potential/L315_reaching_one_iff_kills/leads/"
        "keyhole_ladder_rigidity/evidence/main.py"
    )
    raw = source.read_bytes()
    tree = ast.parse(raw)
    for node in tree.body:
        if not isinstance(node, (ast.Assign, ast.AnnAssign)):
            continue
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        if any(isinstance(t, ast.Name) and t.id == "SPINE" for t in targets):
            rows = [tuple(row) for row in ast.literal_eval(node.value)]
            return rows, hashlib.sha256(raw).hexdigest()
    raise RuntimeError("SPINE assignment absent")


# ---- band machinery (this seat's own implementation of the (B) test) ----

def a_of_k(pow3: int) -> int:
    return pow3.bit_length() - 1


def banded(q0: int, k: int, pow3: int) -> bool:
    a = a_of_k(pow3)
    m = 1 << a
    return (q0 + 2) * m < (q0 + 1) * pow3 and q0 * pow3 <= (q0 + 1) * m


def banded_rungs(q0: int, k_max: int) -> list[tuple[int, int]]:
    rows = []
    pow3 = 3
    for k in range(1, k_max + 1):
        if banded(q0, k, pow3):
            rows.append((a_of_k(pow3), k))
        pow3 *= 3
    return rows


def thin_l6(rows: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for a, k in rows:
        if not out:
            if a >= 4:
                out.append((a, k))
        elif a >= out[-1][0] + 3:
            out.append((a, k))
    return out


# The 12 rungs the 61.6 CONVERGE evidence printed for its lossy spine
# (cross-check target; regenerated independently above).
EXPECTED_L6_PREFIX = [
    (41, 26), (125, 79), (190, 120), (209, 132), (274, 173), (293, 185),
    (358, 226), (377, 238), (442, 279), (526, 332), (610, 385), (675, 426),
]

# The N6 machine-witness seeds recorded by the 61.6 CONVERGE evidence.
WITNESS_KEEP_LABELED = 321295702321
WITNESS_DROP_LABELED = 321295702319


def fresh_sample(n: int, top: int) -> int:
    return ((n + 1) * 2862933555777941757 + 3037000493 + (n % 19) * (top - 3)) % top


def main() -> int:
    ns = parse_args()
    out = ns.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    root = (ns.root or default_root()).resolve()
    if ns.quick:
        brute_height = min(ns.brute_height, 8)
        deep_samples = min(ns.deep_samples, 12)
        census_halfwidth = min(ns.census_halfwidth, 16)
        fresh_ladders = min(ns.fresh_ladders, 4)
        k_scan = min(ns.k_scan, 300)
        l6_samples = min(ns.l6_samples, 20)
        hunt_cap = min(ns.hunt_cap, 500)
    else:
        brute_height = ns.brute_height
        deep_samples = ns.deep_samples
        census_halfwidth = ns.census_halfwidth
        fresh_ladders = ns.fresh_ladders
        k_scan = ns.k_scan
        l6_samples = ns.l6_samples
        hunt_cap = ns.hunt_cap

    imported, spine_sha = load_imported_spine(root)
    print(f"spine import sha256={spine_sha}")
    rungs = [r for r in imported if conductor(*r) > 1]

    # --- Section 1: three-way exhaustive at A=brute_height ---
    prefix = [r for r in rungs if r[0] <= brute_height]
    top = 1 << prefix[-1][0]
    groups: dict[tuple[int, ...], set[int]] = defaultdict(set)
    for seed in range(top):
        groups[tuple(direct_read(seed, r) for r in prefix)].add(seed)
    recon_mismatch = 0
    interval_mismatch = 0
    hist: Counter[int] = Counter()
    for readings, members in groups.items():
        if reconstruct(readings, prefix) != members:
            recon_mismatch += 1
        for member in members:
            if interval_fiber(member, prefix) != members:
                interval_mismatch += 1
        hist[len(members)] += 1
    total_members = sum(size * count for size, count in hist.items())
    check(
        f"three-way exhaustive at A={prefix[-1][0]}",
        recon_mismatch == 0 and interval_mismatch == 0 and total_members == top,
        {
            "residues": top,
            "readings": len(groups),
            "reconstruct_mismatches": recon_mismatch,
            "interval_mismatches": interval_mismatch,
            "histogram": dict(sorted(hist.items())),
            "partition_total": total_members,
        },
    )

    # --- Section 2: fresh-constant deep samples ---
    for end in range(3, len(rungs) + 1):
        pfx = rungs[:end]
        ptop = 1 << pfx[-1][0]
        mism = 0
        max_size = 0
        for n in range(deep_samples):
            seed = fresh_sample(n, ptop)
            readings = tuple(direct_read(seed, r) for r in pfx)
            rec = reconstruct(readings, pfx)
            ivl = interval_fiber(seed, pfx)
            mism += rec != ivl or seed % ptop not in rec
            max_size = max(max_size, len(rec))
        check(
            f"fresh deep samples through {pfx[-1]}",
            mism == 0 and max_size <= 7,
            {"samples": deep_samples, "mismatches": mism, "max_fiber": max_size},
        )

    # --- Section 3: wide signed census ---
    signed_groups: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for seed in range(-census_halfwidth, census_halfwidth):
        signed_groups[tuple(direct_read(seed, r) for r in rungs)].append(seed)
    mixed = [g for g in signed_groups.values() if min(g) < 0 <= max(g)]
    check(
        f"wide signed census [{-census_halfwidth},{census_halfwidth})",
        not mixed,
        {"groups": len(signed_groups), "mixed": mixed},
    )

    # --- Section 3b: full H1/DIV* vector on the negative fiber (fresh: all
    # six members, not just the recorded -6/-5 pair) ---
    vector = {seed: h1_div_surrogate(seed) for seed in range(-6, 0)}
    check(
        "negative-fiber H1/DIV* six-member vector",
        vector == {
            -6: (True, True), -5: (False, True), -4: (True, True),
            -3: (True, True), -2: (True, True), -1: (True, True),
        },
        {str(s): v for s, v in sorted(vector.items())},
    )

    # --- Section 4: fresh non-spine (LC) ladders, exhausted ---
    state = 0x9E3779B97F4A7C15
    def rnd(bound: int) -> int:
        nonlocal state
        state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (state >> 20) % bound

    built = 0
    attempts = 0
    ladder_rows = []
    while built < fresh_ladders and attempts < 4000:
        attempts += 1
        length = 3 + rnd(3)
        heights = sorted({4 + rnd(13) for _ in range(length)})
        if len(heights) < 3:
            continue
        ladder = []
        ok = True
        for a in heights:
            ks = [k for k in range(1, 2 * a) if 1 < conductor(a, k) < (1 << a)]
            if not ks:
                ok = False
                break
            ladder.append((a, ks[rnd(len(ks))]))
        if not ok:
            continue
        lc_ok = all(
            (rung_data(ladder[i])[2] + 1) + (rung_data(ladder[i + 1])[2] + 1) - 2
            < (1 << ladder[i][0])
            for i in range(len(ladder) - 1)
        )
        if not lc_ok:
            continue
        ltop = 1 << ladder[-1][0]
        lgroups: dict[tuple[int, ...], set[int]] = defaultdict(set)
        for seed in range(ltop):
            lgroups[tuple(direct_read(seed, r) for r in ladder)].add(seed)
        rm = im = 0
        bound = min(rung_data(r)[2] + 1 for r in ladder)
        worst = 0
        for readings, members in lgroups.items():
            if reconstruct(readings, ladder) != members:
                rm += 1
            worst = max(worst, len(members))
            for member in members:
                if interval_fiber(member, ladder) != members:
                    im += 1
                    break
        ladder_rows.append({
            "ladder": ladder, "residues": ltop, "readings": len(lgroups),
            "reconstruct_mismatches": rm, "interval_mismatches": im,
            "max_fiber": worst, "size_bound": bound,
        })
        print(f"ROW fresh-ladder {ladder} readings={len(lgroups)} rm={rm} im={im} max_fiber={worst} bound={bound}")
        if rm or im or worst > bound:
            check(f"fresh ladder {ladder}", False, ladder_rows[-1])
        built += 1
    check(
        "fresh non-spine ladders exhausted",
        built == fresh_ladders and all(
            row["reconstruct_mismatches"] == 0 and row["interval_mismatches"] == 0
            and row["max_fiber"] <= row["size_bound"] for row in ladder_rows
        ),
        {"built": built, "requested": fresh_ladders},
    )

    # --- Section 5: L(6) regeneration, extension, pair data ---
    all_banded = banded_rungs(6, k_scan)
    l6 = thin_l6(all_banded)
    min_rungs = 3 if ns.quick else len(EXPECTED_L6_PREFIX)
    overlap = min(len(l6), len(EXPECTED_L6_PREFIX))
    check(
        "L(6) regeneration matches the recorded prefix on the scanned overlap",
        overlap >= min_rungs and l6[:overlap] == EXPECTED_L6_PREFIX[:overlap],
        {"got": l6[:12], "scan_K": k_scan, "total_rungs": len(l6)},
    )
    q_ok = all(rung_data(r)[2] == 6 for r in l6)
    lc_ok = all(
        (rung_data(l6[i])[2] + 1) + (rung_data(l6[i + 1])[2] + 1) - 2 < (1 << l6[i][0])
        for i in range(len(l6) - 1)
    )
    spread_ok = all(
        rung_data(l6[i + 1])[1] >= (1 << l6[i][0]) for i in range(len(l6) - 1)
    )
    s_dominates = [rung_data(l6[i + 1])[3] >= (1 << l6[i][0]) for i in range(len(l6) - 1)]
    check(
        f"L(6) extended to K<={k_scan}: Q==6, (LC), spread at every pair",
        q_ok and lc_ok and spread_ok and len(l6) >= min_rungs,
        {"rungs": len(l6), "last": l6[-1]},
    )
    print(f"ROW L(6) S-dominance data (S_next >= 2^A_prev per pair): {s_dominates}")

    # --- Section 6: L(6) fresh sampled reconstruction ---
    l6_used = l6[: min(len(l6), 15)]
    for end in range(2, len(l6_used) + 1):
        pfx = l6_used[:end]
        ptop = 1 << pfx[-1][0]
        mism = 0
        worst = 0
        for n in range(l6_samples):
            seed = fresh_sample(n, ptop)
            readings = tuple(direct_read(seed, r) for r in pfx)
            rec = reconstruct(readings, pfx)
            ivl = interval_fiber(seed, pfx)
            mism += rec != ivl or seed % ptop not in rec
            worst = max(worst, len(rec))
        check(
            f"L(6) fresh samples through {pfx[-1]}",
            mism == 0 and worst <= 7,
            {"samples": l6_samples, "mismatches": mism, "max_fiber": worst},
        )

    # --- Section 7: N6 edge probe at (41,26)->(125,79), k = Q+1 = 7 ---
    r1, r2 = (41, 26), (125, 79)
    m1, d1, q1, s1 = rung_data(r1)
    m2, d2, q2, s2 = rung_data(r2)
    reading1 = direct_read(WITNESS_KEEP_LABELED, r1)
    check(
        "witness seeds share the depth-1 reading with ell=7",
        direct_read(WITNESS_DROP_LABELED, r1) == reading1
        and lift_count(reading1, r1) == 7 and reading1 < s1,
        {"reading": reading1, "S1": s1},
    )
    sizes = {
        seed: len(interval_fiber(seed, [r1, r2]))
        for seed in (WITNESS_KEEP_LABELED, WITNESS_DROP_LABELED)
    }
    check(
        "recorded witness continuation sizes are 5 and 2 (both DROPS from 7)",
        sizes[WITNESS_KEEP_LABELED] == 5 and sizes[WITNESS_DROP_LABELED] == 2,
        sizes,
    )
    z0 = (reading1 * pow(d1, -1, m1)) % m1
    check(
        "z0 is the left endpoint of the depth-1 fiber",
        (d1 * z0) % m1 == reading1 and len(interval_fiber(z0, [r1])) == 7,
        {"z0": z0},
    )
    c = (d2 * z0) % m1
    keeper_exists = c < s2
    print(
        "ROW N6-edge junction (41,26)->(125,79): "
        f"c={c} S'={s2} c<S'={keeper_exists} S'>=2^41={s2 >= m1}"
    )
    check("k=Q+1 keeper criterion evaluates (c < S')", keeper_exists, {"c<S2": keeper_exists})
    if keeper_exists:
        keeper = (c * pow(d2, -1, m2)) % m2
        kf = interval_fiber(keeper, [r1, r2])
        readings_k = (direct_read(keeper, r1), direct_read(keeper, r2))
        check(
            "constructed keeper: shares depth-1 reading, size stays 7, reconstruct agrees",
            keeper % m1 == z0 and readings_k[0] == reading1 and len(kf) == 7
            and reconstruct(readings_k, [r1, r2]) == kf,
            {"keeper": keeper, "size": len(kf)},
        )

    # --- Section 8: constructive Q-form N6 at (125,79)->(190,120) ---
    r3 = (190, 120)
    m3, d3, q3, s3 = rung_data(r3)
    check("junction spread condition 2^125 <= D_3", m2 <= d3, {"D3_bits": d3.bit_length()})
    found: dict[int, int] = {}
    for n in range(hunt_cap):
        seed = fresh_sample(n, m2)
        k = len(interval_fiber(seed, [r1, r2]))
        if 3 <= k <= 6 and k not in found:
            found[k] = seed
        if len(found) == 4:
            break
    print(f"ROW Q-form hunt: found sizes {sorted(found)} within cap {hunt_cap}")
    for k, seed in sorted(found.items()):
        fiber = sorted(interval_fiber(seed, [r1, r2]))
        # left endpoint (no wrap expected at these magnitudes; verified)
        consecutive = fiber[-1] - fiber[0] == len(fiber) - 1
        z0k = fiber[0]
        c3 = (d3 * z0k) % m2
        keeper3 = (c3 * pow(d3, -1, m3)) % m3
        keep_fiber = interval_fiber(keeper3, [r1, r2, r3])
        # drop: grid point in block [5*D3, 6*D3)
        u = (5 * d3 - c3 + m2 - 1) // m2
        xhat_drop = c3 + u * m2
        in_block5 = 5 * d3 <= xhat_drop < 6 * d3
        dropper3 = (xhat_drop * pow(d3, -1, m3)) % m3
        drop_fiber = interval_fiber(dropper3, [r1, r2, r3])
        reading_d = xhat_drop - 5 * d3
        ell_d = q3 + (1 if reading_d < s3 else 0)
        predicted_drop = min(k - 1, ell_d - 1 - 5) + 1
        check(
            f"Q-form N6 at k={k}: keep and drop both constructed and verified",
            consecutive
            and keeper3 % m2 == z0k and len(keep_fiber) == k
            and in_block5 and dropper3 % m2 == z0k
            and len(drop_fiber) == predicted_drop and predicted_drop < k
            and reconstruct(
                tuple(direct_read(keeper3, r) for r in (r1, r2, r3)), [r1, r2, r3]
            ) == keep_fiber
            and reconstruct(
                tuple(direct_read(dropper3, r) for r in (r1, r2, r3)), [r1, r2, r3]
            ) == drop_fiber,
            {
                "base_seed": seed, "keep_size": len(keep_fiber),
                "drop_size": len(drop_fiber), "predicted_drop": predicted_drop,
            },
        )

    # --- Section 9: fresh Q-spectrum targets ---
    for q0 in (30, 100):
        pow3 = 3
        hit = None
        for k in range(1, 60001):
            if banded(q0, k, pow3):
                a = a_of_k(pow3)
                m, d, q, s = rung_data((a, k))
                hit = {"rung": (a, k), "Q": q, "D_bits": d.bit_length()}
                break
            pow3 *= 3
        check(
            f"Q-spectrum fresh target Q0={q0}",
            hit is not None and hit["Q"] == q0,
            hit,
        )

    result = {
        "scope": {
            "brute_height": brute_height,
            "deep_samples": deep_samples,
            "census_halfwidth": census_halfwidth,
            "fresh_ladders": fresh_ladders,
            "k_scan": k_scan,
            "l6_samples": l6_samples,
            "hunt_cap": hunt_cap,
            "arithmetic": "exact Python integers; stdlib only",
        },
        "spine_import_sha256": spine_sha,
        "ladder_rows": [
            {**row, "ladder": [list(r) for r in row["ladder"]]} for row in ladder_rows
        ],
        "l6_rungs": [list(r) for r in l6],
        "l6_s_dominance": s_dominates,
        "checks": CHECKS,
        "failures": FAILURES,
    }
    (out / "fresh_certificate.json").write_text(json.dumps(result, indent=2) + "\n")
    print(f"artifact: {out / 'fresh_certificate.json'}")
    if FAILURES:
        print(f"RESOLVE FRESH CERTIFICATE: FAIL ({len(FAILURES)} failures)")
        return 1
    print(f"RESOLVE FRESH CERTIFICATE: PASS ({len(CHECKS)} checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
