"""Recompute the literal-offset counterexample and its exact supporting tests.

Full checks: all normalized cross pairs and both orientations at every
smooth weight via explicit published-source reductions, original pair
absence, independent defining rotations, anchor transport, surviving four
sum, small-block calibration remainder, and eight integer controls.
Published Bugeaud-Laurent, Matveev, and the calibration's L328/Rhin bound
remain premises. Exact integers, Fractions and certified rational log
intervals only. Expected full runtime: about two minutes on one core.
--quick omits all-weight absence and does not establish the refutation.
Run from repository root: uv run --no-sync python -O followed by this path.
Canonical input and reused implementations are in L1057, L1134 and L1135.
No discovery output is an input. Logs go to ignored evidence/output/.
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
    run(checker, "forcing", HERE / "util/forcing.py")
    run(checker, "small_block_calibration", HERE / "util/calibration.py")
    if not args.quick:
        run(checker, "all_affine_weights", HERE / "util/all_weights.py")
        pair_driver = ROOT / "wiki/theory/g0_cycles/L1135_simultaneous_modulus_descent/evidence/util/weighted_pairs.py"
        base=["--full", "--swap", "155", "147", "--extra-swap", "149", "145",
              "--extra-swap", "185", "135", "--extra-swap", "154", "183",
              "--spread-bits", "24", "--pair-only"]
        run(checker, "four_swap_all_pairs", pair_driver, base)
        run(checker, "five_swap_all_pairs", pair_driver,
            base+["--extra-swap", "184", "173"])
    else:
        print("QUICK: all-weight absence omitted; finite transport and calibration only.")
    return checker.finish()

if __name__ == "__main__":
    raise SystemExit(main())
