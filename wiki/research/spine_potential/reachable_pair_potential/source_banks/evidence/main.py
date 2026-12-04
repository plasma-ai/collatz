"""Exact original-source banks and scoped cofactor/affine-law diagnostics.

Run from the repository root with uv run --no-sync python <this path>.
Both full and --quick cover odd sources through 4095,
54,251 adjacent pairs, six exact rational bank paths, 902 mixed-word
resonances, symbolic guarded families through parameter 64, and modular
lifts through 2^200. Python integers and Fraction carry exact checks.
NumPy binary64 laws through depth 13 and logarithmic bound evaluations
are diagnostics only, with no certified roundoff enclosure. Additional
exact checks cover 356 source prefixes, full-cylinder chains
through length 40, common-endpoint renewal families, two-growing-block
recursion, and the two source-power witnesses. No external input or
infinite-time inference is used. Green-account witnesses and completion
windows retain the full actual source 665215 prefix at odd time 60 and
the growing occupancy family through length 30. The full run additionally
recomputes every odd source through 2**20 at times 0..60 for both signs;
--quick skips only that exhaustive census. Quick runs take seconds;
the full census can take minutes on one CPU.
"""
from pathlib import Path
import os
import subprocess
import sys
from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    root = Path(__file__).resolve().parent
    env = dict(os.environ)
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        env[key] = "1"
    for name in ("word_transfers.py", "cofactor_interface.py", "recharge_banks.py", "recharge_structure.py",
                 "history_checks.py", "renewal_accounts.py", "util/green_windows.py"):
        command = [sys.executable, "-O", str(root/name)]
        if args.quick and name == "util/green_windows.py":
            command.append("--quick")
        result = subprocess.run(command, env=env,
                                capture_output=True, text=True)
        checker.check(name, result.returncode == 0,
                      (result.stdout+result.stderr)[-3000:] if result.returncode else "")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
