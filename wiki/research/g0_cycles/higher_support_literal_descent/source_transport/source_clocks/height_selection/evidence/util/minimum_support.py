"""Minimum support certificates for represented lower-envelope test words."""

import json
from itertools import combinations
from output_paths import OUTPUT_DIR

from rotation_exchange import profiles


def cover(e, rec):
    pp = profiles(e)
    h = rec["height"]
    cs = rec["coefficients"]
    masks = [
        sum(1 << i for i in range(len(e)) if p[i] + c == h[i]) for p, c in zip(pp, cs)
    ]
    full = (1 << len(e)) - 1
    active = [j for j, m in enumerate(masks) if m]
    for n in range(1, len(active) + 1):
        for inds in combinations(active, n):
            mm = 0
            for j in inds:
                mm |= masks[j]
            if mm == full:
                return [(j, cs[j]) for j in inds]
    return None


def main():
    rows = json.loads((OUTPUT_DIR / "rotation_envelope.json").read_text())
    out = []
    for r in rows:
        if "targets" not in r:
            continue
        for t in r["targets"]:
            if not t["represented_rotations"]:
                continue
            support = cover(tuple(r["source"]), t["first"])
            out.append(
                {
                    "name": r["name"],
                    "source": r["source"],
                    "target": t["target"],
                    "word": t["first"]["word"],
                    "h": t["first"]["height"],
                    "support": support,
                }
            )
            if r["name"] == "retained":
                print(r["name"], t["target"], "support", support, flush=True)
    (OUTPUT_DIR / "minimum_support.json").write_text(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
