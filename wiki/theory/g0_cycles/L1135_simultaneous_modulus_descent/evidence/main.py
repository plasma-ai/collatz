"""Recompute the two scale traps and their qualified all-weight hypotheses.

Exact integer and Fraction arithmetic; canonical word input is retained in
L1057. Reuses L1134's local residue/height helpers and L1057's certified
logarithm intervals. Published Bugeaud-Laurent and Matveev source bounds
are explicit premises, not proved by this driver. Full run is the default
and takes about two minutes on one core. --quick omits infinite-weight
hypothesis checks and therefore does not establish the full refutation.
Run from repository root: uv run --no-sync python -O followed by this path.
Output logs are disposable; no cached output is read.
"""
from pathlib import Path
import subprocess
import sys
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "wiki").is_dir())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser
HERE = Path(__file__).resolve().parent

def run(checker, label, path, args=()):
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    with (out / (label + ".log")).open("w") as stream:
        result = subprocess.run([sys.executable, "-O", str(path), *args],
                                cwd=ROOT, stdout=stream, stderr=subprocess.STDOUT)
    checker.check(label, result.returncode == 0,
                  f"exit {result.returncode}; details in evidence/output/{label}.log")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    run(checker, "joint_minima", HERE / "util/joint.py")
    run(checker, "quantized_minima", HERE / "util/quantized.py")
    if not args.quick:
        base=["--full", "--swap", "155", "147", "--extra-swap", "149", "145", "--pair-only"]
        run(checker, "joint_all_pairs", HERE / "util/weighted_pairs.py", base)
        run(checker, "quantized_all_pairs", HERE / "util/weighted_pairs.py",
            base+["--extra-swap", "185", "135", "--spread-bits", "24"])
    else:
        print("QUICK: all-weight premises omitted; finite traps only.")
    return checker.finish()

if __name__ == "__main__":
    raise SystemExit(main())
