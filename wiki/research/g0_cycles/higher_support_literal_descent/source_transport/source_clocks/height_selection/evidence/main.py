"""Replay source-only height selection, its counterexamples, and rank repairs.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py

Exact integer, Fraction, and SymPy rational arithmetic; no floating-point
premises. All source words and finite bounds are in the local implementations.
Every run regenerates the constructor outputs in a fresh temporary directory
before the separate arithmetic replay. Typical runtime is several minutes.
The evidence index states each finite scope; no universal supplier is tested.
"""

from contextlib import redirect_stdout
from fractions import Fraction
from importlib import import_module
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))


def check_results(checker, output):
    def read(name):
        return json.loads((output / (name + ".json")).read_text())

    from rounding_graphs import canon, carry, cycle, need
    from rotation_exchange import profiles, word
    from minimum_constructor import relation

    scope = read("certificate_scope")
    checker.check(
        "complete small termwise comparison",
        all(not row["nonrotation_groups"] for row in scope["termwise"]),
    )
    replay = read("replay_heights")
    checker.check("full height replay domain", replay["replayed_branch_targets"] == 319)
    checker.check(
        "conditional radius census",
        replay["radius_sources"] == 3506
        and replay["radius_nonleast_native"] == 3481
        and replay["radius_histogram"] == {"0": 3289, "1": 192},
    )
    hard = read("native_obstruction")[1]
    checker.check(
        "complete hard-control lower class",
        hard["min_height_oscillation"] == 3 and len(hard["all_lower_targets"]) == 1,
    )
    narrow, wide = hard["source_only_constructions"]
    checker.check(
        "radius one residue failure",
        (narrow["left"], narrow["right"], narrow["joined"]) == (315, 1989, 0),
    )
    checker.check(
        "radius two exact repair",
        (
            wide["left"],
            wide["right"],
            wide["joined"],
            wide["positive_words"],
            wide["rotations"],
            len(wide["hits"]),
        )
        == (1276, 20005, 33, 12, 6, 1),
    )
    exchanges = {row["name"]: row for row in read("rotation_exchange")}
    checker.check(
        "bounded packet obstruction",
        all(
            not exchanges[name]["hits"] and exchanges[name]["counts"]["pairs"] == count
            for name, count in (
                ("retainedQ13", 525),
                ("retainedQ1", 525),
                ("hard5", 680),
            )
        ),
    )
    minimum = {row["name"]: row for row in read("minimum_constructor")}
    retained = minimum["retainedQ13"]
    checker.check(
        "balanced retained envelope scope",
        (
            retained["subsets"],
            retained["distinct_profiles"],
            retained["admitted"],
            len(retained["hits"]),
        )
        == (32767, 2355, 12, 3),
    )
    checker.check(
        "balanced retained ordinary failure", minimum["retainedQ1"]["admitted"] == 0
    )
    native = minimum["hard5"]
    checker.check(
        "balanced native envelope scope",
        (
            native["subsets"],
            native["distinct_profiles"],
            native["admitted"],
            native["rotations"],
            len(native["hits"]),
        )
        == (131071, 3648, 17, 17, 0),
    )
    positive = read("positive_majorants")
    checker.check(
        "positive covers strictly extend minima",
        not positive[0]["rank_certified"]
        and positive[1]["rank_certified"]
        and positive[2]["rank_certified"],
    )
    signed = read("signed_majorants")[0]
    checker.check(
        "signed hard-control repair",
        signed["precision"] == 7
        and signed["negative_coefficients"] == 6
        and Fraction(signed["largest_bound"]) == Fraction(182203, 64),
    )
    combined = {row["name"]: row for row in read("certified_join")}
    success = {name for name, row in combined.items() if "stop" not in row}
    checker.check(
        "source-only combined constructor scope",
        success == {"hard5_W2", "retainedQ13", "five13", "offset59nonleast"},
    )
    checker.check(
        "combined native source bound",
        Fraction(combined["hard5_W2"]["cover"]["largest_bound"]) == Fraction(12429, 4),
    )

    # Directly retain the four-original-phase certificate, including its
    # source-only support selection and every literal target edge.
    source = (1,) * 12 + (2, 3, 7)
    pp = profiles(source)
    support = (0, 2, 5, 7, 10, 12)
    h = tuple(min(pp[j][i] for j in support) for i in range(15))
    hh = tuple(t - min(h) for t in h)
    need(
        hh == (0, 1, 1, 2, 3, 3, 4, 4, 5, 6, 6, 7, 7, 7, 6), "retained envelope heights"
    )
    v = word(source, hh)
    need(v == (2, 1, 2, 2, 1) * 3, "retained primitive literal word")
    need(carry(v) == 90594605 == 485 * 186793, "cancelled retained prime")
    xs, ys = cycle(source), cycle(v)
    need(
        ys == [Fraction(n, 13) for n in (485, 367, 557, 421, 319) * 3],
        "all target phases",
    )
    coeffs = list(map(Fraction, relation(source, pp, support, h, 3, 1)["coefficients"]))
    expected = [Fraction(0)] * 15
    expected[11], expected[12], expected[13], expected[14] = (
        Fraction(-708, 13),
        1,
        Fraction(324, 13),
        Fraction(768, 13),
    )
    need(
        coeffs == expected and sum(c * x for c, x in zip(coeffs, xs)) == ys[0],
        "four actual source phases",
    )
    checker.check("four-phase lower-envelope literal return", True)

    # Admission of a packet sum does not admit either sorted component.
    e, f, g = (1, 1, 5), (1, 1, 1), (0, 0, 4)

    def weighted(h):
        prefix, answer = 0, 0
        for i, exponent in enumerate(e):
            answer += 5 ** (2 - i) * 2 ** (prefix + h[i])
            prefix += exponent
        return answer

    meet, join = (0, 0, 1), (1, 1, 4)
    checker.check(
        "admitted packet has inadmissible components",
        (weighted(f), weighted(g), weighted(meet), weighted(join)) == (78, 99, 43, 134)
        and all(cycle(word(e, h), 5, 1)[0].denominator == 3 for h in (meet, join)),
    )
    checker.check(
        "round-and-reclose positivity counterexample",
        cycle((1, 1, 1), 5, 1) == [Fraction(-1, 3)] * 3,
    )
    # A closed numerator loop is stronger than numerical proximity of phases.
    five = combined["five13"]
    checker.check(
        "ordinary multiplier-five repaired return",
        canon(tuple(five["word"])) == (1, 3, 3),
    )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--outdir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    modules = (
        "rounding_graphs",
        "certificate_scope",
        "height_join",
        "radius_census",
        "native_obstruction",
        "replay_heights",
        "rotation_exchange",
        "rotation_envelope",
        "minimum_support",
        "minimum_constructor",
        "positive_majorants",
        "signed_majorants",
        "certified_join",
        "replay_certificates",
    )
    with TemporaryDirectory(prefix="replay-", dir=args.outdir) as directory:
        output = Path(directory)
        import output_paths

        output_paths.OUTPUT_DIR = output
        for name in modules:
            capture = StringIO()
            try:
                with redirect_stdout(capture):
                    import_module(name).main()
                checker.check(name + " exact replay", True)
            except Exception as exc:
                checker.check(name + " exact replay", False, str(exc))
                print(capture.getvalue())
                return checker.finish()
        try:
            check_results(checker, output)
        except Exception as exc:
            checker.check("retained clauses", False, str(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
