"""Write the review's process-level negative input, changing seed bit 17 only.

Usage: python -I -S make_bad_seed.py ORIGINAL_WITNESS SCRATCH_DESTINATION
This uses only the standard library and never replaces its source input.
"""

import json
from pathlib import Path
import sys

if len(sys.argv) != 3:
    raise SystemExit("Supply an original witness and a scratch destination.")
source, destination = (Path(p).resolve() for p in sys.argv[1:])
if source == destination:
    raise SystemExit("The negative input must not replace the original.")
data = json.loads(source.read_text())
original = int(data["seed_hex"], 16)
data["seed_hex"] = hex(original ^ (1 << 17))
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(json.dumps(data) + "\n")
print("Wrote the seed-bit-17 negative input.")
