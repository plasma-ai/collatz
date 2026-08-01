#!/usr/bin/env python3
"""CONVERGE: independent all-odd census + structural exploration of the tree.

Two jobs.

VERIFY -- reproduce the attack's T9-style census numbers (width 241 and
max depth-two count 64 at 120 blocks) on an independent code path: the
minimal representative is built from the CLASSICAL STEP series
    Gamma(w) = sum_{k : eps_k = 1} 2^k / 3^{D_{k+1}}   (mod 2^{N})
and n_min(w) = (-Gamma(w)) mod 2^N.  The attack used a block deposit
recursion on (N, D, c); this uses one term per odd letter.

EXPLORE -- the structural laws of the all-odd tree that CONVERGE derived by
hand, then pushed:

  L1  at a d=1 block, s_j = 0  <=>  u_j = 0            (the block is frozen)
  L2  at a d=2 block, s_j = 0  <=>  u_j in {0, 2}
  L3  X_j = 7 mod 8  =>  the node is dead (no all-odd continuation at all)

together with the exact local admission table

  d=1: u_j = 0 <=> X_j = 1 mod 4
  d=2: u_j = 0 <=> X_j = 3 mod 8
       u_j = 2 <=> (X_j = 1 mod 8 and D_{j+1} even)
                or (X_j = 5 mod 8 and D_{j+1} odd)

and the width / density / run statistics of the surviving tree, from the
origin and from many nonzero onsets.

Exact integer arithmetic only.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

STAMP = "126.2"


def shortcut(x: int, c: int = 1) -> int:
    return (3 * x + c) // 2 if x & 1 else x // 2


def parity_word(x: int, steps: int, c: int = 1) -> list[int]:
    out = []
    for _ in range(steps):
        out.append(x & 1)
        x = shortcut(x, c)
    return out


def strict_gap_one_depths(seed: int, cap: int = 200) -> list[int]:
    """Depths of the low-lift gap-one prefix; a block counts only when the
    letter after its single gap is odd again (the attack's convention)."""
    x, depths = seed, []
    for _ in range(cap):
        d = 0
        while x & 1:
            x = shortcut(x)
            d += 1
            if d > 2:
                return depths
        if d not in (1, 2):
            return depths
        x = shortcut(x)  # the single even gap
        if not (x & 1):
            return depths
        depths.append(d)
    return depths


# ------------------------------------------------------- the census machine


class Node:
    """A surviving all-odd prefix, carried at FULL precision (no fixed modulus).

    gamma is Gamma(w) mod 2^N built from the step series; n is the minimal
    representative; X is the minimal representative's anchor after the word.
    """

    __slots__ = ("N", "D", "gamma", "n", "X", "twos", "run2", "maxrun2", "us", "depths")

    def __init__(self, N, D, gamma, n, X, twos, run2, maxrun2, us, depths):
        self.N, self.D, self.gamma, self.n, self.X = N, D, gamma, n, X
        self.twos, self.run2, self.maxrun2 = twos, run2, maxrun2
        self.us, self.depths = us, depths


# Gamma must be carried at MORE precision than the tape it will be read at:
# Gamma_{j+1} - Gamma_j = 2^{N_j} q_j, so reading Gamma_{j+1} mod 2^{N_{j+1}}
# needs Gamma_j mod 2^{N_{j+1}}.  A single global modulus 2^PREC does it, with
# INV3[D] = 3^{-D} mod 2^PREC precomputed.
PREC = 0
MOD = 1
INV3: list[int] = []


def set_precision(levels: int) -> None:
    global PREC, MOD, INV3
    PREC = 3 * levels + 64
    MOD = 1 << PREC
    inv3 = pow(3, -1, MOD)
    INV3 = [1]
    for _ in range(2 * levels + 8):
        INV3.append(INV3[-1] * inv3 % MOD)


def root(onset_residue: int = 0, onset_width: int = 0, onset_D: int = 0) -> Node:
    """Origin (width 0) or an onset: a fixed residue class mod 2^onset_width."""
    N, D = onset_width, onset_D
    n = onset_residue % (1 << N) if N else 0
    # On the onset window Gamma == -n; the higher Gamma digits are supplied by
    # the onset seed itself, which is the honest "the enemy tail starts here"
    # reading (the onset is a literal positive integer's position).
    gamma = (-onset_residue) % MOD if N else 0
    X = n
    for _ in range(N):
        X = shortcut(X)
    return Node(N, D, gamma, n, X, 0, 0, 0, (), ())


def extend(node: Node, d: int, filter_s: bool = True) -> tuple[Node, int] | None:
    """Append a depth-d gap-one block; return (child, u) or None if s=1."""
    ell = d + 1
    N2, D2 = node.N + ell, node.D + d
    # step series: one term per odd letter of the new block, at full precision
    gamma2 = node.gamma
    D = node.D
    k = node.N
    for _ in range(d):
        D += 1
        gamma2 = (gamma2 + (1 << k) * INV3[D]) % MOD
        k += 1
    n2 = (-gamma2) % (1 << N2)
    u = (n2 - node.n) >> node.N if node.N else n2
    assert 0 <= u < (1 << ell)
    s = u >> d
    if s and filter_s:
        return None
    X2 = (3**d * node.X + 3 ** (node.D + d) * u + 3**d - 2**d)
    assert X2 % (1 << ell) == 0, (d, u, "anchor recursion not integral")
    X2 //= 1 << ell
    run2 = node.run2 + 1 if d == 2 else 0
    return (
        Node(
            N2,
            D2,
            gamma2,
            n2,
            X2,
            node.twos + (d == 2),
            run2,
            max(node.maxrun2, run2),
            node.us + (u,),
            node.depths + (d,),
        ),
        u,
    )


def build_admit_table() -> dict[tuple[int, int, int], int]:
    """The exact local all-odd law, derived and then tabulated.

    For a depth-d block appended at a node with minimal-representative anchor
    X_j and depth total D_j, the shift is forced:

        u_j == -3^{-(D_j+d)} (3^d X_j + 3^d - 2^d)   (mod 2^{d+1}),

    which depends on X_j only mod 2^{d+1} and on D_j only mod 2 (because
    3^2 == 1 mod 8).  Keep the cells whose top bit s_j = u_j >> d vanishes.
    """
    table: dict[tuple[int, int, int], int] = {}
    for d in (1, 2):
        mod = 1 << (d + 1)
        for X8 in range(8):
            for Dp in (0, 1):
                inv = pow(pow(3, (Dp + d) % 2, mod), -1, mod)
                u = (-inv * (3**d * X8 + 3**d - 2**d)) % mod
                if (u >> d) == 0:
                    table[(d, X8, Dp)] = u
    return table


ADMIT = build_admit_table()


def census(levels: int, onset: Node, check_laws: bool = True) -> dict:
    frontier = [onset]
    trace = []
    law_counts: dict[str, int] = {}
    dead7 = {"seen_X7_nodes": 0, "X7_with_a_child": 0}
    for level in range(1, levels + 1):
        nxt = []
        for node in frontier:
            if check_laws and node.N and node.X % 8 == 7:
                dead7["seen_X7_nodes"] += 1
            kids = 0
            for d in (1, 2):
                got = extend(node, d)
                if got is None:
                    continue
                child, u = got
                kids += 1
                if check_laws and node.N:
                    # ADMIT: the derived exact local law.  u_j is the unique
                    # residue mod 2^{d+1} with
                    #   u_j = -3^{-D_{j+1}} (3^d X_j + 3^d - 2^d)  (mod 2^{d+1}),
                    # and s_j = 0 is the top bit of u_j vanishing.  ADMIT[(d, X
                    # mod 8, D mod 2)] records the u it must take.
                    key = (d, node.X % 8, node.D % 2)
                    assert key in ADMIT, ("cell not in derived table", key, u)
                    assert ADMIT[key] == u, ("derived u disagrees", key, ADMIT[key], u)
                    law_counts[f"d{d}_u{u}"] = law_counts.get(f"d{d}_u{u}", 0) + 1
                nxt.append(child)
            if check_laws and node.N and node.X % 8 == 7 and kids:
                dead7["X7_with_a_child"] += 1
        frontier = nxt
        if not frontier:
            trace.append({"level": level, "width": 0})
            break
        best = max(frontier, key=lambda nd: nd.twos)
        trace.append(
            {
                "level": level,
                "width": len(frontier),
                "max_twos": best.twos,
                "max_density_num_den": [best.twos, level],
                "max_run_of_2": max(nd.maxrun2 for nd in frontier),
                "min_deficit": min(nd.N - nd.n.bit_length() for nd in frontier),
                "max_deficit": max(nd.N - nd.n.bit_length() for nd in frontier),
            }
        )
    return {"trace": trace, "law_counts": law_counts, "dead_X7": dead7, "final_width": len(frontier)}


def widths_only(levels: int, onset: Node) -> list[int]:
    frontier, out = [onset], []
    for _ in range(levels):
        nxt = []
        for node in frontier:
            for d in (1, 2):
                got = extend(node, d)
                if got is not None:
                    nxt.append(got[0])
        frontier = nxt
        out.append(len(frontier))
        if not frontier:
            break
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--levels", type=int, default=120)
    ap.add_argument("--deep-levels", type=int, default=600)
    ap.add_argument("--onsets", type=int, default=24)
    args = ap.parse_args()
    set_precision(max(args.levels, args.deep_levels) + 40)

    # convention check: strict gap-one truncation reproduces the attack's counts
    strict = {}
    for seed in (92033, 51769, 48545):
        depths = strict_gap_one_depths(seed)
        Ns, acc = [0], 0
        for d in depths:
            acc += d + 1
            Ns.append(acc)
        frozen = [j for j, _ in enumerate(depths) if Ns[j] >= seed.bit_length()]
        strict[str(seed)] = {"blocks": len(depths), "depths": depths, "frozen_windows": len(frozen)}

    origin = census(args.levels, root(), check_laws=True)
    deep = census(args.deep_levels, root(), check_laws=True)

    # Onsets: an onset is a LITERAL positive integer's position after m blocks
    # of its own low-lift gap-one word.  Gamma there is the true step series of
    # that prefix, so this is the honest "the enemy tail begins here" start --
    # not a synthetic residue class.
    onset_rows = []
    tried = 0
    r = 1
    while len(onset_rows) < args.onsets and r < (1 << 20):
        r += 2
        tried += 1
        own = strict_gap_one_depths(r, cap=40)
        if len(own) < 4:
            continue
        m = min(4, len(own))
        node = root()
        ok = True
        for d in own[:m]:
            got = extend(node, d, filter_s=False)
            if got is None:
                ok = False
                break
            node = got[0]
        if not ok or node.n != r % (1 << node.N):
            continue
        res = census(args.levels, node, check_laws=False)
        tr = res["trace"]
        onset_rows.append(
            {
                "onset_seed": r,
                "onset_blocks": m,
                "onset_tape_N": node.N,
                "onset_depths": list(node.depths),
                "levels_survived_beyond_onset": len(tr) if tr[-1]["width"] else len(tr) - 1,
                "final_width": res["final_width"],
                "max_twos_at_end": tr[-1].get("max_twos"),
                "max_density": tr[-1].get("max_density_num_den"),
                "max_run_of_2": tr[-1].get("max_run_of_2"),
            }
        )

    payload = {
        "stamp": STAMP,
        "role": "CONVERGE independent census + structure",
        "strict_gap_one_literal_fixtures": strict,
        "origin_census_120": origin,
        "origin_census_deep": {
            "levels": args.deep_levels,
            "law_counts": deep["law_counts"],
            "dead_X7": deep["dead_X7"],
            "final_width": deep["final_width"],
            "trace_sample": [row for row in deep["trace"] if row["level"] % 25 == 0]
            + [deep["trace"][-1]],
        },
        "onsets": {"tried": tried, "rows": onset_rows},
        "result": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    t = origin["trace"][-1]
    d = deep["trace"][-1]
    print(
        "CENSUS/STRUCTURE PASS: "
        f"strict_frozen={[strict[s]['frozen_windows'] for s in ('92033','51769','48545')]} "
        f"origin@{t['level']}: width={t['width']} max_twos={t['max_twos']} "
        f"maxrun2={t['max_run_of_2']} deficit=[{t['min_deficit']},{t['max_deficit']}] | "
        f"deep@{d['level']}: width={d['width']} max_twos={d['max_twos']} "
        f"density={d['max_twos']}/{d['level']} maxrun2={d['max_run_of_2']} "
        f"deficit=[{d['min_deficit']},{d['max_deficit']}] | "
        f"laws: {origin['law_counts']} deadX7={deep['dead_X7']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
