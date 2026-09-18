#!/usr/bin/env python3
"""Planted-control attack on the L325 author evidence.

Copies the frozen evidence/main.py into a temporary directory, plants one
deliberate error per variant (a wrong formula the corresponding check is
supposed to police), runs each variant in --quick mode with the repository
root on the path, and records whether the harness exits nonzero. A variant
that still exits 0 exposes a leg with no failing input.
"""

import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve()
EVIDENCE = HERE.parents[2]
WORKTREE = str(HERE.parents[8])
WORK = pathlib.Path(tempfile.mkdtemp(prefix="L325_planted_"))

source = (EVIDENCE / "main.py").read_text()

# (name, old, new, legs expected to fail); every occurrence of old is replaced
PLANTS = [
    (
        "P1_mod3_swapped_parity",
        "expected = 1 if valuations[j - 1] % 2 == 0 else 2",
        "expected = 2 if valuations[j - 1] % 2 == 0 else 1",
        "checks 1 and 2",
    ),
    (
        "P2_I1_wrong_power_of_3",
        "if Fraction(2**e * points[p]) != Fraction(3**p) * seed * product:",
        "if Fraction(2**e * points[p]) != Fraction(3 ** (p + 1)) * seed * product:",
        "check 3 (I1)",
    ),
    (
        "P3_I2_wrong_denominator",
        "if y_p != seed + ratio_sum / 3 or y_p <= y_prev:",
        "if y_p != seed + ratio_sum / 2 or y_p <= y_prev:",
        "check 3 (I2)",
    ),
    (
        "P4_pointwise_constant_6_over_7",
        "if t - t * t / 2 - Fraction(5, 6) * t != t * (1 - 3 * t) / 6:",
        "if t - t * t / 2 - Fraction(6, 7) * t < 0:",
        "check 4 (fails at t near 1/3 where t - t^2/2 < 6t/7)",
    ),
    (
        "P5_bracket_lower_bound_not_halved",
        "lower = sum(Fraction(count, 2 ** (j + 1)) for j, count in blocks.items())",
        "lower = sum(Fraction(count, 2**j) for j, count in blocks.items())",
        "check 5 (lower == upper, strict < fails)",
    ),
    (
        "P6_ledger_wrong_power_of_2",
        "Fraction(trajectory[k] * 2**n_steps)",
        "Fraction(trajectory[k] * 2 ** (n_steps + 1))",
        "check 6 ledger",
    ),
    (
        "P7_tame_bound_halved",
        "if trajectory[k] > trajectory[s0] * 2**w * p_win:",
        "if trajectory[k] > trajectory[s0] * 2 ** (w - 1) * p_win:",
        "check 6 tame bound (if any sampled tame k sits in the top half)",
    ),
    (
        "P8_tame_definition_loosened",
        "if 3**o_k <= 2 ** (n_steps + w):  # k is W-tame",
        "if 3**o_k <= 2 ** (n_steps + w + 3):  # k is W-tame",
        "check 6 tame bound (non-tame k admitted)",
    ),
]

results = []
for name, old, new, note in PLANTS:
    assert source.count(old) >= 1, (name, source.count(old))
    variant = source.replace(old, new)
    path = WORK / f"{name}.py"
    path.write_text(variant)
    proc = subprocess.run(
        [sys.executable, str(path), "--quick"],
        cwd=str(WORK),
        env={"PYTHONPATH": WORKTREE, "PYTHONDONTWRITEBYTECODE": "1", "PATH": "/usr/bin:/bin"},
        capture_output=True,
        text=True,
    )
    failing = [line.strip() for line in proc.stdout.splitlines() if "[FAIL]" in line]
    results.append((name, proc.returncode, failing, note))

print("planted variant                         exit  failing legs")
all_caught = True
for name, code, failing, note in results:
    caught = code != 0
    all_caught &= caught
    print(f"{name:40s} {code:>4}  {'; '.join(failing) if failing else '(none)'}")
    print(f"{'':40s}       expected: {note}")
print()
print("EVERY PLANT CAUGHT" if all_caught else "SOME PLANT PASSED THE HARNESS")
sys.exit(0 if all_caught else 1)
