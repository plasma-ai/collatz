"""Exact finite evidence for rectangular affine images and paid positive forms.

The default run checks every declared finite domain, including the retained
10007-bit periodic block with one defect. Integers, rational arithmetic and
FLINT decide obligations; decimal gains are diagnostics. This is author
evidence, not an enumeration proof about any infinite Collatz orbit.
"""
import json
import random
from pathlib import Path

from tools import Checker, evidence_parser
from util import algebra, balanced, binary, defect, defect_native, images, rank
from util.native import actual, source, words


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}

    def run(label, function):
        try:
            result = function()
        except (ArithmeticError, ValueError, RuntimeError, OSError) as error:
            checker.check(label + ": " + str(error), False)
        else:
            results[label] = result
            checker.check(label, True)

    def algebra_checks():
        for function in (algebra.tail_and_factor_checks, algebra.zero_run_checks,
                         algebra.controls, algebra.rectangular_rank_check,
                         algebra.weighted_rank_check):
            function()
        return "all five declared domains"

    def rank_checks():
        counts = rank.check()
        if counts != (2504, 1712, 446):
            raise ArithmeticError("incomplete finite rank domain")
        return counts

    def binary_checks():
        data = []
        n = 62
        for kind in ("iid", "defect", "thue"):
            eps = binary.get_eps(kind, 2*n+3, 0, n//2)
            for t in sorted({n//5, n//4, n//3, n//2, 2*n//3, 3*n//4, 9*n//10}):
                result = binary.trial(eps, n, t)
                if not result["terminal_unit_rows"]:
                    raise ArithmeticError("retained terminal-unit example absent")
                data.append({"kind": kind, **result})
        return data

    def image_checks():
        data = []
        n, count = 32, 136
        for kind in ("iid", "geometric", "actual27", "minus17", "five13", "mersenne"):
            q, carry = 3, 1
            if kind in ("actual27", "minus17", "five13", "mersenne"):
                original, q, carry = {"actual27": (27, 3, 1), "minus17": (17, 3, -1),
                                      "five13": (13, 5, 1), "mersenne": (17*2**40-1, 3, 1)}[kind]
                word, vs = actual(original, count, q, carry)
                value = vs[0]
            elif kind == "geometric":
                rng = random.Random(0)

                def geo():
                    z = 1
                    while rng.randrange(2):
                        z += 1
                    return z

                word = [(geo(), geo()) for _ in range(count)]
                value = source(word)
            else:
                word = words(kind, count, 0)
                value = source(word)
            for t in (8, 16, 24):
                result = images.trial(word, value, n, t, q, carry)
                if kind in ("minus17", "five13") and (result["image_rank"] != 1 or result["quadratic"] is not None):
                    raise ArithmeticError("native cycle control did not stay degenerate")
                data.append({"kind": kind, **result})
        return data

    def congruence_control():
        value, precision = 7, 64
        result = images.reduce_images([1, -value], [0, 1 << precision], precision, value)
        if result["source_zero_rows"] != 1:
            raise ArithmeticError("determinant-only counterexample lost its zero direction")
        return result

    path = Path(__file__).parent
    fixture = json.loads((path / "assets/defect_period.json").read_text())
    if fixture["period"] != 10007 or fixture["defect_index"] != 30021 or len(fixture["block"]) != 10007 or set(fixture["block"]) - {"0", "1"}:
        checker.check("literal defect fixture domain", False)
        return checker.finish()

    def defect_checks():
        result = defect.trial(10007, 0, True, list(map(int, fixture["block"])))
        if result.get("singular") or result.get("necessary_spanning_coefficient_bits") != 52344:
            raise ArithmeticError("required circulant direction absent")
        return result

    def native_checks():
        result = defect_native.check(fixture)
        if result != (60044, 210161, 210163, 237926):
            raise ArithmeticError("native witness domain or bit lengths changed")
        return result

    run("determinant identities and actual affine controls", algebra_checks)
    run("all small increment words and rectangular aspects", rank_checks)
    run("balanced determinant through order 1500", balanced.check)
    run("terminal native-prime predicates at 21 aspects", binary_checks)
    run("paid image pairs on 18 native conductor cases", image_checks)
    run("determinant-only congruence control", congruence_control)
    run("one-defect inverse, coefficient obstruction and image repair", defect_checks)
    run("all 60044 guards of one finite positive original", native_checks)
    output = path / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
