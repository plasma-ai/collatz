#!/usr/bin/env python3
"""Exact finite probe of the proposed L581 band form (U).

For a parity word w, A(N)=3^O(N)/2^N.  At every band time
2^W < A(N) <= 2^(W+1), put

    J_N = {j<N : w_j=1 and A(j)<=2^W},
    nu(N) = #{j<N : w_j=1 and A(j)<A(N)}.

The local heart of (U) is J_N subset of the supercritical indices, hence
nu(N)>=|J_N| and S(N)>nu(N)/3.  This script checks that exact implication,
plus the factor-two crossing lemma, exhaustively on all words of a bounded
length.  It also makes the two requested controls executable:

* a half-bit landing band is jumpable;
* without the divergent/distinct-value input, the periodic word (10)^inf has
  cofinally tame times but only finitely many increment-band times.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def A_seq(word: list[int]) -> list[Fraction]:
    out = [Fraction(1)]
    odd = 0
    for N, bit in enumerate(word, start=1):
        odd += bit
        out.append(Fraction(3**odd, 2**N))
    return out


def local_data(word: list[int], A: list[Fraction], N: int) -> tuple[int, int, Fraction]:
    j_count = 0
    nu = 0
    S = Fraction(0)
    # W-dependent J is computed in the caller; return only nu and S here.
    for j in range(N):
        if word[j] and A[j] < A[N]:
            nu += 1
            S += A[N] / (3 * A[j])
    return j_count, nu, S


def above_sqrt2(x: Fraction) -> bool:
    return x > 0 and x * x > 2


def at_most_sqrt2(x: Fraction) -> bool:
    return x >= 0 and x * x <= 2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--word-length", type=int, required=True)
    ap.add_argument("--W-max", type=int, required=True)
    ap.add_argument("--periodic-length", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    L = args.word_length
    if not (1 <= L <= 22):
        raise SystemExit("word-length must lie in [1,22]")

    checks = {
        "band_J_subset_supercritical": True,
        "band_nu_lower_bound": True,
        "band_S_strict_lower_bound": True,
        "factor_two_crossing": True,
    }
    controls = {
        "half_bit_band_is_jumpable": False,
        "periodic_10_shows_divergence_input_load_bearing": False,
    }
    counts = {
        "words": 2**L,
        "endpoints": 0,
        "band_endpoints": 0,
        "crossings": 0,
        "J_elements_at_band_endpoints": 0,
    }
    failures: list[dict[str, object]] = []
    narrow_witness: dict[str, object] | None = None

    for mask in range(2**L):
        word = [(mask >> j) & 1 for j in range(L)]
        A = A_seq(word)
        for W in range(args.W_max + 1):
            lo, hi = Fraction(2**W), Fraction(2 ** (W + 1))
            for N in range(1, L + 1):
                counts["endpoints"] += 1
                if not (lo < A[N] <= hi):
                    continue
                counts["band_endpoints"] += 1
                J = [
                    j for j in range(N)
                    if word[j] == 1 and A[j] <= lo
                ]
                _, nu, S = local_data(word, A, N)
                counts["J_elements_at_band_endpoints"] += len(J)
                subset = all(A[j] < A[N] for j in J)
                checks["band_J_subset_supercritical"] &= subset
                checks["band_nu_lower_bound"] &= nu >= len(J)
                checks["band_S_strict_lower_bound"] &= (
                    S > Fraction(nu, 3) if nu else S == 0
                )
                if (
                    not subset
                    or nu < len(J)
                    or (nu and not S > Fraction(nu, 3))
                    or (not nu and S != 0)
                ) and len(failures) < 20:
                    failures.append(
                        {"kind": "band", "mask": mask, "W": W, "N": N,
                         "A": str(A[N]), "J": len(J), "nu": nu, "S": str(S)}
                    )

            # Exhaustive factor-two crossing check.
            for n1 in range(L + 1):
                if A[n1] <= hi:
                    continue
                for n2 in range(n1 + 1, L + 1):
                    if A[n2] <= lo:
                        counts["crossings"] += 1
                        landed = any(lo < A[t] <= hi for t in range(n1 + 1, n2 + 1))
                        if not landed:
                            checks["factor_two_crossing"] = False
                            if len(failures) < 20:
                                failures.append(
                                    {"kind": "crossing", "mask": mask, "W": W,
                                     "n1": n1, "n2": n2}
                                )
                        break

        # Half-bit mutation, at W=0.  Compare squares to avoid irrational
        # arithmetic.  The word [1,0] supplies the minimal witness.
        for n1 in range(L + 1):
            if not above_sqrt2(A[n1]):
                continue
            for n2 in range(n1 + 1, L + 1):
                if A[n2] <= 1:
                    landed = any(
                        Fraction(1) < A[t] and at_most_sqrt2(A[t])
                        for t in range(n1 + 1, n2 + 1)
                    )
                    if not landed:
                        controls["half_bit_band_is_jumpable"] = True
                        if narrow_witness is None:
                            narrow_witness = {
                                "mask": mask,
                                "word": word,
                                "n1": n1,
                                "n2": n2,
                                "A_n1": str(A[n1]),
                                "A_n2": str(A[n2]),
                            }
                    break

    # Exact finite certificate for the structural periodic counterexample.
    # For w=(10)^infinity, A(2k)=(3/4)^k -> 0 and
    # A(2k+1)=(3/2)(3/4)^k -> 0.  Thus T_0 is cofinite while the band
    # (1,2] is finite.  The long prefix checks the stated closed forms.
    P = args.periodic_length
    periodic = [1, 0] * ((P + 1) // 2)
    periodic = periodic[:P]
    Ap = A_seq(periodic)
    closed_form_ok = True
    for k in range(P // 2 + 1):
        if 2 * k <= P:
            closed_form_ok &= Ap[2 * k] == Fraction(3**k, 4**k)
        if 2 * k + 1 <= P:
            closed_form_ok &= Ap[2 * k + 1] == Fraction(3 ** (k + 1), 2 * 4**k)
    tame_tail = all(Ap[n] <= 1 for n in range(20, P + 1))
    band_times = [n for n in range(1, P + 1) if 1 < Ap[n] <= 2]
    finite_band_visible = bool(band_times) and max(band_times) < 20
    controls["periodic_10_shows_divergence_input_load_bearing"] = (
        closed_form_ok and tame_tail and finite_band_visible
    )

    checks["domain_nonempty"] = (
        counts["band_endpoints"] > 10_000 and counts["crossings"] > 1_000
    )
    ok = all(checks.values()) and all(controls.values())
    out = {
        "formulation": "At factor-two increment-band times, all prior odd "
        "W-tame indices are supercritical, so nu>=|J| and S>nu/3.",
        "bounds": {
            "word_length": L,
            "W_range": [0, args.W_max],
            "periodic_length": P,
        },
        "checks": checks,
        "mutation_controls": controls,
        "counts": counts,
        "half_bit_mutation_witness": narrow_witness,
        "periodic_10_control": {
            "closed_forms_exact": closed_form_ok,
            "T0_tail_from_20": tame_tail,
            "band_times_in_prefix": band_times,
        },
        "failures": failures,
        "all_pass": ok,
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    for name, fired in controls.items():
        print(f"{'PASS' if fired else 'FAIL'} mutation {name}")
    print("COUNTS", json.dumps(counts, sort_keys=True))
    print("HALF_BIT_WITNESS", json.dumps(narrow_witness, sort_keys=True))
    print("PERIODIC_CONTROL", json.dumps(out["periodic_10_control"], sort_keys=True))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
