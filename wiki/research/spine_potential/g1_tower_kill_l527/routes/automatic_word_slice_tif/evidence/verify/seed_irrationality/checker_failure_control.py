#!/usr/bin/env python3
"""Exercise the frozen runtime's actual Checker failure exit.

Supply --runtime for the retained runtime directory and --checkout for the
checkout to remove from sys.path. --reject must exit 1; without it, exit 0.
This is an environment/failure-propagation check, not a mathematical proof.
No runtime source is read and no files are written.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", type=Path, required=True)
    parser.add_argument("--checkout", type=Path, default=Path.cwd())
    parser.add_argument("--reject", action="store_true")
    args = parser.parse_args()
    runtime = args.runtime.resolve()
    checkout = args.checkout.resolve()
    sys.dont_write_bytecode = True
    if any(name == "tools" or name.startswith("tools.") for name in sys.modules):
        raise RuntimeError("repository package was imported before isolation")
    sys.path[:] = [str(runtime)] + [
        value for value in sys.path
        if value and Path(value).resolve() not in (checkout, runtime)
    ]
    from tools import Checker
    for name, module in list(sys.modules.items()):
        if name == "tools" or name.startswith("tools."):
            if not Path(module.__file__).resolve().is_relative_to(runtime):
                raise RuntimeError("repository import escaped the supplied runtime")
    checker = Checker()
    checker.check("explicit true control", True)
    checker.check("explicit rejecting control", not args.reject)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
