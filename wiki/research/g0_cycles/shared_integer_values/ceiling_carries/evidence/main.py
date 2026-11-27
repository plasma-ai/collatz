"""Reconstruct ceiling-carry tests. --quick omits critical carries and height census."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from tools import Checker, evidence_parser

def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    with tempfile.TemporaryDirectory(prefix="ceiling-carries-") as folder:
        work = Path(folder)
        for source in (Path(__file__).parent / "util").iterdir():
            if source.suffix in (".py", ".cpp"):
                shutil.copy2(source, work / source.name)
        for name in ("height_tree", "legal_sweep"):
            subprocess.run(["clang++", "-O3", "-std=c++17", str(work / (name+".cpp")), "-o", str(work / name)], check=True)
        names = ["uniform_depth", "check_tree", "closed_comparison", "literal_prefix", "peak_cut", "peak_failure", "press_closure"]
        if args.quick:
            print("REDUCED COVERAGE: omitting actual critical carry reconstruction and H<=3 census.", flush=True)
        else:
            names += ["actual_carry", "run_tree"]
        for name in names:
            print("CHECK:", name, flush=True)
            result = subprocess.run([sys.executable, str(work / (name+".py"))], check=False)
            checker.check(name, result.returncode == 0)
    return checker.finish()

if __name__ == "__main__":
    raise SystemExit(main())
