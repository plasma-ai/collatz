"""A deliberate negative input to the shared Checker; success means exit 1.

--runtime names the directory containing the authorized tools package.
Its code is executed, not inspected. This checks failure behavior under -O;
it is not an independent mathematical proof.
"""

import sys
from pathlib import Path

_cwd = Path.cwd().resolve()
sys.path[:] = [p for p in sys.path if p and Path(p).resolve() != _cwd]

import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--runtime", type=Path, required=True)
args = parser.parse_args()
runtime = args.runtime.resolve()
if not (runtime / "tools").is_dir():
    raise SystemExit("No tools package under the explicit runtime path")
sys.path[:] = [str(runtime)] + [
    p for p in sys.path if p and Path(p).resolve() != runtime
]

from tools import Checker

for name, module in list(sys.modules.items()):
    if name == "tools" or name.startswith("tools."):
        if not Path(module.__file__).resolve().is_relative_to(runtime):
            raise SystemExit("Unlisted repository import: " + str(module.__file__))

checker = Checker()
checker.check("deliberate false obligation: 1 equals 0", 1 == 0)
raise SystemExit(checker.finish())
