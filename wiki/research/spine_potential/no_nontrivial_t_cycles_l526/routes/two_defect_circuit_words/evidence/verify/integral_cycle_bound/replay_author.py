"""Portable replay of the preserved supplied evidence.

Run: python -I replay_author.py
Additional evidence arguments, such as --quick or --tuple ..., pass through.
--entry integral_cycle.py selects that preserved entry point.
--preflight checks runtime custody without running mathematical evidence.
--checker-control sends False to the shared Checker and must exit nonzero.

During the closed examination, supplied evidence is executed by the
commissioned packet launcher. This portable equivalent is provided for an
ordinary clone after filing; it uses only the retained runtime and evidence.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
_roots = (Path(sys.base_prefix).resolve(), Path(sys.prefix).resolve())
sys.path[:] = [
    value for value in sys.path
    if value and any(Path(value).resolve().is_relative_to(root) for root in _roots)
]

import argparse
import json
import runpy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entry", choices=(
        "main.py", "integral_cycle.py", "bounded_defect.py", "uniform_width.py",
    ), default="main.py")
    parser.add_argument("--preflight", action="store_true")
    parser.add_argument("--checker-control", action="store_true")
    args, evidence_args = parser.parse_known_args()
    assets = Path(__file__).resolve().parents[2] / "assets/integral_cycle_bound_verification_2026_10_20/frozen_review/assets"
    runtime, evidence = assets / "runtime", assets / "evidence"
    sys.path[:0] = [str(runtime), str(evidence)]
    import tools
    source_map = json.loads((assets / "source_map.json").read_text())
    expected = {
        row["path"] for row in source_map["files"]
        if row["category"] == "runtime-only"
    }
    observed = set()
    for name, module in tuple(sys.modules.items()):
        if name == "tools" or name.startswith("tools."):
            file = Path(module.__file__).resolve()
            if not file.is_relative_to(runtime):
                raise RuntimeError("repository import escaped preserved runtime")
            observed.add(str(file.relative_to(assets)))
    if expected != observed:
        raise RuntimeError("preserved runtime import closure differs from source map")
    if args.checker_control:
        checker = tools.Checker()
        checker.check("deliberate false obligation", False)
        return checker.finish()
    if args.preflight:
        print(f"PRESERVED RUNTIME PREFLIGHT PASS: {len(observed)} modules")
        return 0
    sys.argv[:] = [str(evidence / args.entry)] + evidence_args
    runpy.run_path(sys.argv[0], run_name="__main__")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
