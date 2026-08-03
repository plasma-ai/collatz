#!/usr/bin/env python3
"""Exact checks for N27.0/N27.1 and consistency with the filed N26 grid.

The theorem checked here is a no-go for the schedule-pricing *relaxation*.
It is not an actual ascending-bridge construction.  Decisions use only exact
integers and Fractions.  The main run defaults to the full m<=1000 N26 grid;
mutants use a smaller grid but rebuild every named object in isolation.
"""

from __future__ import annotations

import argparse
import itertools
import json
import subprocess
import sys
from bisect import bisect_right
from fractions import Fraction
from pathlib import Path

R = Fraction(3, 2)


def boundary(count: int) -> list[int]:
    vals = [1]
    while len(vals) < count:
        vals.append((3 * vals[-1] + 1) // 2)
    return vals


def next_even(x: int) -> tuple[int, int]:
    z = x // 2
    h = 0
    while z & 1:
        z = (3 * z + 1) // 2
        h += 1
    return z, h


def affine_data(n: int, hs: tuple[int, ...], mutation: str | None = None) -> dict:
    x = Fraction(n)
    f_product = Fraction(1)
    prefix_h = 0
    c = Fraction(0)
    q = Fraction(1)
    qs = [q]
    ys = []
    identity_steps = True
    for h in hs:
        y = x / 2
        ys.append(y)
        factor = 1 + (1 - R ** (-h)) / y
        f_product *= factor
        x_next = R ** h * (y + 1) - 1
        term = 2 * q * (1 - R ** (-h))
        if mutation == "drop_affine_sign":
            term = Fraction(0)
        c += term
        prefix_h += h
        q = 2 * q * R ** (-h)
        qs.append(q)
        identity_steps &= x_next == R ** prefix_h * (n + c) / (1 << len(ys))
        x = x_next
    telescoped = c == 2 + sum(qs[1:-1], Fraction(0)) - qs[-1]
    return {
        "C": c, "F": f_product, "x": x, "ys": ys, "qs": qs,
        "step_identity": identity_steps,
        "f_affine": f_product == 1 + c / n,
        "telescoped": telescoped,
    }


def check_affine(mutation: str | None) -> tuple[dict, dict]:
    checked = 0
    ok_steps = ok_f = ok_tel = True
    for m in range(1, 7):
        for hs in itertools.product(range(4), repeat=m):
            for n in (17, 101):
                d = affine_data(n, hs, mutation)
                ok_steps &= d["step_identity"]
                ok_f &= d["f_affine"]
                ok_tel &= d["telescoped"]
                checked += 1
    return {
        "AFFINE_RECURRENCE_IDENTITY": ok_steps,
        "AFFINE_DRIFT_F_EQUALS_ONE_PLUS_C_OVER_N": ok_f,
        "AFFINE_COEFFICIENT_TELESCOPE": ok_tel,
    }, {"schedule_seed_pairs": checked}


def exact_lower_approximant(p: int, q: int) -> bool:
    # p/q < beta < p/q+1/q^2, beta=log_r(2), with all logs cleared.
    lower = 3 ** p < 2 ** (p + q)
    upper = 2 ** (q * q + p * q + 1) < 3 ** (p * q + 1)
    return lower and upper


def ghost_witness(p: int, q: int, H: int, mutation: str | None) -> dict:
    if mutation == "bad_convergent":
        p -= 1
    if mutation == "cap_H_at_two":
        H = 2
    m, D, o = q - 1, p - 1, p + 1
    blocks, rem = divmod(o, H)
    positive_slots = blocks + int(rem != 0)
    z = m - positive_slots
    hs = (0,) * z + ((rem,) if rem else ()) + (H,) * blocks
    Q = 1 << z
    threshold = Fraction(8, 3) * Q * ((1 << H) - 1)
    n = (threshold.numerator + threshold.denominator - 1) // threshold.denominator
    data = affine_data(n, hs)
    K = Fraction(1 << q) * Fraction(2, 3) ** p
    valuation = all(y >= (1 << h) - 1 for y, h in zip(data["ys"], hs))
    return {
        "p": p, "q": q, "m": m, "D": D, "o": o, "H": H, "Z": z,
        "length_ok": len(hs) == m,
        "sum_ok": sum(hs) == o == D + 2,
        "band_ok": m <= D <= 2 * m,
        "valuation_ok": valuation,
        "jaw_ok": K <= data["F"],
        "growth_7_over_4": n * (4 ** m) > 7 ** m,
        "n_bits": n.bit_length(),
        "K_minus_one": str(K - 1),
        "F_minus_one": str(data["F"] - 1),
    }


def check_witnesses(mutation: str | None) -> tuple[dict, dict]:
    # Three exact from-below convergent certificates; (306,179) is large
    # enough to make the H=8 finite positive control fire.
    pairs = [(5, 3), (41, 24), (306, 179)]
    approx = all(exact_lower_approximant(p, q) for p, q in pairs)
    w = ghost_witness(306, 179, 8, mutation)
    structure = w["length_ok"] and w["sum_ok"] and w["band_ok"] and w["valuation_ok"]
    return {
        "LOWER_CONVERGENT_CERTIFICATES_EXACT": approx,
        "FINITE_GHOST_WITNESS_SATISFIES_SCHEDULE_AND_VALUATION": structure,
        "FINITE_GHOST_WITNESS_SATISFIES_ASCENT_JAW": w["jaw_ok"],
        "FINITE_GHOST_WITNESS_EXCEEDS_7_OVER_4_TO_M": w["growth_7_over_4"],
    }, {"lower_approximants": pairs, "witness": w}


def residual_grid(m0: int, mutation: str | None) -> tuple[dict, dict]:
    vals = boundary(max(5000, 4 * m0 + 8))
    pow2 = [1]
    pow3 = [1]
    for _ in range(len(vals) + 4):
        pow2.append(pow2[-1] * 2)
        pow3.append(pow3[-1] * 3)

    max_bound = 0
    bounded = True
    pairs = 0
    worst = []
    for m in range(1, m0 + 1):
        S = (1 << (m + 1)) - 2
        for D in range(m, 2 * m + 1):
            num = 1 << (m + D + 2)
            den = 3 ** (D + 1)
            if num == den:
                bounded = False
                continue
            if num > den:
                # First a with n_a >= num*S/(num-den), then subtract one.
                lo, hi = 1, len(vals)
                if vals[-1] * (num - den) < num * S:
                    bounded = False
                    bound = -1
                else:
                    while lo < hi:
                        mid = (lo + hi) // 2
                        if vals[mid - 1] * (num - den) >= num * S:
                            hi = mid
                        else:
                            lo = mid + 1
                    bound = lo - 1
            else:
                # Largest a with (3/2)^a < den/(den-num).
                lo, hi = 0, len(vals)
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    holds = pow3[mid] * (den - num) < pow2[mid] * den
                    if holds:
                        lo = mid
                    else:
                        hi = mid - 1
                bound = lo
            max_bound = max(max_bound, bound)
            worst.append((bound, m, D))
            pairs += 1

    scan_a = max_bound + 2
    thin = {2 * n: b for b, n in enumerate(vals, start=1)}
    ascending = []
    max_x = 0
    hits = transitions = 0
    for a, start in enumerate(vals[:scan_a], start=1):
        if start & 1:
            continue
        x = start
        o = 0
        for m in range(1, m0 + 1):
            x, h = next_even(x)
            max_x = max(max_x, x)
            o += h
            transitions += 1
            if x in thin:
                b = thin[x] + (8 if mutation == "shift_target_index" else 0)
                hits += 1
                if b > a:
                    ascending.append((a, b, m, a + o - b - 1))
            if x == 2:
                break
    full = m0 == 1000
    predicates = {
        "GRID_EVERY_PAIR_HAS_FINITE_RESIDUAL": bounded,
        "GRID_MAX_RESIDUAL_MATCHES_1717": (max_bound == 1717) if full else max_bound > 0,
        "GRID_TARGET_TABLE_COVERS_REPLAY": max_x < 2 * vals[-1],
        "GRID_REPLAY_NO_ASCENT": not ascending,
        "GRID_FULL_COUNTS_MATCH": (pairs == 501500 and hits == 1213) if full else pairs == m0 * (m0 + 3) // 2,
    }
    details = {
        "m0": m0, "pairs": pairs, "max_residual_height": max_bound,
        "scan_a": scan_a, "hits": hits, "transitions": transitions,
        "max_x_bits": max_x.bit_length(),
        "max_x_class": bisect_right(vals, max_x),
        "largest_possible_thin_target_index": bisect_right(vals, max_x // 2),
        "target_table_size": len(vals),
        "ascending_head": ascending[:8],
        "worst": sorted(worst, reverse=True)[:8],
    }
    return predicates, details


MUTATIONS = {
    "drop_affine_sign": "AFFINE_DRIFT_F_EQUALS_ONE_PLUS_C_OVER_N",
    "bad_convergent": "FINITE_GHOST_WITNESS_SATISFIES_ASCENT_JAW",
    "cap_H_at_two": "FINITE_GHOST_WITNESS_EXCEEDS_7_OVER_4_TO_M",
    "shift_target_index": "GRID_REPLAY_NO_ASCENT",
}


def run_mutations(script: Path, out: Path) -> tuple[dict, list[dict]]:
    predicates = {}
    receipts = []
    for mut, named in MUTATIONS.items():
        dest = out / "mutations" / mut
        cp = subprocess.run(
            [sys.executable, str(script), "--out-dir", str(dest), "--m0", "40",
             "--internal-mutation", mut, "--no-mutations"],
            text=True, capture_output=True, check=False,
        )
        path = dest / "result.json"
        result = json.loads(path.read_text()) if path.exists() else {}
        observed = result.get("predicates", {}).get(named)
        fired = cp.returncode != 0 and observed is False
        predicates[f"MUTATION_{mut.upper()}_FIRES_{named}"] = fired
        receipts.append({"mutation": mut, "named_predicate": named,
                         "observed": observed, "returncode": cp.returncode,
                         "fired": fired})
    return predicates, receipts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path,
                    default=Path(__file__).with_name("output_schedule_wall"))
    ap.add_argument("--m0", type=int, default=1000)
    ap.add_argument("--internal-mutation", choices=sorted(MUTATIONS))
    ap.add_argument("--no-mutations", action="store_true")
    ns = ap.parse_args()
    ns.out_dir.mkdir(parents=True, exist_ok=True)
    predicates = {}
    details = {}
    p, d = check_affine(ns.internal_mutation); predicates.update(p); details["affine"] = d
    p, d = check_witnesses(ns.internal_mutation); predicates.update(p); details["witness"] = d
    p, d = residual_grid(ns.m0, ns.internal_mutation); predicates.update(p); details["grid"] = d
    receipts = []
    if ns.internal_mutation is None and not ns.no_mutations:
        p, receipts = run_mutations(Path(__file__).resolve(), ns.out_dir)
        predicates.update(p)
    result = {"predicates": predicates, "details": details,
              "mutation_receipts": receipts}
    (ns.out_dir / "result.json").write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    failed = sorted(k for k, v in predicates.items() if not v)
    print(json.dumps({"status": "PASS" if not failed else "FAIL",
                      "predicate_count": len(predicates), "failed": failed}, sort_keys=True))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
