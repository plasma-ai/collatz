"""Replay exact native ternary witnesses and finite candidate counterexamples.

Full and --quick run the same finite suite. Python integer arithmetic only:
all 1530 small block instances, 9998 weighted-core edges, 2046 cylinders,
4094 lazy starts, 340 handoff targets, 12282 native transducer inputs,
the retained O/Q chains, all 960 scattered-subword coordinates, seven
calibration paths, four native cycles, and eight failed finite models.
These checks neither prove all-input cone existence nor rerun synthesis.
"""
from copy import deepcopy
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.core_arithmetic import check_identities, get_centres
from util.core_witnesses import verify_report
from util.model_replay import check_models, require
from util.normalization import diagnostics

ASSETS = Path(__file__).resolve().parent / "assets"


def exact_witnesses():
    data = json.loads((ASSETS / "block_witnesses.json").read_text())
    require(data["centres"] == [list(x) for x in get_centres(4)], "Eight specified affine forms")
    require(len(data["centres"]) == 8, "Affine-form coverage")
    require(len(data["two_block_cross_payments"]) == 2, "Both cross-payment paths")
    require([(row["n"], row["end"]) for row in data["calibrations"]] == [
        (1317690363, 2406917045), (950880807, 2406917045),
        (48127, 109766), (48125, 109766),
        (105374785, 59273317), (15400959, 59273317), (5057989717, 59273317)
    ], "Unequal-clock, equal-clock, and precision-trap meetings")
    require([(row["q"], row["offset"], row["cycle"][0]) for row in data["controls"]]
            == [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)],
            "Both native cycles for each control")
    require([row["difference"] for row in data["two_block_cross_payments"]]
            == [[1, -3], [-64, 56]], "Exact two-block dual differences")
    require(data["modular_witness"]["n"] == 354203
            and data["modular_witness"]["y"] == 896579, "Displayed modular witness")
    require(data["finite_phase_witness"]["checked_blocks"] == 128,
            "128 consecutive blocks on one ordinary integer")
    require(data["finite_phase_witness"]["collision"] == [10, 12], "Displayed colour collision")
    require(data["noncommutative_subword_witness"]["patterns"] == 120,
            "Every nonempty ternary pattern of length at most four")
    row = data["noncommutative_subword_witness"]
    require(row["n"] == 2769537486195189873970023772867145213893886
            and row["y"] == 339764729704150338152062245137047648112786140732857230,
            "Displayed subword endpoints")
    require(len(row["macro_word"]) == 80 and len(row["word"]) == 128
            and row["word"].count("O") == 104, "Displayed literal block scope")
    require(row["minimum_count_differences"] == [6, 6, 6, 6, 5, 5, 5, 5],
            "Displayed subword margins")
    verify_report(data)
    damaged = deepcopy(data)
    damaged["modular_witness"]["n"] += 1
    try:
        verify_report(damaged)
    except ValueError:
        pass
    else:
        raise ValueError("Changed literal source was accepted")


def identities():
    result = check_identities()
    require(result["block_checks"] == 1530 and result["rho_edge_checks"] == 9998,
            "Identity coverage")


def normalization():
    result = diagnostics()
    require(result["exact_small_cylinders"] == 2046, "All cylinders through length ten")
    require(result["lazy"] == {"starts_checked": 4094, "canonical_unit_reachability": 340},
            "Lazy normalization and handoff coverage")
    require(result["native_transducer_inputs"] == 12282, "Native-map coverage")


def models():
    check_models(json.loads((ASSETS / "finite_models.json").read_text()))


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in (
        ("exact affine block and weighted-core identities", identities),
        ("literal O/Q witnesses, calibrations, and native cycles", exact_witnesses),
        ("canonical normalization and its complete finite domains", normalization),
        ("finite models, counterexamples, and undecided instance inputs", models),
    ):
        try:
            operation()
        except (ValueError, OSError, KeyError, TypeError, IndexError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
