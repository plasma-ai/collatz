"""Public transport adapter for the exact frozen L765 author program.

This filing adapter was not the historical sealed launcher. It changes no
mathematical input or predicate. Run with -I -B; --quick is forwarded.
"""

import json
from pathlib import Path
import runpy
import sys

base = Path(__file__).resolve().parent
runtime = (base / "runtime").resolve()
allowed = {str((runtime / path).resolve())
           for path in json.loads((base / "runtime_manifest.json").read_text())["files"]}
sys.path[:] = [str(runtime)] + [
    path for path in sys.path
    if path and not (Path(path).resolve() / "tools").exists()
]
for name in tuple(sys.modules):
    if name == "tools" or name.startswith("tools."):
        del sys.modules[name]
entry = base / "reviewed/assets/author_main.py"
sys.argv = [str(entry), *sys.argv[1:]]
exit_code = 0
try:
    runpy.run_path(str(entry), run_name="__main__")
except SystemExit as result:
    exit_code = result.code
finally:
    for name, module in tuple(sys.modules.items()):
        if name == "tools" or name.startswith("tools."):
            origin = getattr(module, "__file__", None)
            if origin is None or str(Path(origin).resolve()) not in allowed:
                raise RuntimeError("Repository import outside retained runtime: " + name)
raise SystemExit(exit_code)
