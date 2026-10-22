"""Exercise the preserved Checker with one true or deliberately false input.

Own grader control, not execution of the historical replay launcher.
Run: python -I checker_failure.py [--fail]
The baseline must exit 0; --fail must exit 1 and name the false obligation.
Both results must persist under -O. Runtime modules are imported, not read.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
roots = (Path(sys.base_prefix).resolve(), Path(sys.prefix).resolve())
sys.path[:] = [
    entry for entry in sys.path
    if entry and any(Path(entry).resolve().is_relative_to(root) for root in roots)
]
if any(name == "tools" or name.startswith("tools.") for name in sys.modules):
    raise RuntimeError("The Checker control requires a cold repository import")

import argparse
import json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fail", action="store_true")
    args = parser.parse_args()
    assets = Path(__file__).resolve().parents[2] / "assets/integral_cycle_bound_verification_2026_10_20/frozen_review/assets"
    runtime = (assets / "runtime").resolve()
    source_map = json.loads((assets / "source_map.json").read_text())
    expected = {
        (assets / row["path"]).resolve()
        for row in source_map["files"] if row["category"] == "runtime-only"
    }
    sys.path.insert(0, str(runtime))
    from tools import Checker

    observed = {
        Path(module.__file__).resolve()
        for name, module in tuple(sys.modules.items())
        if name == "tools" or name.startswith("tools.")
    }
    if observed != expected or any(not path.is_relative_to(runtime) for path in observed):
        raise RuntimeError("Repository import escaped the exact preserved runtime")
    checker = Checker()
    label = "grader deliberately false obligation" if args.fail else "grader true obligation"
    checker.check(label, not args.fail)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
