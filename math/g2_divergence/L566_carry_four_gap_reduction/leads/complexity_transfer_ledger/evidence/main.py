#!/usr/bin/env python3
"""Exact probe for the shape barrier on the complexity costume.

Legs
----
A. Section docket: conductors D = |2^A - 3^K| at (A,K) = (5,3), (8,5),
   (19,12), the sign/index anchors +/- 3^beta D_prev^{-1}, the borrow orbits,
   and agreement of the walked section with <b*2^-t>_D at every offset.
B. The predecessor lemma behind the run-closer census, re-derived rather than
   assumed: the unique borrow-predecessor of y is 2y when 2y < D and 2y - D
   otherwise, so an odd y is preceded by an even state exactly when 2y < D.
C. The parity bijection e -> e/2 from the even states of a borrow orbit onto
   the states below D/2.  Hence the half-floor witness count is the count of
   EVEN states, and it differs from the maximal-zero-run census by the number
   of even states below D/2 -- the two censuses count different parity
   classes, which is why no equality between them can hold.
D. Floor covariance kill: for each coset the same no-walk verifier is erected
   at F = m(C) (no violation), at F = m(C) + 1 (one violation, with an
   explicit witness offset re-checked by modular exponentiation rather than a
   walk), and at the half floor.  Emptiness flips; the typing does not.
E. Shape kill: the same "emptiness of an NP language" typing is erected over
   four Pi-1 sentences drawn from three unrelated subject matters -- a false
   control, a true control, and the section window fragment at both truth
   values.  The construction is subject-matter blind and truth-value blind, so
   it transfers nothing.

Exit 0 means every positive identity re-derived here matched and both kills
fired.  It proves no windowed lower bound and no hardness result.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any, Callable


RUNGS = ((5, 3, 1), (8, 5, 5), (19, 12, 13))
HALF = "half"


class Log:
    """Print-and-record docket; the printed claim is the evidence."""

    def __init__(self) -> None:
        self.ok = True
        self.rows: list[dict[str, Any]] = []

    def check(self, name: str, condition: bool, detail: str = "") -> bool:
        condition = bool(condition)
        self.ok &= condition
        self.rows.append({"name": name, "ok": condition, "detail": detail})
        print(f"{'PASS' if condition else 'FAIL'} {name}" + (f" -- {detail}" if detail else ""))
        return condition


# ---------------------------------------------------------------- leg A / B / C


def borrow(b: int, D: int) -> int:
    """One section step: b -> b/2 for even b, (b+D)/2 for odd b."""
    return (b + D) // 2 if b % 2 else b // 2


def borrow_orbit(anchor: int, D: int) -> list[int]:
    states, b = [], anchor
    while True:
        states.append(b)
        b = borrow(b, D)
        if b == anchor:
            return states


def predecessor(y: int, D: int) -> int:
    """The unique state mapping to y: 2y if 2y < D, else 2y - D."""
    return 2 * y if 2 * y < D else 2 * y - D


def run_closers_by_definition(states: list[int]) -> list[int]:
    """Odd states whose cyclic predecessor in the orbit is even."""
    n = len(states)
    return [states[i] for i in range(n) if states[i] % 2 == 1 and states[i - 1] % 2 == 0]


def maximal_zero_run_count(states: list[int]) -> int:
    """Number of maximal cyclic blocks of even states, counted by their 1->0 edges."""
    n = len(states)
    return sum(1 for i in range(n) if states[i] % 2 == 0 and states[i - 1] % 2 == 1)


def docket_rows(log: Log) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for A, K, D_prev in RUNGS:
        D = abs((1 << A) - 3**K)
        log.check(
            f"conductor rung (A,K)=({A},{K})",
            D % 2 == 1 and D >= 3 and math.gcd(D_prev, D) == 1,
            f"D=|2^{A}-3^{K}|={D}, D_prev={D_prev}",
        )
        inv_prev = pow(D_prev, -1, D)
        cosets: dict[int, tuple[int, int]] = {}
        for sigma in (1, -1):
            for beta in range(K + 1):
                anchor = (sigma * pow(3, beta, D) * inv_prev) % D
                orbit = borrow_orbit(anchor, D)
                cosets.setdefault(min(orbit), (sigma, anchor))

        for key, (sigma, anchor) in sorted(cosets.items()):
            states = borrow_orbit(anchor, D)
            n = len(states)

            # A: the walked section equals the modular section at every offset.
            modular = [(anchor * pow(2, -t, D)) % D for t in range(n)]
            log.check(
                f"orbit identity D={D} anchor={anchor}",
                modular == states,
                f"walked == <b*2^-t>_D at all {n} offsets, period={n}",
            )

            # B: predecessor lemma, then the census it implies.
            pred_ok = all(predecessor(states[(i + 1) % n], D) == states[i] for i in range(n))
            closers = sorted(run_closers_by_definition(states))
            odd_small = sorted(y for y in states if y % 2 == 1 and 2 * y < D)
            runs = maximal_zero_run_count(states)
            log.check(
                f"predecessor lemma D={D} anchor={anchor}",
                pred_ok,
                "pred(y) = 2y if 2y<D else 2y-D, verified cyclically",
            )
            log.check(
                f"census: closers == odd states with 2y<D  D={D} anchor={anchor}",
                closers == odd_small and len(closers) == runs,
                f"closers={len(closers)}, odd-below-half={len(odd_small)}, maximal runs={runs}",
            )

            # C: the parity bijection, and the counts the N3 table reports.
            evens = sorted(b for b in states if b % 2 == 0)
            below_half = sorted(b for b in states if 2 * b < D)
            log.check(
                f"parity bijection e -> e/2  D={D} anchor={anchor}",
                sorted(e // 2 for e in evens) == below_half,
                f"#even={len(evens)} == #below-half={len(below_half)}",
            )
            small = len(below_half)
            log.check(
                f"N3 separation D={D} anchor={anchor}",
                small != runs,
                f"small representatives={small} vs maximal zero-runs={runs}"
                f" (difference = even states below D/2 = {small - runs})",
            )
            rows.append(
                {
                    "A": A,
                    "K": K,
                    "D": D,
                    "sigma": sigma,
                    "anchor": anchor,
                    "coset_minimum": key,
                    "period": n,
                    "odd_states": n - len(evens),
                    "even_states": len(evens),
                    "small_representatives_below_half": small,
                    "maximal_zero_runs": runs,
                }
            )
    return rows


# ---------------------------------------------------------------------- leg D


def fast_section(anchor: int, t: int, D: int) -> int:
    """<anchor * 2^-t>_D by square-and-multiply; no walk."""
    return (anchor * pow(pow(2, -1, D), t, D)) % D


def floor_covariance(log: Log, rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Same typing, three floors, both truth values -- the executable kill."""
    out = []
    for row in rows:
        D, anchor, n = row["D"], row["anchor"], row["period"]
        states = borrow_orbit(anchor, D)
        minimum = min(states)
        trials = {
            "below_minimum": minimum,          # F = m(C): no state is < F
            "minimum_plus_one": minimum + 1,   # F = m(C)+1: exactly the minima violate
            HALF: (D + 1) // 2,
        }
        record: dict[str, Any] = {"D": D, "anchor": anchor, "coset_minimum": minimum}
        for label, F in trials.items():
            walked = [t for t in range(n) if states[t] < F]
            no_walk = [t for t in range(n) if fast_section(anchor, t, D) < F]
            log.check(
                f"verifier agrees with walk at F={F} ({label}) D={D} anchor={anchor}",
                walked == no_walk,
                f"|V|={len(no_walk)} accepted offsets out of {n}",
            )
            if no_walk:
                witness = no_walk[0]
                log.check(
                    f"witness re-checked without a walk, F={F} D={D} anchor={anchor}",
                    fast_section(anchor, witness, D) < F
                    and witness.bit_length() <= D.bit_length(),
                    f"j={witness}, |j|={witness.bit_length()} bits <= |D|={D.bit_length()} bits,"
                    f" section value={fast_section(anchor, witness, D)} < F={F}",
                )
            record[label] = {"floor": F, "violations": len(no_walk)}
        log.check(
            f"emptiness flips with the floor while the typing does not  D={D} anchor={anchor}",
            record["below_minimum"]["violations"] == 0
            and record["minimum_plus_one"]["violations"] > 0,
            f"F=m(C)={minimum}: V empty; F=m(C)+1: |V|="
            f"{record['minimum_plus_one']['violations']} -- identical verifier both times",
        )
        out.append(record)
    return out


# ---------------------------------------------------------------------- leg E


def pi1_normal_form(
    log: Log, name: str, matrix: Callable[[int], bool], search_bound: int, expected_true: bool
) -> dict[str, Any]:
    """Type a Pi-1 sentence 'for all x < B, matrix(x)' as emptiness of L = {x : not matrix(x)}.

    The construction is written once and applied to unrelated subject matters:
    the language, its poly-time membership test, and the emptiness equivalence
    are produced without ever consulting what the matrix means.
    """
    violations = [x for x in range(search_bound) if not matrix(x)]
    sentence_true = not violations
    log.check(
        f"normal form applies verbatim: {name}",
        sentence_true == expected_true,
        (
            f"L = {{x : not matrix(x)}}; sentence <=> L empty; "
            f"|L n [0,{search_bound})| = {len(violations)}"
            + (f", least witness x={violations[0]}" if violations else "")
        ),
    )
    return {
        "name": name,
        "sentence_true": sentence_true,
        "witness_count": len(violations),
        "least_witness": violations[0] if violations else None,
    }


def is_mersenne_prime_exponent_form(n: int) -> bool:
    """Matrix of the FALSE control: '2^n - 1 is prime' for every n >= 2."""
    m = (1 << (n + 2)) - 1
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


def fermat_restricted(index: int) -> bool:
    """Matrix of the TRUE control: no a^n + b^n = c^n with 1<=a,b,c<=12, 3<=n<=6."""
    span, base_n = 12, 3
    a = index % span + 1
    b = (index // span) % span + 1
    c = (index // (span * span)) % span + 1
    n = (index // (span**3)) + base_n
    return a**n + b**n != c**n


def window_fragment_matrix(D: int, anchor: int, F: int) -> Callable[[int], bool]:
    """Matrix of the corpus subject matter: the L568 window/floor predicate."""

    def matrix(t: int) -> bool:
        return fast_section(anchor, t, D) >= F

    return matrix


# ------------------------------------------------------------------------ main


def main() -> int:
    log = Log()
    print("== Leg A/B/C: independent docket re-derivation ==")
    rows = docket_rows(log)

    print("\n== Leg D: floor covariance kill ==")
    covariance = floor_covariance(log, rows)

    print("\n== Leg E: Pi-1 normal-form kill (subject-matter blindness) ==")
    d13 = next(r for r in rows if r["D"] == 13)
    states13 = borrow_orbit(d13["anchor"], 13)
    normal_forms = [
        pi1_normal_form(
            log,
            "FALSE control: 2^n - 1 prime for all n >= 2",
            is_mersenne_prime_exponent_form,
            40,
            expected_true=False,
        ),
        pi1_normal_form(
            log,
            "TRUE control: no Fermat triple with a,b,c <= 12, 3 <= n <= 6",
            fermat_restricted,
            12**3 * 4,
            expected_true=True,
        ),
        pi1_normal_form(
            log,
            "CORPUS: L568 window fragment at D=13, F = m(C)",
            window_fragment_matrix(13, d13["anchor"], min(states13)),
            d13["period"],
            expected_true=True,
        ),
        pi1_normal_form(
            log,
            "CORPUS: L568 window fragment at D=13, F = m(C)+1",
            window_fragment_matrix(13, d13["anchor"], min(states13) + 1),
            d13["period"],
            expected_true=False,
        ),
    ]
    log.check(
        "the NP-emptiness typing is subject-matter blind and truth-value blind",
        len({nf["sentence_true"] for nf in normal_forms}) == 2,
        "one construction, four Pi-1 sentences from three unrelated subject matters, "
        "both truth values -- the typing distinguishes none of them",
    )

    print("\n== Re-derived N3 table (rule, not artifact) ==")
    print("| D | sign | anchor | period | odd | even | small below half | maximal zero-runs |")
    print("|---:|:---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        print(
            f"| {r['D']} | {r['sigma']:+d} | {r['anchor']} | {r['period']} | {r['odd_states']} |"
            f" {r['even_states']} | {r['small_representatives_below_half']} |"
            f" {r['maximal_zero_runs']} |"
        )

    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "results.json").write_text(
        json.dumps(
            {
                "success": log.ok,
                "docket": rows,
                "floor_covariance": covariance,
                "pi1_normal_forms": normal_forms,
                "checks": log.rows,
                "limitations": [
                    "No windowed lower bound is proved or tested.",
                    "No hardness, completeness, or absence certificate is obtained.",
                    "The kills are covariance demonstrations, not impossibility theorems.",
                ],
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    print(f"\nWROTE {out_dir / 'results.json'}")
    print(f"OVERALL {'PASS' if log.ok else 'FAIL'} ({len(log.rows)} checks)")
    return 0 if log.ok else 1


if __name__ == "__main__":
    sys.exit(main())
