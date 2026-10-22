"""Exercise a false obligation in the supplied frozen Checker.

Usage: python -I -B [-O] checker_failure_control.py FROZEN_PACKET
Expected exit: 1, with the named false obligation reported as failed.
The packet's manifest and runtime are inputs; no runtime source is displayed.
This executes no supplied mathematical entry point.
"""

from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True
if len(sys.argv) != 2:
    raise SystemExit("Expected FROZEN_PACKET")
packet = Path(sys.argv[1]).resolve()
manifest = json.loads((packet / "manifest.json").read_text())
runtime = packet / "runtime"
allowed = {(packet / p).resolve()
           for p in manifest["runtime_repository_modules"]}
allowed.add(Path(__file__).resolve())
removed, retained = [], []
for value in sys.path:
    if not value:
        continue
    path = Path(value).resolve()
    if (path / ".git").exists() or (path / "tools/__init__.py").exists():
        removed.append(path)
    else:
        retained.append(path)
sys.path[:] = [str(runtime)] + [str(p) for p in retained]
if any(name == "tools" or name.startswith("tools.") for name in sys.modules):
    raise SystemExit("Control requires a cold tools import")


def audit(event, payload):
    if event != "exec":
        return
    filename = getattr(payload[0], "co_filename", "")
    if not filename or filename.startswith("<"):
        return
    path = Path(filename).resolve()
    if path in allowed:
        return
    if any(path.is_relative_to(p) for p in removed) and not any(
        path.is_relative_to(p) for p in retained
    ):
        raise SystemExit("Undeclared repository execution in control")


sys.addaudithook(audit)
from tools import Checker

loaded = {Path(module.__file__).resolve()
          for name, module in sys.modules.items()
          if name == "tools" or name.startswith("tools.")}
if loaded != allowed - {Path(__file__).resolve()}:
    raise SystemExit("Frozen import closure differs")
checks = Checker()
checks.check("independent intentional false obligation", False)
status = checks.finish()
if status == 0:
    raise SystemExit("Checker failed to reject a false obligation")
raise SystemExit(status)
