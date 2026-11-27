"""Optional bounded synthesis; outputs are discovery records, not evidence."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("reset", "matrix", "phase", "core"))
    parser.add_argument("--kind", type=int, choices=(0, 1), default=0)
    parser.add_argument("--fresh", action="store_true", help="Start reset synthesis at its small initial edge set")
    parser.add_argument("--toy", action="store_true", help="Use the phase template's digit-deletion control")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    scripts = {"reset": "copy_reset_search.py", "matrix": "matrix_search.py",
               "phase": "phase_search.py", "core": "core_search.py"}
    command = [sys.executable, str(ROOT / "util" / scripts[args.mode])]
    if args.mode == "core":
        command += ["4", str(args.kind), "4096"]
    else:
        command += [str(args.kind)]
    if args.mode == "reset" and not args.fresh:
        command += [str(ROOT / "assets" / "finite_models.json")]
    if args.mode == "phase":
        command += [str(int(args.toy))]
    output = args.output or ROOT / "output" / f"{args.mode}_{args.kind}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w") as stream:
        result = subprocess.run(command, stdout=stream, check=False)
    print(f"Discovery output: {output}")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
