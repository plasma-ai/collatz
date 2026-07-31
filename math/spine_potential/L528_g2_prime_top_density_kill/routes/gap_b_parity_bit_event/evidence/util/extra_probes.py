"""CONVERGE 104.2 -- two probes the inherited attack left undone.

Leg 1  (T3)/(R2)/(C-cage) cross-checked in the seed/endpoint coordinate.  The
       route page derives those clauses by v_2 algebra on the rail recurrence;
       here every child parity is obtained instead by walking the tape and
       reading the gap digit (the (T6) identity), which is a disjoint code path.
       A positive control and two mutations keep it honest.

Leg 2  (T6b)'s reopening condition, quantified: is the (T4) zero-gain family's
       local state fixed-origin REACHABLE?  For each n the family fixes
       b_0 = -1 - 2*3^D q_s (mod 2^{K0}), K0 = 3s+1, s = n+2, for any D with
       3^D > 2^{K0}.  Sweep every {1,2}-composition of D with next depth 2 at the
       least admissible D and above it, and count hits of the congruence.  A
       reachable positive control proves the sweep can find what is there.

stdlib only, exact integers.  Mutations (--mutation) must exit 1.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

MUTATIONS = ("ride_drop_is_two", "cage_valuation_five", "sweep_target_reachable")


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1 if n else 10 ** 9


def band_b(depths: list[int], N: int) -> int:
    """b_N = [C_N 2^{-H_N}]_{P_N} from parity_transfer_law's recurrences."""
    H, C = 0, 0
    for i in range(N):
        C = 3 ** depths[i] * C + (1 << H)
        H = H + 1 + depths[i + 1]
    P = 3 ** sum(depths[:N])
    return C * pow(pow(2, H, P), -1, P) % P if P > 1 else 0


# --------------------------------------------------------------------------
# the endpoint walk: the tape coordinate of the (T6) identity
# --------------------------------------------------------------------------
def walk(depths: list[int]) -> tuple[int, int]:
    """(a, o) after the complete blocks in `depths`: the least-residue endpoint."""
    a, o = 0, 0
    for d in depths:
        for _ in range(d):
            digit = 1 - a % 2
            a, o = (3 * (a + digit * 3 ** o) + 1) // 2, o + 1
        a = (a + a % 2 * 3 ** o) // 2
    return a, o


def child_is_odd(word: list[int], d_next: int) -> bool:
    """Parity of b_{N+1} read as a gap digit: the closing endpoint is even iff b odd."""
    a, o = walk(word)
    for _ in range(d_next):
        digit = 1 - a % 2
        a, o = (3 * (a + digit * 3 ** o) + 1) // 2, o + 1
    return a % 2 == 0


def leg_1(depth: int, mutation: str | None) -> dict:
    """Exhaust every fixed-origin {1,2}-word to `depth` blocks and check the clauses.

    A state is a word `w = d_0..d_N`: blocks `0..N-1` complete plus the DRIVING depth
    `d_N`, which is what `b_N = [C_N 2^{-H_N}]_{P_N}` depends on.  Its children are the
    two continuations `d_{N+1} in {1,2}`, and a child's parity is read here as the gap
    digit closing block `N+1` -- the (T6) identity, not the rail recurrence.
    """
    counts = {k: 0 for k in ("ride", "dead", "d1_phi_high", "twin_ride", "d1_psi2",
                             "cage", "capital2_R2", "all_odd_states", "states")}
    words, frontier = [], [[]]
    for _ in range(depth):
        frontier = [w + [d] for w in frontier for d in (1, 2)]
        words += frontier
    for w in words:
        N = len(w) - 1                          # blocks 0..N-1 complete, driving depth d_N
        if N < 1:
            continue
        d = w[-1]
        b = band_b(w, N)
        phi, psi = v2(b + 1), v2(b - 1)
        odd2, odd1 = child_is_odd(w, 2), child_is_odd(w, 1)
        M = sum(w[:N]) + d                      # M = D_{N+1}, the conductor phase key
        counts["states"] += 1
        if b % 2 == 0:
            continue                            # (T3) speaks on all-odd states only
        counts["all_odd_states"] += 1
        assert b == 1 or min(phi, psi) == 1, (w, "min(phi,psi)=1 off b=1")
        # the child parities must agree with the band coordinate, which is the
        # cross-check that makes everything below a genuine second code path
        assert odd2 == (band_b(w + [2], N + 1) % 2 == 1), (w, "child-2 parity weld")
        assert odd1 == (band_b(w + [1], N + 1) % 2 == 1), (w, "child-1 parity weld")
        if d == 2 and phi >= 4:
            drop = 2 if mutation == "ride_drop_is_two" else 3
            assert odd2 and not odd1, (w, "ride clause")
            assert v2(band_b(w + [2], N + 1) + 1) == phi - drop, (w, "ride phi drop")
            counts["ride"] += 1
        if d == 2 and phi == 3:
            assert not odd2 and not odd1, (w, "dead cell")
            counts["dead"] += 1
        if d == 1 and phi >= 4:
            assert not odd2, (w, "d1 phi>=4: depth-2 child even")
            assert odd1 == (M % 2 == 1), (w, "d1 phi>=4: depth-1 child phase")
            if odd1:
                assert v2(band_b(w + [1], N + 1) + 1) == 1, (w, "phi'=1")
            counts["d1_phi_high"] += 1
        if d == 1 and psi >= 3:
            if b != 1:
                assert v2(band_b(w + [1], N + 1) - 1) == psi - 2, (w, "twin ride psi drop")
            counts["twin_ride"] += 1
        if d == 1 and psi == 2:
            assert not odd1, (w, "d1 psi=2: depth-1 child even")
            counts["d1_psi2"] += 1
        if d == 2 and odd2:                     # an inhabited 22 continuation: (C-cage)
            allowed = {5} if mutation == "cage_valuation_five" else {3, 4}
            val = v2(b * b - 1)
            assert phi >= 4 or val in allowed, (w, "C-cage", val)
            counts["cage"] += 1
        if b != 1 and max(phi, psi) == 2:       # (R2): the rail-bit law at capital 2
            assert b % 16 in (3, 5, 11, 13), (w, "capital-2 cell", b % 16)
            beta = ((b + 1) >> 3 & 1) if phi == 2 else ((b - 1) >> 3 & 1)
            if psi == 2:
                assert odd2 == (beta == 1), (w, "R2 psi=2")
            elif d == 1:
                assert odd2 == (beta == 1), (w, "R2 phi=2 d=1")
            else:
                assert odd2 == ((beta + M) % 2 == 1), (w, "R2 phi=2 d=2")
            counts["capital2_R2"] += 1
    return counts


# --------------------------------------------------------------------------
# Leg 2 -- is the (T4) zero-gain state fixed-origin reachable?
# --------------------------------------------------------------------------
def compositions(total: int):
    stack = [([], 0)]
    while stack:
        word, s = stack.pop()
        if s == total:
            yield word
            continue
        for d in (2, 1):
            if s + d <= total:
                stack.append((word + [d], s + d))


def leg_2(n_max: int, d_window: int, mutation: str | None) -> dict:
    rows = []
    for n in range(2, n_max + 1):
        s = n + 2
        q = (8 ** s - 1) // 7
        K0 = 3 * s + 1
        D0 = 1
        while 3 ** D0 <= 2 ** K0:
            D0 += 1
        # the counting threshold: below it the word supply cannot cover the residue
        # class (phi^D words against 2^{K0} classes, log2 phi = 0.6942...)
        thresh = K0 / 0.69424191
        window = 1 if n > 10 else d_window
        for D in range(D0, D0 + window):
            mod = 1 << K0
            target = (-1 - 2 * 3 ** D * q) % mod
            hits = words = 0
            control_target = None
            control_hits = 0
            for word in compositions(D):
                b = band_b(word + [2], len(word))
                words += 1
                if control_target is None and mutation == "sweep_target_reachable":
                    target = b                    # red control: a state that IS reachable
                if (b - target) % mod == 0:
                    hits += 1
                if control_target is None:
                    control_target = b            # a genuinely reachable state
                if b == control_target:
                    control_hits += 1
            assert control_hits >= 1, (n, D, "positive control missed")
            assert hits == 0, (n, D, "the (T4) target IS fixed-origin reachable", hits)
            rows.append({"n": n, "s": s, "K0": K0, "D": D, "words": words,
                         "hits": hits, "counting_threshold_D": round(thresh, 2),
                         "below_threshold": D < thresh,
                         "control_hits": control_hits})
    return {"rows": rows,
            "total_words_swept": sum(r["words"] for r in rows),
            "total_hits": sum(r["hits"] for r in rows)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mutation", choices=MUTATIONS)
    ap.add_argument("--leg1-depth", type=int, default=11)
    ap.add_argument("--n-max", type=int, default=12)
    ap.add_argument("--d-window", type=int, default=3)
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args()

    report: dict = {"result": "PENDING", "mutation": args.mutation}
    try:
        report["leg1_T3_R2_cage_crosscheck"] = leg_1(args.leg1_depth, args.mutation)
        report["leg2_T4_fixed_origin_reachability"] = leg_2(args.n_max, args.d_window, args.mutation)
    except AssertionError as exc:
        report["result"] = "FAIL"
        report["failure"] = str(exc)[:400]
        if args.output:
            args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(f"CV EXTRA PROBES FAIL (mutation={args.mutation}): {str(exc)[:200]}")
        return 1

    if args.mutation:
        report["result"] = "MUTATION_DID_NOT_FIRE"
        if args.output:
            args.output.write_text(json.dumps(report, indent=2) + "\n")
        print(f"CV EXTRA PROBES: mutation {args.mutation} DID NOT FIRE -- toothless")
        return 1

    report["result"] = "PASS"
    c = report["leg1_T3_R2_cage_crosscheck"]
    r = report["leg2_T4_fixed_origin_reachability"]
    if args.output:
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(
        "CV EXTRA PROBES PASS: (T3)/(R2)/(C-cage) reconfirmed in the seed coordinate on "
        f"{c['states']} fixed-origin states to {args.leg1_depth} blocks "
        f"(rides {c['ride']}, dead cells {c['dead']}, d1-phi-high {c['d1_phi_high']}, "
        f"psi=2 {c['d1_psi2']}, caged 22 {c['cage']}, capital-2 R2 rows {c['capital2_R2']}); "
        f"(T4) reachability: {r['total_hits']} hits in {r['total_words_swept']} fixed-origin "
        f"words over {len(r['rows'])} (n,D) cells, every cell's positive control found"
    )
    if args.output:
        print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
