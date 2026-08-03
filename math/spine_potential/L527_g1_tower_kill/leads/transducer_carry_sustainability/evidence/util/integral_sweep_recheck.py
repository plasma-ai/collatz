#!/usr/bin/env python3
"""Independent (R') integral-relaxation sweep with named mutation controls.

Fresh implementation of the N27.2 sweep, written at a different seat from
`integral_relaxation.py` and from the filed N26/N26.0/N26.2 definitions plus
N27.0's closed form only (no code shared). It settles the (R') relaxation
exhaustively per pass-gap and pins the N27.2 numbers as computed predicates.

Semantics. For pass-gap `m`, an (R') datum is an even integer `n >= 2` whose
canonical `m`-pass shortcut replay (pass `j`: `y_j = x_j/2`,
`h_j = v_2(y_j + 1)`, `x_(j+1) = 3^(h_j)(y_j + 1)/2^(h_j) - 1`; every `x_j`
is automatically even) admits some `D` with `m <= D <= 2m`,
`K(m,D) = 2^(m+D+2)/3^(D+1) > 1`, `o = sum_j h_j >= D + 2`, and the ascending
jaw `K(m,D) <= F` in the cleared integer form
`2^(D+2) 3^o n <= 3^(D+1) 2^o x_m`. Exhaustiveness: any (R') datum at `(m,D)`
obeys `n < K(2^(m+1)-2)/(K-1)` (N26.1(i)'s crude drift bound holds for every
realized orbit), so sweeping every even `n` up to `max_D` of that cap is
exhaustive at pass-gap `m`.

Default run: `m` in [3, 12] (seconds; exit-determining for the m<=12 claims
including the nonempty gap m=9). Documented full run:
`--m-lo 3 --m-hi 20 --skip-mutations` reproduces every N27.2 number
(m=16, m=19-to-cap, m=20; ~15 min). Mutations always rebuild on [3, 9].

Expected values pinned as predicates (the claims under check):
  m=9  : exactly 16 data, max 294
  m=16 : exactly 94 data, max 1524          (full run)
  m=19 : admitted set exactly {54, 108, 216}, cap 14125929  (full run)
  every other m in [3, 20]: empty; every datum n < 2^m.
"""

import argparse
import json
import subprocess
import sys

M9_SET = {54, 62, 82, 94, 108, 110, 124, 146, 188, 194, 216, 218, 220, 290,
          292, 294}
M19_SET = {54, 108, 216}
NONEMPTY = {9, 16, 19}


def sweep_m(m, mutate=None):
    """Exhaustive (R') sweep at pass-gap m. Returns dict."""
    two_m1 = (1 << (m + 1)) - 2  # 2^(m+1) - 2
    ds = []
    cap = 0
    for d in range(m, 2 * m + 1):
        p2 = 1 << (m + d + 2)
        p3 = 3 ** (d + 1)
        if p2 > p3:  # K(m,D) > 1
            ds.append(d)
            c = (p2 * two_m1) // (p2 - p3)  # floor of the exact rational cap
            if c > cap:
                cap = c
    jaw = [(d, 1 << (d + 2), 3 ** (d + 1)) for d in ds]
    min_o = m + 2 if mutate != "drop_o_constraint" else 0
    admitted = []
    n = 2
    while n <= cap:
        x = n
        o = 0
        for _ in range(m):
            t = (x >> 1) + 1  # y_j + 1
            h = (t & -t).bit_length() - 1
            o += h
            if mutate == "endpoint_sign_flipped":
                x = (3 ** h) * (t >> h) + 1  # the dropped/flipped sign-site
            else:
                x = (3 ** h) * (t >> h) - 1
        if o >= min_o:
            p3o = 3 ** o
            p2o = 1 << o
            for d, p2d, p3d in jaw:
                if mutate != "drop_o_constraint" and o < d + 2:
                    continue
                lhs = p2d * p3o * n
                rhs = p3d * p2o * x
                hit = (lhs >= rhs) if mutate == "flip_jaw" else (lhs <= rhs)
                if hit:
                    admitted.append((n, o, d, x))
                    break
        n += 2
    return {"m": m, "cap": cap, "admitted": admitted}


def build(m_lo, m_hi, mutate=None):
    """Run the sweep and compute every predicate over the covered range."""
    rows = {}
    for m in range(m_lo, m_hi + 1):
        rows[m] = sweep_m(m, mutate=mutate)
        print(json.dumps({"m": m, "cap": rows[m]["cap"],
                          "admitted_count": len(rows[m]["admitted"]),
                          "max_n": max((a[0] for a in rows[m]["admitted"]),
                                       default=None)}), flush=True)
    preds = {}
    if 9 in rows:
        got = {a[0] for a in rows[9]["admitted"]}
        preds["IS1_M9_SET_EXACT"] = got == M9_SET and len(
            rows[9]["admitted"]) == 16 and max(got) == 294
    if 16 in rows:
        got = [a[0] for a in rows[16]["admitted"]]
        preds["IS2_M16_COUNT_AND_MAX"] = len(got) == 94 and max(got) == 1524
    if 19 in rows:
        got = {a[0] for a in rows[19]["admitted"]}
        preds["IS3_M19_SET_EXACT_AT_FULL_CAP"] = (
            got == M19_SET and rows[19]["cap"] == 14125929
        )
    if 20 in rows:
        preds["IS6_M20_EMPTY"] = len(rows[20]["admitted"]) == 0
    empties = [m for m in rows if m not in NONEMPTY]
    preds["IS4_EMPTY_GAPS_IN_RANGE"] = all(
        len(rows[m]["admitted"]) == 0 for m in empties
    )
    preds["IS5_ALL_DATA_BELOW_2_POW_M"] = all(
        a[0] < (1 << m) for m in rows for a in rows[m]["admitted"]
    )
    details = {
        str(m): {
            "cap": rows[m]["cap"],
            "count": len(rows[m]["admitted"]),
            "max_n": max((a[0] for a in rows[m]["admitted"]), default=None),
            "admitted": [
                {"n": a[0], "o": a[1], "D": a[2], "x_m": a[3]}
                for a in rows[m]["admitted"]
            ],
        }
        for m in rows
    }
    return preds, details


MUTATIONS = [
    # reversing the ascending jaw admits data in the empty gaps (e.g. n = 54
    # at m = 3): the jaw's direction is load-bearing.
    ("flip_jaw", "IS4_EMPTY_GAPS_IN_RANGE"),
    # dropping the schedule law o >= D+2 admits low-o data at m = 9 (e.g.
    # n = 4 via D = 11): the schedule law is load-bearing.
    ("drop_o_constraint", "IS1_M9_SET_EXACT"),
    # flipping the sign-site's final -1 changes every orbit: the m = 9
    # admitted set moves — the +1 is load-bearing (the N4 lesson).
    ("endpoint_sign_flipped", "IS1_M9_SET_EXACT"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m-lo", type=int, default=3)
    ap.add_argument("--m-hi", type=int, default=12)
    ap.add_argument("--out", default="integral_sweep_result.json")
    ap.add_argument("--skip-mutations", action="store_true")
    ap.add_argument("--mutate", default=None)
    args = ap.parse_args()

    if args.mutate:
        preds, _ = build(args.m_lo, args.m_hi, mutate=args.mutate)
        failed = [k for k, v in preds.items() if not v]
        print(json.dumps({"mutation": args.mutate, "failed": failed}))
        return 1 if failed else 0

    preds, details = build(args.m_lo, args.m_hi)
    receipts = []
    if not args.skip_mutations:
        for name, target in MUTATIONS:
            r = subprocess.run(
                [sys.executable, __file__, "--m-lo", "3", "--m-hi", "9",
                 "--mutate", name],
                capture_output=True, text=True, timeout=3600,
            )
            try:
                out = json.loads(r.stdout.strip().splitlines()[-1])
            except Exception:
                out = {"failed": []}
            receipts.append({
                "mutation": name,
                "named_predicate": target,
                "fired": r.returncode != 0 and target in out.get("failed", []),
                "observed_failed": out.get("failed", []),
                "returncode": r.returncode,
            })

    failed = [k for k, v in preds.items() if not v]
    missed = [m["mutation"] for m in receipts if not m["fired"]]
    result = {
        "range": [args.m_lo, args.m_hi],
        "predicates": preds,
        "details": details,
        "mutation_receipts": receipts,
        "failed": failed,
        "mutations_missed": missed,
        "predicate_count": len(preds),
    }
    with open(args.out, "w") as f:
        json.dump(result, f, indent=1)
    status = "PASS" if not failed and not missed else "FAIL"
    print(json.dumps({"failed": failed, "mutations_missed": missed,
                      "status": status}))
    return 0 if status == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
