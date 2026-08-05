#!/usr/bin/env python3
"""L644 sign exhibit: the twin offset-3 family, and the plus low-offset families.

The 18-bit twin scan's offset-3 minimisers are heads 10, 91, 820, 7381 --
h_{k+1} = 9 h_k + 1, i.e.

    h_k = (9^(k+2) - 1) / 8 = 1 + 9 + ... + 9^(k+1),

with the first mismatch at epoch 2k+3, offset 3, margin m = +1.  This driver
tests the family at exact arithmetic well past the scan domain, and censuses
the plus-sign minimisers of each open margin class for the same kind of
structure.  All-assert; exits 0 only if every stated member fires as stated.
"""

from __future__ import annotations

import argparse
import json

from independent_l1 import first_event, gap, margin, up


def twin_family(kmax: int) -> dict:
    rows = []
    for k in range(kmax + 1):
        h = (9 ** (k + 2) - 1) // 8
        row = first_event(h, 1, -1)
        assert row is not None and not row.get("degenerate"), (k, h)
        rows.append({
            "k": k, "head": h, "bits": h.bit_length(), "epoch": row["epoch"],
            "offset": row["offset"], "margin": row["margin"], "S": row["S"],
            "deep_count": row["deep_count"], "beta": row["beta"],
            "in_l1_window": row["in_l1_window"],
        })
        # the stated family law
        assert row["epoch"] == 2 * k + 3, (k, h, row["epoch"])
        assert row["offset"] == 3, (k, h, row["offset"])
        assert row["margin"] == 1, (k, h, row["margin"])
        assert row["in_l1_window"] is False
    return {"members": len(rows), "kmax": kmax, "rows": rows}


def plus_low_offset(bits: int, cutoff: int) -> dict:
    """Every plus first mismatch at l=1 with offset <= cutoff, by class."""
    out: dict[str, list] = {"m=-1": [], "m>0": [], "m<=-5": []}
    for h in range(2, 1 << bits):
        if h % 3 == 0:
            continue
        row = first_event(h, 1, 1)
        if row is None or row.get("degenerate") or row["offset"] > cutoff:
            continue
        m = row["margin"]
        key = "m=-1" if m == -1 else ("m>0" if m > 0 else "m<=-5")
        out[key].append({
            "head": h, "epoch": row["epoch"], "offset": row["offset"],
            "margin": m, "S": row["S"], "t": row["t"], "e": row["e"],
            "eta": row["eta"], "zeta": row["zeta"],
        })
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--kmax", type=int, default=25)
    p.add_argument("--bits", type=int, default=16)
    p.add_argument("--cutoff", type=int, default=9)
    p.add_argument("--output", default="output/twin_family.json")
    args = p.parse_args()

    fam = twin_family(args.kmax)
    low = plus_low_offset(args.bits, args.cutoff)

    print("TWIN OFFSET-3 FAMILY h_k = (9^(k+2)-1)/8, sign -1, l=1")
    print(f"  {fam['members']} members k=0..{args.kmax} all fire: "
          f"epoch=2k+3, offset=3, m=+1, NOT in the l=1 window")
    print("  largest member:", fam["rows"][-1]["head"],
          f"({fam['rows'][-1]['bits']} bits), epoch {fam['rows'][-1]['epoch']}")
    print(f"PLUS l=1 first mismatches with offset <= {args.cutoff}, "
          f"heads < 2^{args.bits}")
    for key, rows in low.items():
        print(f"  {key}: {len(rows)}")
        for r in rows[:8]:
            print(f"    head={r['head']} epoch={r['epoch']} off={r['offset']} "
                  f"m={r['margin']} S={r['S']} t={r['t']} e={r['e']} "
                  f"eta={r['eta']} zeta={r['zeta']}")
    with open(args.output, "w") as fh:
        json.dump({"twin_family": fam, "plus_low_offset": low}, fh, indent=1)
    print("  output=", args.output, sep="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
