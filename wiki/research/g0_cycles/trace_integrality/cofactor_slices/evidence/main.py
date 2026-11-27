"""Replay full cofactor cancellation, cut amplitudes and cyclic projection repairs.

Thirteen fixed integer sources; exact integer/rational arithmetic with SymPy.
Checks saturation, singular support, literal closure, original rank, signed
return rows, paired-run smoothing, quotient profiles and exact finite/tail
certificates for interval, one-height and sparse binary isolation.
All source-construction tests have finite scope. Typically under one minute;
allow two minutes and four GiB.
Run from the repository root with uv run --no-sync python -O <this path>.
"""
import importlib
from pathlib import Path
import sys
import time

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from cancellation import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    start = time.monotonic()
    for name in ("cancellation", "transport", "support", "planes", "anchors", "partitions",
                 "cut_amplitudes", "binary_amplitudes", "cofactor_envelopes",
                 "cofactor_projection", "projection_witnesses", "projection_transport", "coupled_profiles",
                 "relaxed_geometry", "two_level_extrapolation", "integer_quotients",
                 "local_quotients", "paired_runs"):
        print("CHECK", name, flush=True)
        importlib.import_module(name).main()
    print("Elapsed seconds:", round(time.monotonic()-start, 1), flush=True)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
