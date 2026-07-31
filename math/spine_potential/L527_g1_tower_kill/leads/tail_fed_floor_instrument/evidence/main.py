#!/usr/bin/env python3
"""Evidence leg for the tail_fed_floor_instrument lead (tier 0).

Runs the nine checkers beside this driver and requires every one to
exit 0 with zero FAIL lines, the recorded check-count floor, and every required
named check present:

  floor_tape_probe.py    the FLOOR-to-tape interface, the critical c=1/c=2 pair,
                         and the complete (8,5) and (19,12) prefix censuses
  adversarial_audit.py   a structurally separate re-derivation of the same
                         claims, including the reverse seed-to-parity census
  independent_check.py   a third, independently authored checker: (FT) from
                         L601's cylinder recursion, the w_c schedule from its
                         defining floor, H1 from L577(A)/(E), and both censuses
                         in the forward AND reverse directions
  new_work.py            the obstruction record: bounded-distortion equivalence,
                         the effective Abel-Dini ceiling, the Diophantine
                         quality gap, and the band separation against the
                         AP-ramp lane
  sparse_liouville_witness.py
                         the sparse 110/101 witness: a valid parity word whose
                         natural partial sums all satisfy (VII) while its real
                         Bernstein value is Liouville via periodic-tail
                         approximants (exact reduced denominators and
                         cross-multiplied bounds)
  mutation_control.py    plants six content mutations on scratch copies of the
                         two structurally independent checkers and requires each
                         to exit nonzero at its named check
  cross_place_identity.py
                         exact Fraction/divisibility checks for (VII″) and the
                         one-object identity
  growing_run_periodization_counterexample.py
                         exact recurrence and inequality audit for (VII‴)
  compression_and_carry.py
                         exact checks for (IX): the clause-(IV) bracket and
                         carry price, compression ratios on both Liouville
                         witnesses (no cancellation at either), the
                         all-ones-period bound, and the Delta >= 3 triangle
                         threshold

Exit-determining: any missing required check, any FAIL line, any nonzero child
exit, or a check count below the recorded floor makes this driver exit nonzero.

Deterministic, stdlib only; every load-bearing comparison is exact (floats
appear only in report strings and two wide-margin sanity guards in
new_work.py). Mutation scratch copies go to a system temp directory, never
under this tree. Full run is the default and executes all nine
checkers; it may take several minutes depending on the environment. No
environment-independent runtime ceiling is asserted.

Usage:  main.py [output_dir]
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent

# module -> (minimum number of named checks, substrings that MUST appear)
MODULES: dict[str, tuple[int, tuple[str, ...]]] = {
    "floor_tape_probe.py": (
        200,
        (
            "critical_c1_ratio_and_series_bounds",
            "critical_c2_ratio_and_series_bounds",
            "critical_classification_threshold",
            "weld_bijection_A19",
            "weld_known_249944",
            "period_110_sign_control",
        ),
    ),
    "adversarial_audit.py": (
        250,
        (
            "audit_reverse_weld_count",
        ),
    ),
    "independent_check.py": (
        38,
        (
            "A_FT_identity",
            "B_block_minimum",
            "C1_RB_bracket",
            "C2_RB_bracket",
            "E1_clearance_grows",
            "E2_clearance_grows",
            "D_c1_lower_bound_is_harmonic",
            "D_c2_upper_bound_is_p2",
            "F_finite_change_invariance",
            "I_grafts_stay_in_class",
            "G_sheet_matches_summary_8",
            "G_sheet_matches_summary_19",
            "G_forward_equals_reverse_19",
            "H_twin_sign_110",
        ),
    ),
    "new_work.py": (
        11,
        (
            "N2_cylinder_identity",
            "N2e_abel_dini",
            "N3_denominator_exact",
            "N3_quality_gap",
            "N3_liouville_margin",
            "N4_ap_ramp_exponential",
            "N4_critical_polynomial",
            "N4_constant_gaps_force_comfortable",
            "N5_two_adic_is_a_bijection",
            "N5_two_adic_carries_no_inequality",
        ),
    ),
    "sparse_liouville_witness.py": (
        12,
        (
            "W2_valid_word",
            "W3_vii_denominator_exact",
            "W3_vii_tail_bound",
            "W4_reduced_denominator_j1",
            "W4_reduced_denominator_j2",
            "W5_liouville_bound_j1",
            "W5_liouville_bound_j2",
            "W6_all_j_coefficient",
        ),
    ),
    "mutation_control.py": (
        6,
        (
            "VERDICT ALL MUTATIONS CAUGHT",
        ),
    ),
    "cross_place_identity.py": (
        1,
        (
            "CROSS_PLACE_IDENTITY=PASS",
        ),
    ),
    "growing_run_periodization_counterexample.py": (
        1,
        (
            "GROWING_RUN_PERIODIZATION_COUNTEREXAMPLE=PASS",
        ),
    ),
    "compression_and_carry.py": (
        18,
        (
            "N1a page clause (IV)'s exact bracket",
            "N1c carry lower bound grows linearly",
            "N2a compression bound kappa(v) <= m+1",
            "N2f NO cancellation",
            "N3a on the page's critical word every anchor is pd",
            "N5c the route only becomes arithmetically possible from Delta >= 3",
        ),
    ),
}

PASS_RE = re.compile(r"^PASS ", re.MULTILINE)
FAIL_RE = re.compile(r"^(FAIL|ERROR)\b", re.MULTILINE)


def main() -> int:
    out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "output"
    out.mkdir(parents=True, exist_ok=True)

    problems: list[str] = []
    for module, (floor, required) in MODULES.items():
        # mutant scratch copies never land under the committable output tree
        dest = (Path(tempfile.mkdtemp(prefix="mutation_scratch_"))
                if module == "mutation_control.py" else out / module[:-3])
        if module == "compression_and_carry.py":
            cmd = [sys.executable, str(HERE / module), str(dest)]
        elif module in {
            "cross_place_identity.py",
            "growing_run_periodization_counterexample.py",
        }:
            cmd = [sys.executable, str(HERE / module),
                   str(dest / f"{module[:-3]}.json")]
        else:
            cmd = [sys.executable, str(HERE / module),
                   "--output-dir", str(dest)]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        log = proc.stdout + proc.stderr
        (out / f"{module}.log").write_text(log)

        npass = len(PASS_RE.findall(log))
        nfail = len(FAIL_RE.findall(log))
        missing = [name for name in required if name not in log]

        if proc.returncode != 0:
            problems.append(f"{module}: exit {proc.returncode}")
        if nfail:
            problems.append(f"{module}: {nfail} FAIL/ERROR line(s)")
        if npass < floor:
            problems.append(f"{module}: {npass} PASS lines, floor is {floor}")
        if missing:
            problems.append(f"{module}: missing required check(s) {missing}")

        print(f"{module}: exit {proc.returncode}, {npass} PASS, {nfail} FAIL, "
              f"{len(required) - len(missing)}/{len(required)} required checks present")

    print()
    if problems:
        for p in problems:
            print(f"PROBLEM {p}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS — nine checkers green, all required checks present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
