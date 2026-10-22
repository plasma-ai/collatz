"""Portable replay of the retained finite programs after authorized adoption.

Run with an existing project interpreter: python -I -S replay_frozen.py
--preflight, perron, cascade, or probe. Optional --quick is for the first two
drivers only. The review executed those programs through its commissioned
launcher; this relocation adapter received an import-only preflight.

Inputs retain their original access roles. This adapter imports the frozen
runtime and executes only the three named mathematical programs. It never
opens a live dependency interface, uses an editable repository import, or
executes historical administrative launchers. The probe writes a disposable
TSV beside its exact copied source under rerun_output/probe.
"""

from pathlib import Path
import importlib
import json
import runpy
import sys
import sysconfig


sys.dont_write_bytecode = True
if not sys.flags.isolated or not sys.flags.no_site:
    raise SystemExit("Use an existing project interpreter with -I -S")
base = Path(__file__).resolve().parent
assets = base.parent / "assets/verification_2026_10_20"
inputs = assets / "review/inputs"
runtime = inputs / "runtime"
policy = json.loads((assets / "runtime_manifest.json").read_text())
entries = {
    "perron": "evidence/perron/main.py",
    "cascade": "evidence/cascade/main.py",
    "probe": "evidence/perron/perron_witness_probe.py",
}
args = sys.argv[1:]
preflight = args == ["--preflight"]
if not preflight:
    if not args or args[0] not in entries or args[1:] not in ([], ["--quick"]):
        raise SystemExit("Choose --preflight, perron, cascade, or probe")
    if args[0] == "probe" and (sys.flags.optimize or args[1:]):
        raise SystemExit("The exploratory probe requires ordinary, unoptimized Python")
if any(name == "tools" or name.startswith("tools.") for name in sys.modules):
    raise SystemExit("Frozen replay requires a cold tools import")

# -I -S disables site initialization and editable .pth loaders. Adding the
# installed site-packages directory explicitly does not execute .pth files.
site = Path(sysconfig.get_paths()["purelib"]).resolve()
clean = []
for value in sys.path:
    if value:
        path = Path(value).resolve()
        if not (path / ".git").exists() and not (path / "tools/__init__.py").exists():
            clean.append(value)
sys.path[:] = [str(runtime), str(site), *clean]

import tools  # noqa: E402
from tools import Checker, evidence_parser  # noqa: E402,F401

modules = {}
for name, module in sys.modules.items():
    if name == "tools" or name.startswith("tools."):
        path = Path(module.__file__).resolve()
        if not path.is_relative_to(runtime):
            raise SystemExit("Repository import escaped the retained runtime")
        modules[name] = str(path.relative_to(inputs))
if set(modules.values()) != set(policy["runtime_files"]):
    raise SystemExit("Runtime import closure differs from the supplied manifest")
for name in policy["required_imports"]:
    importlib.import_module(name)

if preflight:
    print(json.dumps({
        "mathematical_execution": False,
        "runtime_modules": modules,
        "runtime_count": len(modules),
        "isolation": "-I -S; explicit frozen runtime and installed site-packages; no .pth execution",
    }, indent=2))
    raise SystemExit(0)

entry = inputs / entries[args[0]]
if args[0] == "probe":
    target = base.parent / "output/verification/probe/perron_witness_probe.py"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(entry.read_bytes())
    entry = target
sys.argv[:] = [str(entry), *args[1:]]
runpy.run_path(str(entry), run_name="__main__")
