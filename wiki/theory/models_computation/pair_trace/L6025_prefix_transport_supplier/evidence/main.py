"""Refute the prefix transport supplier by an all-length finite-source check.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6025_prefix_transport_supplier/evidence/main.py

Full in both modes; normally seconds, under 1 GiB. Requires Python, tools,
cc, and the retained guarded-head helpers. Completes every relevant first
descent, replays reported heads, and checks the exact incoming threshold.
The written induction, not a word-length cutoff, gives the all-length
conclusion. Compilation uses a temporary directory; no persistent output.
"""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

COMMON = Path(__file__).resolve().parents[5] / (
    "research/spine_potential/g2_prime_top_density_kill_l528/leads/"
    "post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence"
)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    sys.path.insert(0, str(COMMON))
    from util.paired_prefix import main as paired_prefix
    checker = Checker()
    with TemporaryDirectory(prefix="collatz_prefix_transport_") as directory:
        executable = Path(directory) / "source_targets"
        subprocess.run(["cc", "-std=c11", "-O3", str(COMMON / "assets/source_targets.c"),
                        "-o", str(executable)], check=True)
        row = paired_prefix(executable)
    checker.check("complete source range through 8449",
                  row["census"]["upper"] == 8449
                  and row["census"]["checked_sources"] == 8448)
    checker.check("incoming maximum one is below 2187/2048",
                  row["maxima"][2]["endpoint"] == 8449
                  and row["maxima"][2]["kappa"] == "1")
    checker.check("the fixed original first gains at the next endpoint",
                  row["originals"][1]["n"] == 7911
                  and row["originals"][1]["first_gain"]["t"] == 13
                  and row["originals"][1]["first_gain"]["endpoint"] == 6337)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
