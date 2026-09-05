"""RESOLVE 126.1 push probe — the all-odd corner tree from ARBITRARY onsets.

The banked T9 census (and its 126.1 extension) is fixed-origin: the tree is
rooted at the empty prefix, and its density ceiling / deficit measurements are
fenced as "one onset".  The enemy's all-odd tail begins at an adaptive onset:
an arbitrary parity history.  This probe roots the same all-odd corner tree at
random parity prefixes (length m, last bit 0 so the tail starts at an anchor)
and measures, per onset:

  - survival: does the all-odd tree from this onset live to the horizon?
  - width profile (critical-branching behavior);
  - the tail depth-2 density ceiling at the horizon;
  - the deficit (tape minus realizer bits) in the >= 9/20 tail-density band;
  - the deficit-lemma bracket, verified state by state at samples.

Computational evidence only; no proof input.  Exact integer arithmetic.
"""

from __future__ import annotations

import argparse
import json
import random
import sys

CHECKS = 0


def check(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(msg)
    CHECKS += 1


class Lift:
    __slots__ = ("r", "y", "D", "N", "pow3")

    def __init__(self) -> None:
        self.r = 1
        self.y = 1
        self.D = 0
        self.N = 0
        self.pow3 = 1

    def clone(self) -> "Lift":
        out = Lift.__new__(Lift)
        out.r, out.y, out.D, out.N, out.pow3 = (
            self.r, self.y, self.D, self.N, self.pow3)
        return out

    def push_bit(self, parity: int) -> None:
        if (self.y & 1) != parity:
            self.r += 1 << self.N
            self.y += self.pow3
        if parity:
            self.y = (3 * self.y + 1) // 2
            self.D += 1
            self.pow3 *= 3
        else:
            self.y //= 2
        self.N += 1

    def push_block(self, d: int, g: int) -> None:
        for _ in range(d):
            self.push_bit(1)
        for _ in range(g):
            self.push_bit(0)


class Node:
    __slots__ = ("parent", "Nbefore", "t", "dplus")

    def __init__(self, parent, Nbefore, t, dplus):
        self.parent = parent
        self.Nbefore = Nbefore
        self.t = t
        self.dplus = dplus


class St:
    __slots__ = ("lf", "twos", "hits")

    def __init__(self, lf, twos, hits):
        self.lf = lf
        self.twos = twos
        self.hits = hits


def onset_tree(root_bits: list[int], depth: int, width_cap: int,
               sample_every: int) -> dict:
    lf0 = Lift()
    for b in root_bits:
        lf0.push_bit(b)
    m = lf0.N
    n_root = lf0.r
    frontier = [St(lf0, 0, None)]
    died_at = None
    capped = False
    max_width = 1
    samples = []
    for level in range(1, depth + 1):
        nxt: list[St] = []
        for st in frontier:
            for d in (1, 2):
                lf = st.lf.clone()
                n_old, N_old = lf.r, lf.N
                lf.push_block(d, 1)
                diff = lf.r - n_old
                check(diff % (1 << N_old) == 0, "N1 divisibility")
                u = diff >> N_old
                check(0 <= u < (1 << (d + 1)), "N1 range")
                t, s = u & ((1 << d) - 1), u >> d
                if s != 0:
                    continue
                hits = st.hits if t == 0 else Node(st.hits, N_old, t, d)
                nxt.append(St(lf, st.twos + (d == 2), hits))
        frontier = nxt
        if not frontier:
            died_at = level
            break
        if len(frontier) > width_cap:
            capped = True
            frontier = frontier[:width_cap]
        max_width = max(max_width, len(frontier))
        if level % sample_every == 0 or level == depth:
            # bracket + reconstruction for every state at the sample
            for s2 in frontier:
                node = s2.hits
                recon = n_root
                nn = node
                while nn is not None:
                    recon += (1 << nn.Nbefore) * nn.t
                    nn = nn.parent
                check(recon == s2.lf.r, "(ALL-ODD-n) reconstruction w/ root")
                if node is not None:
                    b = s2.lf.r.bit_length()
                    check(node.Nbefore + 1 <= b <= node.Nbefore + node.dplus,
                          "deficit bracket w/ root")
                else:
                    check(s2.lf.r == n_root, "hitless state keeps root min")
    out: dict = {"m": m, "died_at": died_at, "capped": capped,
                 "max_width": max_width}
    if died_at is None:
        max_twos = max(s.twos for s in frontier)
        out["final_width"] = len(frontier)
        out["max_tail_density"] = [max_twos, depth]
        band = [s for s in frontier if 20 * s.twos >= 9 * depth]
        out["band_9_20_survivors"] = len(band)
        if band:
            best = min(band, key=lambda s: s.lf.r)
            bits = best.lf.r.bit_length()
            out["band_min_bits"] = bits
            out["band_tape_total"] = best.lf.N
            out["band_deficit"] = best.lf.N - bits
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--onsets", type=int, default=120)
    ap.add_argument("--root-bits", type=int, default=24)
    ap.add_argument("--depth", type=int, default=200)
    ap.add_argument("--width-cap", type=int, default=5000)
    ap.add_argument("--sample-every", type=int, default=50)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    rng = random.Random(126003)
    rows = []
    died = 0
    capped = 0
    dens_hist: dict[str, int] = {}
    max_dens = (0, 1)
    deficits = []
    for k in range(args.onsets):
        bits = [rng.randint(0, 1) for _ in range(args.root_bits - 1)] + [0]
        row = onset_tree(bits, args.depth, args.width_cap, args.sample_every)
        row["onset_index"] = k
        rows.append(row)
        if row["died_at"] is not None:
            died += 1
        if row["capped"]:
            capped += 1
        if row["died_at"] is None:
            mt, dd = row["max_tail_density"]
            key = f"{mt}/{dd}"
            dens_hist[key] = dens_hist.get(key, 0) + 1
            if mt * max_dens[1] > max_dens[0] * dd:
                max_dens = (mt, dd)
            if "band_deficit" in row:
                deficits.append(row["band_deficit"])
    summary = {
        "onsets": args.onsets,
        "depth": args.depth,
        "died": died,
        "capped": capped,
        "survived": args.onsets - died,
        "max_tail_density_any_onset": list(max_dens),
        "band_deficits_min_max": ([min(deficits), max(deficits)]
                                  if deficits else None),
        "band_onsets_with_survivors": len(deficits),
        "checks": CHECKS,
    }
    print(json.dumps(summary, indent=1), flush=True)
    with open(args.output, "w") as fh:
        json.dump({"summary": summary, "rows": rows,
                   "density_histogram": dens_hist}, fh, indent=1)
    print("MULTI-ONSET PASS", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
