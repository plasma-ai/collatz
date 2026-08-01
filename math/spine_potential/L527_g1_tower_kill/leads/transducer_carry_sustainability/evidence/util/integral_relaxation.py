#!/usr/bin/env python3
"""CONVERGE's swing past N27.1: the INTEGRAL schedule-pricing relaxation.

N27.1 walls the relaxation (R) whose 2-adic clause is the size shadow
`y_j >= 2^(h_j)-1`.  The real per-pass accept condition is the divisibility
`2^(h_j) | (y_j + 1)`, and the exhibited (R)-witness violates it.  Define

    (R')  =  {N27.0 recurrence}
             + `m <= D <= 2m`
             + `sum h_j >= D+2`
             + n is a positive EVEN integer whose own shortcut orbit realizes
               the schedule (so every accept congruence holds exactly)
             + `K(m,D) <= F`,     K(m,D) = 2^(m+1) r^(-(D+1)),  F = 1 + C_m/n.

The endpoint accepts of N25.4 are still omitted: `n` is an arbitrary even
integer, not a boundary value `n_a`, and `x_m` is not required to be `2 n_b`.
So (R') isolates exactly the ingredient (R) drops.

Two questions, both settled exactly:

  Q1  How big is the minimal integral realizer of N27.1's own ghost schedule,
      against the jaw cap it must respect?
  Q2  For each pass-gap `m`, what is the largest `n` admitted by (R')?  The
      jaw caps `n` at `K(2^(m+1)-2)/(K-1)` (filed N26.2), so the search below
      is EXHAUSTIVE over every even integer up to that cap -- not a sample.

Everything is integer arithmetic; every boolean is computed and printed.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

MUTATIONS = {
    # replacing realized-orbit integrality by N27.1's size shadow must put the
    # ghost seed back inside the jaw cap
    "use_shadow_n": "Q1_GHOST_SCHEDULE_REALIZER_EXCEEDS_JAW_CAP",
    # dropping the K>1 clause must make the relaxation trivially nonempty
    "drop_k_gt_1": "Q2_MOST_UNTRUNCATED_M_ARE_EMPTY",
    # perturbing the 2-adic lift must produce a seed that replays a different
    # schedule
    "realizer_off_by_one": "Q1_REALIZER_REPLAYS_THE_SCHEDULE",
}


MUT_STATE: dict[str, str | None] = {}


def next_even(x: int) -> tuple[int, int]:
    """One pass: halve, then run the forced odd steps.  Returns (x', h)."""
    y = x // 2
    h = 0
    while y & 1:
        y = (3 * y + 1) // 2
        h += 1
    return y, h


def best_D(m: int) -> int | None:
    """Largest D in [m, 2m] with K(m,D) > 1, i.e. 2^(m+D+2) > 3^(D+1)."""
    for d in range(2 * m, m - 1, -1):
        if 2**(m + d + 2) > 3**(d + 1):
            return d
    return None


def jaw_cap(m: int, d: int) -> int:
    """floor(K(2^(m+1)-2)/(K-1)) with K = 2^(m+D+2)/3^(D+1)  (filed N26.2)."""
    num, den = 2**(m + d + 2), 3**(d + 1)
    return num * (2**(m + 1) - 2) // (num - den)


def replay_schedule(n: int, m: int) -> tuple[int, ...]:
    """Read the pass schedule straight off the orbit of `n`."""
    x, hs = n, []
    for _ in range(m):
        x, h = next_even(x)
        hs.append(h)
    return tuple(hs)


def minimal_realizer(hs: tuple[int, ...], mutation: str | None = None) -> tuple[int, int]:
    """Least positive integer whose orbit realizes the pass schedule `hs`.

    The parity word is `E O^h_0 E O^h_1 ... E O^h_(m-1)`; prescribing it pins
    the seed to one class mod 2^N, N = m + sum h_j (L601 / filed N25.3).  Built
    here bit by bit: x_i = (3^(o_i) n + b_i)/2^i, and the step-i parity clause
    `3^(o_i) n + b_i == p_i 2^i (mod 2^(i+1))` fixes bit i of n.
    """
    word: list[int] = []
    for h in hs:
        word.append(0)
        word.extend([1] * h)
    res, o_i, b_i = 0, 0, 0
    for i, p_i in enumerate(word):
        pw = 1 << i
        t = (pow(3, o_i) * res + b_i) % (pw << 1)
        if t != p_i * pw:                     # flip bit i of n (3^o is odd)
            res += pw
            t = (pow(3, o_i) * res + b_i) % (pw << 1)
        assert t == p_i * pw
        if p_i:
            b_i, o_i = 3 * b_i + pw, o_i + 1
    n = res if res > 0 else (1 << len(word))
    if mutation == "realizer_off_by_one":
        n += 2
    return n, len(word)


def affine_C(hs: tuple[int, ...]) -> Fraction:
    """C_m from N27.0's definition (used only for reporting F)."""
    r = Fraction(3, 2)
    c, hh = Fraction(0), 0
    for j, h in enumerate(hs):
        c += Fraction(2)**(j + 1) * r**(-hh) * (1 - r**(-h))
        hh += h
    return c


def q1_ghost_realizer(mutation: str | None = None) -> dict:
    """The minimal integral realizer of N27.1's own (306,179,8) schedule."""
    p, q, H = 306, 179, 8
    m, d, o = q - 1, p - 1, p + 1
    blocks, rem = divmod(o, H)
    z = m - (blocks + (1 if rem else 0))
    hs = (0,) * z + ((rem,) if rem else ()) + (H,) * blocks
    n_star, word_len = minimal_realizer(hs, mutation)
    cap = jaw_cap(m, d)
    ghost_n = -(-(Fraction(8, 3) * Fraction(2)**z * (2**H - 1)).numerator
                // (Fraction(8, 3) * Fraction(2)**z * (2**H - 1)).denominator)
    # does the realizer satisfy the jaw?  F = 1 + C_m/n, decreasing in n.
    c_m = affine_C(hs)
    k = Fraction(2)**q * Fraction(2, 3)**p
    if mutation == "use_shadow_n":
        n_star = -(-(Fraction(8, 3) * Fraction(2)**z * (2**H - 1)).numerator
                   // (Fraction(8, 3) * Fraction(2)**z * (2**H - 1)).denominator)
    return {
        "realizer_replays_schedule": replay_schedule(n_star, m) == hs,
        "m": m, "D": d, "o": o, "Z": z, "word_length_N": word_len,
        "ghost_n_bits": ghost_n.bit_length(),
        "minimal_realizer_bits": n_star.bit_length(),
        "jaw_cap_bits": cap.bit_length(),
        "realizer_exceeds_jaw_cap": n_star > cap,
        "realizer_over_cap_bit_excess": n_star.bit_length() - cap.bit_length(),
        "realizer_satisfies_jaw": k <= 1 + c_m / n_star,
        "ghost_n_within_cap": ghost_n <= cap,
    }


def admissible_Ds(m: int) -> list[int]:
    """Every D in [m,2m] with K(m,D) > 1 (the ascending-jaw branch of N26.2).

    The K<1 branch of N26.2 bounds the HEIGHT, not `n`, and `K <= F` is
    automatic there because `F >= 1`; so the K>1 clause is what makes the
    relaxation non-trivial.  N27.1's own witness has K>1.
    """
    if MUT_STATE.get("name") == "drop_k_gt_1":
        return list(range(m, 2 * m + 1))
    return [d for d in range(m, 2 * m + 1) if 2**(m + d + 2) > 3**(d + 1)]


def q2_exhaustive(m_lo: int, m_hi: int, work_cap: int) -> dict:
    rows = []
    for m in range(m_lo, m_hi + 1):
        ds = admissible_Ds(m)
        if not ds:
            rows.append({"m": m, "skipped": "no D in band with K>1"})
            continue
        # K>1 gives N26.2's residual cap; K<1 leaves `n` unbounded because
        # `K <= F` is automatic there (F >= 1), so the sweep bound is all the
        # work cap allows.  Only the drop_k_gt_1 mutation reaches that branch.
        caps = {d: (jaw_cap(m, d) if 2**(m + d + 2) > 3**(d + 1) else work_cap)
                for d in ds}
        cap = max(caps.values())
        truncated = cap > work_cap
        top = min(cap, work_cap)
        best_n, best_data, admitted = 0, None, 0
        pow3 = [1]
        for _ in range(6 * m + 12):
            pow3.append(pow3[-1] * 3)
        for n in range(2, top + 1, 2):
            x, o = n, 0
            for _ in range(m):
                x, h = next_even(x)
                o += h
            if o < m + 2:
                continue
            for d in ds:
                if d + 2 > o or n > caps[d]:
                    continue
                # jaw  K <= F  cleared:  2^(D+2) 3^o n <= 3^(D+1) x_m 2^o
                if 2**(d + 2) * pow3[o] * n <= pow3[d + 1] * x * (1 << o):
                    admitted += 1
                    if n > best_n:
                        best_n, best_data = n, {"o": o, "x_m": x, "D": d}
                    break
        row = {"m": m, "Ds": ds, "cap_bits": cap.bit_length(),
               "cap": cap if cap < 10**15 else str(cap),
               "searched_to": top, "search_truncated": truncated,
               "admitted_count": admitted, "max_n": best_n,
               "max_n_data": best_data}
        if best_n:
            row["max_n_over_2_to_m"] = float(Fraction(best_n, 2**m))
            row["max_n_root_m_float"] = float(best_n) ** (1.0 / m)
            row["exceeds_7_4_to_m"] = best_n * 4**m > 7**m
            row["exceeds_2_to_m"] = best_n > 2**m
        rows.append(row)
    return {"rows": rows}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--m-lo", type=int, default=3)
    ap.add_argument("--m-hi", type=int, default=18)
    ap.add_argument("--work-cap", type=int, default=3_000_000)
    ap.add_argument("--internal-mutation", choices=sorted(MUTATIONS))
    ap.add_argument("--no-mutations", action="store_true")
    ns = ap.parse_args()
    ns.out_dir.mkdir(parents=True, exist_ok=True)
    MUT_STATE["name"] = ns.internal_mutation

    q1 = q1_ghost_realizer(ns.internal_mutation)
    q2 = q2_exhaustive(ns.m_lo, ns.m_hi, ns.work_cap)
    full_rows = [r for r in q2["rows"]
                 if r.get("max_n") is not None and not r.get("search_truncated")]
    preds = {
        "Q1_GHOST_SCHEDULE_REALIZER_EXCEEDS_JAW_CAP": q1["realizer_exceeds_jaw_cap"],
        "Q1_GHOST_SCHEDULE_REALIZER_FAILS_JAW": not q1["realizer_satisfies_jaw"],
        "Q1_RELAXATION_N_WITHIN_JAW_CAP": q1["ghost_n_within_cap"],
        "Q1_REALIZER_REPLAYS_THE_SCHEDULE": q1["realizer_replays_schedule"],
        "Q2_SOME_M_ADMITS_INTEGRAL_DATA": any(r.get("max_n", 0) > 0
                                              for r in q2["rows"]),
        "Q2_MOST_UNTRUNCATED_M_ARE_EMPTY": bool(full_rows) and sum(
            1 for r in full_rows if r["max_n"] == 0) > len(full_rows) // 2,
        "Q2_NO_INTEGRAL_DATUM_REACHES_2_TO_M": not any(
            r.get("exceeds_2_to_m") for r in q2["rows"]),
        "Q2_JAW_CAP_STRICTLY_EXCEEDS_EVERY_REALISED_N": bool(full_rows) and all(
            r["max_n"] < (r["cap"] if isinstance(r["cap"], int) else 10**15)
            for r in full_rows),
    }
    receipts = []
    if ns.internal_mutation is None and not ns.no_mutations:
        for mut, named in MUTATIONS.items():
            dest = ns.out_dir / "mutations" / mut
            cp = subprocess.run(
                [sys.executable, str(Path(__file__).resolve()),
                 "--out-dir", str(dest), "--m-lo", "3", "--m-hi", "10",
                 "--work-cap", "30000", "--internal-mutation", mut,
                 "--no-mutations"], text=True, capture_output=True, check=False)
            path = dest / "result.json"
            got = json.loads(path.read_text()) if path.exists() else {}
            observed = got.get("predicates", {}).get(named)
            fired = cp.returncode != 0 and observed is False
            preds[f"MUTATION_{mut.upper()}_FIRES_{named}"] = fired
            receipts.append({"mutation": mut, "named_predicate": named,
                             "observed": observed, "returncode": cp.returncode,
                             "fired": fired})
    (ns.out_dir / "result.json").write_text(
        json.dumps({"predicates": preds, "Q1": q1, "Q2": q2,
                    "mutation_receipts": receipts}, indent=2,
                   sort_keys=True, default=str) + "\n")
    for rec in receipts:
        print("  receipt " + json.dumps(rec, sort_keys=True))
    print("== Q1: minimal integral realizer of N27.1's ghost schedule ==")
    for k, v in q1.items():
        print(f"  {k} = {v}")
    print("== Q2: exhaustive integral search under the N26.2 jaw cap ==")
    for r in q2["rows"]:
        print("  " + json.dumps(r, sort_keys=True, default=str))
    print("== predicates ==")
    for k, v in sorted(preds.items()):
        print(f"  {str(v):5}  {k}")
    failed = sorted(k for k, v in preds.items() if not v)
    print(json.dumps({"status": "PASS" if not failed else "FAIL",
                      "predicate_count": len(preds), "failed": failed},
                     sort_keys=True))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
