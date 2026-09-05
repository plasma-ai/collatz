"""AUTHOR-ROUTE chain generation (clearly labeled: this is not a disjoint leg).

Imports this claim's evidence/main.py as a module and calls its
deterministic constructor to dump the seven committed chains as JSON data
for the verifier's structurally disjoint forward leg (l559_leg_b_forward.py),
which re-verifies every asserted property with verifier-owned machinery.
"""

import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTIFACT = HERE.parent / "main.py"
OUT = HERE / "data"


def main():
    spec = importlib.util.spec_from_file_location("l559_author", ARTIFACT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    chains = {}
    for r in mod.FULL_RS:
        chain = mod.build_chain_ladder(r, mod.N0)
        # hex avoids CPython's decimal-conversion digit limit at 28836 bits
        chains[str(r)] = [hex(x) for x in chain]
    OUT.mkdir(exist_ok=True)
    (OUT / "chains.json").write_text(json.dumps(chains) + "\n")
    print(f"[l559-dump] wrote {len(chains)} author-constructed chains "
          f"(r = {sorted(int(r) for r in chains)}) to {OUT / 'chains.json'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
