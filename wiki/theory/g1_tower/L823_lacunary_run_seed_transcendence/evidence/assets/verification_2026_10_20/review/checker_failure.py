"""Cold-import negative control for the frozen Checker, never a theorem proof.

Run with python -I -S checker_failure.py PATH_TO_FROZEN_RUNTIME.
Repeat with -O. Both invocations must return status 1 for the deliberately
false parity witness; status 0 would be a defective failure-propagation check.
Only the named runtime and already installed site-packages are imported.
"""

from pathlib import Path
import sys
import sysconfig

sys.dont_write_bytecode = True
if len(sys.argv) != 2 or not sys.flags.isolated or not sys.flags.no_site:
    raise SystemExit("Supply one frozen runtime path and use -I -S")
runtime = Path(sys.argv[1]).resolve()
if not (runtime / "tools/__init__.py").is_file():
    raise SystemExit("Missing frozen runtime")
if any(name == "tools" or name.startswith("tools.") for name in sys.modules):
    raise SystemExit("Control requires a cold tools import")

# -I -S supplies standard-library paths only. Explicit site-packages insertion
# does not execute .pth files and therefore cannot activate an editable install.
site = Path(sysconfig.get_paths()["purelib"]).resolve()
clean = []
for value in sys.path:
    if value:
        path = Path(value).resolve()
        if not (path / ".git").exists() and not (path / "tools/__init__.py").exists():
            clean.append(value)
sys.path[:] = [str(runtime), str(site), *clean]

from tools import Checker  # noqa: E402

loaded = []
for name, module in sys.modules.items():
    if name == "tools" or name.startswith("tools."):
        path = Path(module.__file__).resolve()
        if not path.is_relative_to(runtime):
            raise SystemExit("Repository import escaped the supplied runtime")
        loaded.append(str(path.relative_to(runtime)))

checker = Checker()
checker.check("negative control: residue zero cannot begin with parity one", 0 % 2 == 1)
result = checker.finish()
print("Frozen repository modules:", len(loaded))
print("Expected nonzero status:", result)
if result != 1:
    raise SystemExit("Unexpected Checker failure status")
raise SystemExit(result)
