#!/usr/bin/env python3
"""Exact certificate for candidate corollary N24.2.

The script checks the algebraic constants, the sharp exponent certificate,
the boundary lower bound used in the inversion, and a synthetic positive
control that forces the additive n_4078 term to be present.  Every decision is
integer/rational.  Output is written only below --out-dir.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

R = Fraction(3, 2)
sys.set_int_max_str_digits(0)
LAM = Fraction(199, 200)
Q = R * LAM
A = Fraction(796, 197)
K0 = 4078


def boundary(count: int) -> list[int]:
    out = [1]
    while len(out) < count:
        out.append((3 * out[-1] + 1) // 2)
    return out


def shortcut(x: int) -> int:
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


MUTATIONS = {
    "exponent_80": "EXPONENT_81_SHARP",
    "wrong_reciprocal": "INVERSION_CONSTANT_EXACT",
    "drop_additive": "ADDITIVE_CONSTANT_POSITIVE_CONTROL",
}


def rat_meta(x: Fraction) -> dict[str, object]:
    """Compact, reproducible description without dumping 10k-digit fractions."""
    raw = f"{x.numerator}/{x.denominator}".encode()
    return {
        "numerator_bits": x.numerator.bit_length(),
        "denominator_bits": x.denominator.bit_length(),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def build(mutation: str | None) -> tuple[dict[str, bool], dict]:
    vals = boundary(K0 + 40)
    n0 = vals[K0 - 1]
    exponent = 80 if mutation == "exponent_80" else 81
    reciprocal = Fraction(197, 398) if mutation == "wrong_reciprocal" else 1 / A
    additive = 0 if mutation == "drop_additive" else n0

    sharp = (Fraction(200, 199) ** 80 < R < Fraction(200, 199) ** exponent)
    derived_A = Fraction(4, 3) * Q / (Q - 1)
    constants = Q == Fraction(597, 400) and A == derived_A == Fraction(796, 197)
    inverse = reciprocal * A == 1
    boundary_lower = all(Fraction(vals[k - 1]) >= R ** (k - 1)
                         for k in range(K0, K0 + 32))

    # Synthetic positive control: an admissible count at the exact stated
    # N24.1 budget consists of the compulsory low prefix plus the exponential
    # tail.  Rebuilding with additive=0 must fail this named predicate.
    k = K0 + 9
    tail = (A * Q ** k).numerator // (A * Q ** k).denominator
    synthetic_count = n0 + tail
    rebuilt_budget = Fraction(additive) + A * Q ** k
    additive_control = synthetic_count <= rebuilt_budget

    # The inversion is checked in its exact pre-power form over several K:
    # count - n0 <= A q^K iff reciprocal*(count-n0) <= q^K.
    inversion = True
    inversion_rows = []
    for kk in range(K0, K0 + 24):
        budget = A * Q ** kk
        count_minus = budget.numerator // budget.denominator
        lhs = reciprocal * count_minus
        ok = lhs <= Q ** kk
        inversion &= ok
        inversion_rows.append({"K": kk, "ok": ok})

    terminal = [1]
    for _ in range(20):
        terminal.append(shortcut(terminal[-1]))
    terminal_rejects = terminal == [1, 2] * 10 + [1] and max(terminal) == 2

    predicates = {
        "N24_CONSTANTS_EXACT": constants,
        "EXPONENT_81_SHARP": sharp,
        "INVERSION_CONSTANT_EXACT": inverse,
        "BOUNDARY_LOWER_R_K_MINUS_ONE": boundary_lower,
        "ADDITIVE_CONSTANT_POSITIVE_CONTROL": additive_control,
        "EXACT_INVERSION_GRID": inversion,
        "TERMINAL_CYCLE_REJECTS_UNCONDITIONAL_FORM": terminal_rejects,
    }
    details = {
        "mutation": mutation,
        "n_4078": str(n0),
        "q": str(Q),
        "A": str(A),
        "derived_A": str(derived_A),
        "reciprocal": str(reciprocal),
        "exponent": exponent,
        "synthetic": {
            "K": k,
            "count": str(synthetic_count),
            "rebuilt_budget": rat_meta(rebuilt_budget),
        },
        "inversion_rows": inversion_rows,
        "terminal_prefix": terminal,
    }
    return predicates, details


def run_mutations(script: Path, out: Path) -> tuple[dict[str, bool], list[dict]]:
    ps = {}
    receipts = []
    for mut, named in MUTATIONS.items():
        dest = out / "mutations" / mut
        cp = subprocess.run(
            [sys.executable, str(script), "--out-dir", str(dest),
             "--internal-mutation", mut, "--no-mutations"],
            text=True, capture_output=True, check=False,
        )
        result_path = dest / "result.json"
        result = json.loads(result_path.read_text()) if result_path.exists() else {}
        observed = result.get("predicates", {}).get(named)
        fired = cp.returncode != 0 and observed is False
        ps[f"MUTATION_{mut.upper()}_FIRES_{named}"] = fired
        receipts.append({"mutation": mut, "named_predicate": named,
                         "observed": observed, "returncode": cp.returncode,
                         "fired": fired})
    return ps, receipts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path,
                    default=Path(__file__).with_name("output_running_max"))
    ap.add_argument("--internal-mutation", choices=sorted(MUTATIONS))
    ap.add_argument("--no-mutations", action="store_true")
    ns = ap.parse_args()
    ns.out_dir.mkdir(parents=True, exist_ok=True)
    predicates, details = build(ns.internal_mutation)
    receipts = []
    if ns.internal_mutation is None and not ns.no_mutations:
        p, receipts = run_mutations(Path(__file__).resolve(), ns.out_dir)
        predicates.update(p)
    result = {"predicates": predicates, "details": details,
              "mutation_receipts": receipts}
    (ns.out_dir / "result.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n")
    failed = sorted(k for k, v in predicates.items() if not v)
    print(json.dumps({"status": "PASS" if not failed else "FAIL",
                      "predicate_count": len(predicates), "failed": failed},
                     sort_keys=True))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
