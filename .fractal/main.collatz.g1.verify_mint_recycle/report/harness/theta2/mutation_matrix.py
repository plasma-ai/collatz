#!/usr/bin/env python3
"""One external computed-result mutation for every remaining THETA2 leaf.

`audit_surfaces.py` covers the four aggregators and the three leaf scripts
whose exact reported results remain ungated.  This companion covers every
other named executable leaf.  A leaf counts as red when it exits nonzero or
prints a genuine FAIL/final nonzero failures marker; the surface aggregators'
propagation of such red leaves is exercised separately by `audit_surfaces.py`.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import shutil
import subprocess
import tempfile


PYTHON = "/Users/aturner/.pyenv/versions/plasma/bin/python3"


@dataclass(frozen=True)
class Case:
    name: str
    root: str
    script: str
    old: str
    new: str
    args: tuple[str, ...] = ()


CASES = (
    Case("L600 indep_post_tape", "l600", "indep_post_tape.py",
         "if parity_word(y, H) != w:", "if True:  # verifier mutation"),
    Case("L600 extended_post_tape", "l600", "extended_post_tape.py",
         "access = sum((n >> k) & 1", "access = 1 + sum((n >> k) & 1"),
    Case("L600 extended_post_tape3", "l600", "extended_post_tape3.py",
         "access = sum((n >> k) & 1", "access = 1 + sum((n >> k) & 1"),
    Case("L600 verifier reproduction", "l600", "verify/l600_reproduction.py",
         "assert residue & 1", "assert not (residue & 1)  # verifier mutation",
         ("--max-h", "8", "--boundary-max-n", "64")),
    Case("L600 verifier clearance", "l600", "verify/l600_clearance_refutation.py",
         "assert q % 4 == 1  # the fixed H=2 class q0=1 mod 4",
         "assert q % 4 == 3  # verifier mutation",
         ("--max-depth", "64")),
    Case("LIFTBIT grammar", "lift", "lift_bit_grammar_check.py",
         "wrong_parity_fires == all_prefixes", "wrong_parity_fires != all_prefixes",
         ("MUTATED.json",)),
    Case("LIFTBIT forced-window", "lift", "independent_forced_window_audit.py",
         "wrong_sigma_fires == prefixes", "wrong_sigma_fires != prefixes",
         ("MUTATED.json",)),
    Case("SURPLUS block-height", "surplus", "block_height_check.py",
         '"exact_threshold_certificate_2_pow_8_gt_3_pow_5": 2**8 > 3**5',
         '"exact_threshold_certificate_2_pow_8_gt_3_pow_5": 2**8 < 3**5',
         ("MUTATED.json",)),
    Case("SURPLUS strata", "surplus", "strata_and_rays.py",
         "grow = all(mins[lvls[i]] < mins[lvls[i + 1]]",
         "grow = False and all(mins[lvls[i]] < mins[lvls[i + 1]]"),
    Case("SURPLUS mantissa", "surplus", "mantissa_identity.py",
         "if Phi > 3 * (Mw + 1):", "if True or Phi > 3 * (Mw + 1):"),
    Case("SURPLUS virtual lock", "surplus", "virtual_lock.py",
         "ratio_hi <= 2 and ratio_lo < Fraction(1, 10)",
         "False and ratio_hi <= 2 and ratio_lo < Fraction(1, 10)"),
    Case("THETA probe", "theta", "util/probe.py",
         'integrity = {\n        "nu_equals_original_mod_2K": seed == original',
         'integrity = {\n        "nu_equals_original_mod_2K": False and seed == original',
         ("--output", "MUTATED.json")),
    Case("THETA deep probe", "theta", "util/deep_probe.py",
         '"all_64_collapses_exact": all(',
         '"all_64_collapses_exact": False and all(',
         ("--output", "MUTATED.json")),
    Case("THETA audit forms", "theta", "util/audit_forms.py",
         '"all_15_linear_forms_equal_direct_I": all(',
         '"all_15_linear_forms_equal_direct_I": False and all(',
         ("--output", "MUTATED.json")),
    Case("THETA literature window", "theta", "util/literature_window.py",
         '"window_condition_fails_for_this_parameter_instance": endpoint < target',
         '"window_condition_fails_for_this_parameter_instance": False and endpoint < target',
         ("--output", "MUTATED.json")),
)


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f"anchor count {text.count(old)} in {path}: {old!r}")
    path.write_text(text.replace(old, new))


def visibly_red(returncode: int, output: str) -> bool:
    if returncode != 0:
        return True
    lines = output.splitlines()
    if any(line.lstrip().startswith(("FAIL ", "FAIL:")) for line in lines):
        return True
    markers = [line for line in lines if "FAILURES=" in line]
    return bool(markers and not markers[-1].rstrip().endswith("FAILURES=0"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", type=Path, required=True)
    args = parser.parse_args()
    frozen = args.frozen_root.resolve()
    roots = {
        "l600": frozen / "math/g1_tower/L600_post_tape_universality/evidence",
        "lift": frozen / "math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record/evidence",
        "surplus": frozen / "math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/evidence",
        "theta": frozen / "math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality/evidence",
    }
    failed = 0
    with tempfile.TemporaryDirectory(prefix="theta2_mutation_matrix_") as td:
        temp = Path(td)
        for index, case in enumerate(CASES):
            work = temp / f"case_{index}"
            shutil.copytree(roots[case.root], work)
            script = work / case.script
            replace_once(script, case.old, case.new)
            proc = subprocess.run(
                ["nice", "-n", "15", PYTHON, str(script), *case.args],
                cwd=work,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=180,
            )
            red = visibly_red(proc.returncode, proc.stdout)
            print(
                ("PASS " if red else "FAIL ") + case.name +
                f" mutation goes red -- rc={proc.returncode}"
            )
            failed += not red
    print(f"THETA2 MUTATION MATRIX: cases={len(CASES)} failures={failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
