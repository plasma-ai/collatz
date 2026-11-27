"""Replay original paid-bank controls and finite paired-code repairs.

Run: uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/evidence/main.py
Default and --quick run the same complete finite checks, normally under one
minute and 2 GiB. Dependencies: Python standard library and tools.Checker.
Integer and Fraction arithmetic; clocks use integer comparisons, not floats.
Checks include all 26/62 paid members, three context lengths, seven odd
moduli, five inverse-price prefixes through eight blocks, exact shadow
cycles, original joins, and a projected-divisibility counterexample.
No positive infinite input, all-context classification, or price-floor
rigidity is inferred. The infinite deductions are in the written arguments.
Every obligation executes under python -O. Products go only to output/.
"""

import json
from itertools import product
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
JOBS = (
    ("bank_models", ["bank"], "paid_bank"),
    ("bank_models", ["local"], "local_rules"),
    ("bank_models", ["arithmetic"], "arithmetic_rules"),
    ("formal_floor", [], "formal_floor"),
    ("expanded_alphabet", [], "expanded_alphabet"),
    ("odd_state_alphabet", ["1", "3", "5", "9", "23"], "odd_state_alphabet_1_3_5_9_23"),
    ("odd_state_alphabet", ["27", "115"], "odd_state_alphabet_27_115"),
    ("paired_context", ["1", "2"], "paired_context_1_2"),
    ("paired_context", ["3"], "paired_context_3"),
    ("inverse_price", [], "inverse_price"),
    ("join_checks", [], "join_checks"),
    ("shadow_checks", [], "shadow_checks"),
)


def stable(value):
    """Timing is a disposable measurement, never a witness obligation."""
    if isinstance(value, dict):
        return {k: stable(v) for k, v in value.items() if k != "seconds"}
    if isinstance(value, list):
        return [stable(v) for v in value]
    return value


def carry(word):
    result = 0
    for j, bit in enumerate(word):
        if bit == "1":
            result = 3 * result + 2**j
    return result


def projection_check():
    witness = json.loads((HERE / "assets" / "projection.json").read_text())
    h, d0, u = (witness[k] for k in ("context", "loop_output_carry", "u"))
    if (h, d0, u) != (3, 211, 27355) or u % 128 == 0:
        raise RuntimeError("wrong projected-divisibility witness")
    modulus = 128**h
    inputs = ("1101110", "1110110")
    source_residues = [(-carry("".join(code)) * pow(243**h, -1, modulus)) % modulus
                       for code in product(inputs, repeat=h)]
    outputs = [carry("".join(bits)) for bits in product("01", repeat=7)
               if bits.count("1") == 5]
    allowed = {sum(243**(h-1-j) * 128**j * digits[j] for j in range(h)) % modulus
               for digits in product(outputs, repeat=h)}
    if len(allowed) != 21**h:
        raise RuntimeError("output carry domain collapsed")
    base = 243**h * pow(115, -1, modulus) * d0 % modulus
    coefficients = [(r + 287 * pow(115, -1, modulus)) % modulus for r in source_residues]

    def passes(parameter):
        return all((base - parameter * a) % modulus in allowed for a in coefficients)

    if not passes(u):
        raise RuntimeError("witness fails a required context")
    if passes(u + 1):
        raise RuntimeError("negative calibration unexpectedly passes")


def main():
    evidence_parser(__doc__ or "").parse_args()
    (HERE / "output").mkdir(exist_ok=True)
    checker = Checker()
    for script, arguments, name in JOBS:
        try:
            command = [sys.executable]
            if sys.flags.optimize:
                command.append("-O")
            command += [str(HERE / "util" / (script + ".py")), *arguments]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            if result.returncode:
                raise RuntimeError(result.stderr or result.stdout)
            actual = stable(json.loads((HERE / "output" / (name + ".json")).read_text()))
            expected = json.loads((HERE / "assets" / (name + ".json")).read_text())
            if actual != expected:
                raise RuntimeError("reconstructed exact data differ from retained witnesses")
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    try:
        projection_check()
    except Exception as error:
        checker.check("projected divisibility counterexample", False, str(error))
    else:
        checker.check("projected divisibility counterexample", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
