"""Optional bounded exploration, not a universal exclusion certificate.

Use --mode signs for the literal-cycle sign samples or --mode graphs for
the all-repetition finite-graph search. The fixed exploration window is
q<=3001, starting odd integers below 1001, path cap 10000, excursion cap
10**18; graphs also use d<=501 and a 200000-state cap. Logs go to ignored
output/. All caps and skipped ranges are reported by the helper. A proposed
counterexample requires independent exact checking before it is evidence.
"""

import argparse
from contextlib import redirect_stdout
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import graph
import word


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("signs", "graphs"), required=True)
    args = parser.parse_args()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    with (output / f"{args.mode}.txt").open("w") as stream, redirect_stdout(stream):
        if args.mode == "signs":
            word.scalar_cycles(3001, 1001)
        else:
            graph.run(3001, 1001, 501, 200000)


if __name__ == "__main__":
    main()
