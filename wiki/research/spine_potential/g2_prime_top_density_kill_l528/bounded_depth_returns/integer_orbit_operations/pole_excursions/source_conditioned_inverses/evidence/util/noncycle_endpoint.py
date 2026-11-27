"""First test of high-gain noncyclic negative centers for the fixed shadow.

The gain threshold is the full original p1024 shortening price. A hit is
replayed as a positive original ancestor; absence has only the stated finite
center scope. No bound on all negative centers is inferred.
"""

import json
from fractions import Fraction as F
from pathlib import Path
from time import monotonic

from checks import need

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
ASSETS = OWNER.parents[1] / "ancestor_bridges/evidence/assets"
d = json.loads((ASSETS / "shadow.json").read_text())
N, den = (int(d[k], 16) for k in ("shadow_numerator_hex", "shadow_denominator_hex"))
K = den.bit_length() - 1
powers = [3**a for a in range(K + 1)]
threshold = F(3 ** (23 + 7 * 1089 + 1365), 2 ** (36 + 11 * 1089 + 2))
amin = next((a for a in range(K + 1) if powers[a] > threshold))
need(amin == 1430, "noncycle_endpoint: amin == 1430")


def decode(total, a):
    positions = []
    for left in range(a, 0, -1):
        if total <= 0:
            return None
        i = (total & -total).bit_length() - 1
        if i > K - left:
            return None
        positions.append(i)
        total -= powers[left - 1] << i
    return positions if total == 0 else None


t0 = monotonic()
hits = []
checked = 0
for p in range(1, 2049):
    for a in range(amin, K + 1):
        positions = decode(N + powers[a] * p, a)
        checked += 1
        if positions is not None:
            need(
                powers[a] * -p
                + sum((powers[a - 1 - j] << i for j, i in enumerate(positions)))
                == N,
                "noncycle_endpoint: powers[a] * -p + sum((powers[a - 1 - j] << i for j, i in enumerate(positions))) == N",
            )
            ratio = threshold / powers[a]
            need(ratio < 1, "noncycle_endpoint: ratio < 1")
            hits.append(
                {"center": -p, "odds": a, "positions": positions, "ratio": str(ratio)}
            )
    if p in (128, 512, 1024, 2048):
        print(
            json.dumps(
                {"centers": p, "hits": len(hits), "seconds": round(monotonic() - t0, 2)}
            ),
            flush=True,
        )
need(
    not hits and checked == 1683456,
    "noncycle_endpoint: not hits and checked == 1683456",
)
result = {
    "K": K,
    "minimum_profitable_odds": amin,
    "centers": 2048,
    "pairs_checked": checked,
    "hits": hits,
    "seconds": round(monotonic() - t0, 2),
}
(HERE / "noncycle_endpoint.json").write_text(json.dumps(result, indent=2) + "\n")
