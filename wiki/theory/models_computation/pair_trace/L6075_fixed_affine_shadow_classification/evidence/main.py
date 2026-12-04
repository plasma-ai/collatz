"""Check the all-chunk cycle reduction and finite incoming-memory classes.

From the repository root run:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/evidence/main.py
Full and quick modes coincide; expected under one minute and 1 GiB.
Uses exact integers and Fraction, the standard library, tools.Checker,
and L6074's retained local affine routines. All starts 1 through 318
are completed; one- and two-memory carry systems are exhausted.
The proof, not extrapolation of short-word counts, supplies the all-k result.
Arbitrary incoming memory and nonlinear constructions remain outside scope.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
SHARED = HERE.parents[1] / "L6074_guarded_source_shadows/evidence/util"
sys.path.insert(0, str(SHARED))
sys.path.insert(0, str(HERE / "util"))
import affine_shadow as affine
import guarded_shadow as guarded
import two_memory_shadow as two
from support import checks


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    cycles = affine.cycle_classification()
    short = [affine.all_scalar_embeddings(k) for k in (1, 2)]
    one = guarded.enumerate_maps()
    double = two.main()
    expected = [(17, 12), (26, 21), (32, 27), (36, 31), (39, 32),
                (48, 41), (54, 47), (58, 51), (72, 62), (81, 71),
                (87, 77), (91, 81)]
    checker.check("complete bounded-minimum cycle reduction",
                  cycles["sources_checked"] == 318
                  and cycles["left_positive"] == 301
                  and cycles["max_walk"] == 30
                  and len(cycles["density_5_7_cycles"]) == 3)
    checker.check("exact necessary pairs are sufficient already at one block",
                  cycles["all_chunk_length_pairs"] == expected
                  and all(sorted((m["a"], m["b"]) for m in row["embeddings"])
                          == expected for row in short))
    checker.check("complete one-memory class", len(one) == 33 and one[0]["A"] == 2176)
    checker.check("complete two-memory class with whole ternary guard",
                  double["count"] == 60 and double["guard_checks"] == 480
                  and double["maps"][0]["A"] == 278528)
    checker.check("all cycle, phase and guard checks are optimization immune", checks.passed)
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "checks.json").write_text(json.dumps({
        "cycles": cycles, "short_chunks": short,
        "one_memory": one, "two_memory": double,
    }, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
