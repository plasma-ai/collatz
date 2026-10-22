"""A cold-import failure control for the retained finite-evidence harness.

Default input: False, which must produce exit 1 even with Python -O.
Use --pass for the True control, which must produce exit 0.
No mathematical claim is tested. No author entry point is executed here.
The runtime path may name only the commissioned frozen runtime during review.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


sys.dont_write_bytecode = True
DELIVERY = Path(__file__).resolve().parent.parent


def isolate(
    runtime: Path, manifest: Path, extra_entries: tuple[Path, ...] = ()
) -> None:
    """Activate only the named frozen tools closure, before any tools import."""
    runtime = runtime.resolve()
    files = json.loads(manifest.read_text())["files"]
    allowed = {(runtime / name).resolve() for name in files}
    executable = allowed | {p.resolve() for p in extra_entries}
    if any(not p.is_relative_to(runtime) or not p.is_file() for p in allowed):
        raise SystemExit("Missing or escaping declared runtime file")
    if any(name == "tools" or name.startswith("tools.") for name in sys.modules):
        raise SystemExit("The control requires a cold tools import")

    kept = []
    rejected = []
    for value in sys.path:
        if not value:
            continue
        path = Path(value).resolve()
        if (path / ".git").exists() or (path / "tools/__init__.py").exists():
            rejected.append(path)
        else:
            kept.append(value)
    sys.path[:] = [str(runtime)] + kept
    installed = [
        Path(value).resolve()
        for value in kept
        if Path(value).name in ("site-packages", "dist-packages")
    ]

    def audit(event: str, arguments: tuple) -> None:
        if event != "exec":
            return
        name = getattr(arguments[0], "co_filename", "")
        if not name or name.startswith("<"):
            return
        path = Path(name).resolve()
        if path in executable or any(path.is_relative_to(p) for p in installed):
            return
        if path.is_relative_to(runtime) or any(
            path.is_relative_to(p) for p in rejected
        ):
            raise SystemExit("Undeclared repository execution during control")

    sys.addaudithook(audit)
    import tools

    observed = {
        Path(module.__file__).resolve()
        for name, module in sys.modules.items()
        if name == "tools" or name.startswith("tools.")
    }
    if observed != allowed or Path(tools.__file__).resolve() not in allowed:
        raise SystemExit("Frozen tools import closure differs from declaration")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--runtime", type=Path, default=DELIVERY / "assets/runtime"
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DELIVERY / "assets/runtime_manifest.json",
    )
    parser.add_argument("--pass", dest="passing", action="store_true")
    args = parser.parse_args()
    isolate(args.runtime, args.manifest)
    from tools import Checker

    checks = Checker()
    checks.check("explicit Boolean harness control", args.passing)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
