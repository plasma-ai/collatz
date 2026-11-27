"""Replay literal half-folds, complete reduced-class absence, and finite repair tests.

Run from the repository root with uv run --no-sync python -O and this path.
The declared finite domains are regenerated. No cached output is accepted.
These author checks do not prove the open ordinary-source supply assertion.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import above_fixed
import binary_halves
import class_checks
import empty_classes
import joined_halves
import normalizer
import reflected
import replay
from word_core import Cw, canon, prim


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def scalar_cycle(word, root, m, b):
    value = Fraction(root)
    phases = []
    for exponent in word:
        require(value > 0 and exponent >= 1, "positive literal cycle")
        require(value.numerator % 2 and value.denominator % 2, "odd rational phase")
        phases.append(value)
        value = (m * value + b) / (1 << exponent)
    require(value == Fraction(root), "complete literal seam")
    return phases


def literal_inputs(inputs):
    for w in inputs["sources"]:
        x = scalar_cycle(w["word"], w["phases"][0], 3, w["b"])
        require(x == w["phases"], "all retained source phases")
        require(len(set(x)) == len(x), "original primitive period")
    failures = [w for w in inputs["sources"] if w["b"] in (191, 125)]
    results = [replay.verify(w) for w in failures]
    require([w["bound"] for w in results] == [246, 6220], "certified exact minima")
    require(results[0]["splice_tests"] == 463 and not results[0]["splices"],
            "native191 actual-factor failure")
    require(len(results[1]["splices"]) == 16, "native125 marked actual factors")
    repaired = next(w for w in results[1]["splices"] if w["i"] == 7 and w["k"] == 3)
    require(repaired["word"] == [1, 1, 3] and repaired["root"] == 475,
            "retained changed-count repair")
    require(scalar_cycle([1, 1, 3], 475, 3, 125) == [475, 775, 1225],
            "repaired target every row and seam")
    for w in inputs["constant_height"]:
        x = scalar_cycle(w["e"], w["x"][0], w["m"], w["b"])
        require(x == w["x"], "normalizer source phases")
        _, y, f, D0 = normalizer.fold(w["m"], w["b"], w["e"], w["x"], w["H"])
        require([str(v) for v in y] == w["y"] and f == w["f"] and D0 == w["D0"],
                "normalizer retained mathematical values")
        require(scalar_cycle(f, y[0], w["m"], w["b"]) == y,
                "normalizer separate target replay")
    return results


def retained_slope():
    require((3 * 31 + 1) ** 5 >= 2 ** 8 * 31 ** 5, "slope lower endpoint")
    require((3 * 32 + 1) ** 5 < 2 ** 8 * 32 ** 5, "slope upper endpoint")
    lengths, traces = [], {}
    for start in range(1, 32, 2):
        value, trace = start, [start]
        for _ in range(1000):
            if value == 1:
                break
            numerator = 3 * value + 1
            valuation = (numerator & -numerator).bit_length() - 1
            value = numerator >> valuation
            trace.append(value)
        require(value == 1, "every possible minimum reaches one")
        lengths.append(len(trace) - 1)
        traces[start] = trace
    require(lengths == [0, 2, 1, 5, 6, 4, 2, 5, 3, 6, 1, 4, 7, 41, 5, 39],
            "retained complete trajectory lengths")
    return traces


def reflected_checks(inputs):
    results = []
    expected = {899: [0, 0, 0, 0], 647: [0, 0, 9, 15],
                727: [0, 0, 0, 15], 1015: [0, 0, 14, 15]}
    held = inputs["reflected_trace"]
    for source in inputs["sources"]:
        if source["b"] not in (125, 233):
            continue
        b, e, x = source["b"], source["word"], source["phases"]
        caps = [reflected.search(b, e, x, h) for h in range(1, 5)]
        require([len(v) for v in caps] == expected[x[0]], "complete reflected cap counts")
        for row in caps[-1]:
            y = scalar_cycle(row["word"], row["target"][0], 3, b)
            require(y == row["target"] and prim(row["word"]) < len(e),
                    "reflected target seam and original rank")
        if x[0] == 647:
            require(held in caps[-1], "source-only retained signed trace recovery")
            require(held["r"] == [1159, 1855, 2899, 4465, 3407, 5227, 7957, 6026],
                    "retained signed trace states")
            require(held["alpha"][0] == "-3397/699" and held["alpha"][-1] == "4096/699",
                    "signed reflected endpoint coefficients")
            require(Fraction(1 + Fraction(2) ** -2, 2) /
                    Fraction(1 + Fraction(2) ** -3, 2) == Fraction(10, 9),
                    "variable normalizer non-dyadic edge ratio")
        # Compare with the complete minimum census, including repeated words.
        if b == 233:
            roots = replay.bounded_class(source["k"], source["a"], b, source["bound"])
            classes = set()
            for root in roots:
                value, phases = root, []
                for _ in range(source["k"]):
                    phases.append(value)
                    numerator = 3 * value + b
                    value = numerator >> ((numerator & -numerator).bit_length() - 1)
                classes.add(canon(phases))
            require(classes == {canon(row["target"]) for row in caps[-1]},
                    "reflected cap four recovers every reduced cycle class")
        results.append(dict(b=b, root=x[0], caps=caps))
    return results


def polynomial_and_controls():
    result = dict(polynomial=class_checks.check_multiple(), clocks=class_checks.check_clock())
    require(result["polynomial"]["stats"] ==
            dict(words=1893, pairs=2310, negative_D=994, m5=947), "polynomial finite domain")
    e, f = [1, 3, 3], [1, 1, 5]
    pe, _ = class_checks.path(e)
    pf, _ = class_checks.path(f)
    require(pe == [0, 2, 4] and pf == [0, 4, 8], "rank-control path polynomials")
    require(class_checks.divide(pf, pe) == [1, 0, -1, 0, 1], "rank-control quotient")
    require(scalar_cycle(e, 17, 5, 1) == [17, 43, 27]
            and scalar_cycle(f, 13, 5, 1) == [13, 33, 83], "rank-control ordinary rows")
    for positive in (1, 5, 17):
        xs, es = class_checks.orbit(3, -1, positive)
        for i in range(len(es)):
            require(3 * (-xs[i]) + 1 == (1 << es[i]) * (-xs[(i + 1) % len(es)]),
                    "negative ordinary conjugate row and seam")
    return result


def family_checks():
    result = normalizer.check_family()
    require(result["counts"] == dict(primitive_sources=7234, coprime_normalizer=5155,
                                     nonintegral=1459, m3=3617, m5=3617, minus=622),
            "constant absolute height declared domain")
    return result


def population_checks():
    initial = class_checks.check_folds()
    require((len(initial["results"]), len(initial["failures"]), len(initial["skipped"]))
            == (45, 1, 3), "initial proportional-fold first test")
    populations = []
    for bounds, counts in (((301, 50, 120), (558525, 94)),
                           ((1001, 30, 200), (3639250, 200))):
        result = above_fixed.run(*bounds)
        require((result["seed_trials"], len(result["cycles"])) == counts,
                "above-fixed-point finite population")
        require(len(result["qualifying"]) == 5 and not result["skipped"],
                "complete qualifying checks in population")
        require([(w["b"], w["root"], len(w["base_cycles"]), len(w["splices"]))
                 for w in result["qualifying"]] ==
                [(13, 131, 7, 0), (125, 899, 0, 16), (233, 647, 15, 0),
                 (233, 727, 15, 0), (233, 1015, 15, 0)], "qualifying witness pin")
        populations.append(result)
    return dict(initial=initial, populations=populations)


def targeted_checks():
    result = empty_classes.run()
    require((len(result["rows"]), sum(not r["base_roots"] for r in result["rows"]),
             len(result["skipped"])) == (612, 344, 7), "targeted empty-class scope")
    require(result["counterexample"] is None and
            [(r["b"], r["root"], len(r["splices"])) for r in result["candidates"]]
            == [(125, 899, 16)], "empty-class actual-factor repair")
    return result


def join_checks():
    binary = binary_halves.run()
    require(len(binary) == 10 and all(row["offdiagonal_pairs"] == 0 for row in binary),
            "binary half-join declared scope")
    values = [c for s, c, mask in binary_halves.blocks(18) if s == 29]
    require(max(values) - min(values) > 17 * (2 ** 29 + 3 ** 18),
            "binary carry-width bound counterexample")
    ternary = joined_halves.run(3, 12, 3)
    require(ternary["counterexample"] is None and
            (sum(r["counts"]["primitive"] for r in ternary["rows"]),
             sum(r["counts"]["above_b"] for r in ternary["rows"]),
             sum(r["counts"]["foldless"] for r in ternary["rows"])) == (45, 44, 0),
            "ternary half-join declared scope")
    return dict(binary=binary, ternary=ternary)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    inputs = json.loads((HERE / "assets/witnesses.json").read_text())
    checker = Checker()
    legs = [("literal_inputs", lambda: literal_inputs(inputs)),
            ("retained_slope", retained_slope),
            ("polynomial_and_controls", polynomial_and_controls),
            ("constant_height", family_checks),
            ("reflected_clocks", lambda: reflected_checks(inputs)),
            ("native_populations", population_checks),
            ("empty_classes", targeted_checks),
            ("half_joins", join_checks)]
    with TemporaryDirectory(prefix="half-folds-", dir=args.outdir) as directory:
        for name, run in legs:
            capture, started = StringIO(), monotonic()
            print("checking " + name, flush=True)
            try:
                with redirect_stdout(capture):
                    result = run()
                (Path(directory) / (name + ".json")).write_text(json.dumps(result, indent=2))
                checker.check(name, True)
                print(f"{name}: {monotonic() - started:.2f}s", flush=True)
            except Exception as exc:
                checker.check(name, False, repr(exc))
                print(capture.getvalue())
                return checker.finish()
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
