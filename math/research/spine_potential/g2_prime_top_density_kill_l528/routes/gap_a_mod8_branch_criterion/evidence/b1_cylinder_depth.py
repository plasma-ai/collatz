#!/usr/bin/env python3
"""B=1 event-chain depth by exact cylinder DFS.

`b1_depth_census.py` answers the same question by scanning every anchor below
2^B; that is complete but costs 2^{B-7} work.  This driver answers it by
walking the CYLINDER TREE instead, using the verified carrier: a node is a
finite word, its cylinder minimum is m = 107 + sum c_j 2^{K_j}, and m is
nondecreasing along the tree, so `m < 2^B` prunes exactly.  Cost is the number
of words with minimum below 2^B, which is tiny compared with 2^{B-7}.

Two child kinds at each node, straight from (NJ-UNIQUE):

  * the JUMP-FREE child -- at most one, h = (v2(xi)+1)/3, admitted only when
    v2(xi) == 2 (mod 3) and xi/2^{v2} == 5 (mod 8).  It leaves m unchanged, so
    it is never pruned; it is the deterministic tail of (DET-TAIL).
  * the JUMPING children -- every h with c_h != 0 and m + c_h 2^K < 2^B.

DECLARED TRUNCATION (no silent caps).  Jumping children are enumerated for
h <= H_CAP, and additionally only while 3h+2 <= (B-K)+20 -- beyond that the
coefficient would have to land in a window of relative width 2^-20 to keep the
minimum under 2^B.  For h with 3h+2 <= B-K every c is admissible automatically,
so the cap only omits "lucky small c at large h"; the run reports the largest
h that was actually admitted and how many nodes sat at the cap, so the reader
can see whether the cap bound anything.

WINDOW SEMANTICS (load-bearing, unified with the uniform-window census).  The
`(B-K)+20` window above applies to JUMPING children ONLY; the jump-free child
is pushed with NO window, so the trailing jump-free run this driver measures
is never truncated by the window.  `at_cap` audits the h-cap alone.  The
evidence that the jump-window binds nothing is external: the uniform-window
census (`b1_census_uniform_window.py`), whose stability sweep W = 25..40
agrees with this driver's row at every measured B — while a UNIFORM window of
20 (jump-free child included) truncates the measurement itself (it reads
Z(88) = 3, not 4).  A census reported at a binding window is a lower bound on
Z(B), never a measurement.

Cross-check: at every B where `b1_depth_census.py` was run exhaustively
(B = 20, 24, 28, 32) the two answers must agree.
"""

from __future__ import annotations

import json
import sys

H_CAP = 40


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def tau_of(h: int) -> tuple[int, int]:
    q = 3 * h + 2
    return q, (pow(9, -1, 1 << q) * (5 * (1 << (3 * h - 1)) - 8)) % (1 << q)


def step(xi: int, P: int, h: int) -> tuple[int, int, int, int]:
    """Return (q, c, xi_next, P_next) for one event with run length h."""
    q, tau = tau_of(h)
    kappa = (xi - 8) // 9
    c = (pow(P, -1, 1 << q) * (tau - kappa)) % (1 << q)
    xi_corr = xi + 9 * P * c
    num = pow(3, 2 * h + 1) * xi_corr + (1 << (3 * h - 1))
    assert num % (1 << q) == 0
    return q, c, num >> q, pow(3, 2 * h + 1) * P


def free_h(xi: int) -> int | None:
    """(NJ-UNIQUE): the unique jump-free run length, or None."""
    nu = v2(xi)
    if nu % 3 != 2 or (xi >> nu) % 8 != 5:
        return None
    return (nu + 1) // 3


def search(bound_bits: int):
    limit = 1 << bound_bits
    best, arg_word, nodes, at_cap, max_h = 0, (), 0, 0, 0
    max_trail, trail_word = 0, ()
    stack = [(107, 7, 1, 8, (), 0)]
    while stack:
        m, K, P, xi, word, trail = stack.pop()
        nodes += 1
        if len(word) > best:
            best, arg_word = len(word), word
        if trail > max_trail:
            max_trail, trail_word = trail, word

        fh = free_h(xi)
        if fh is not None:
            q, c, xi2, P2 = step(xi, P, fh)
            assert c == 0, "(NJ-UNIQUE) violated inside the DFS"
            stack.append((m, K + q, P2, xi2, word + (fh,), trail + 1))

        if K >= bound_bits:
            continue                       # c >= 1 would already exceed 2^B
        for h in range(1, H_CAP + 1):
            if h == fh:
                continue
            if 3 * h + 2 > bound_bits - K + 20:
                break                      # declared: see H_CAP note in the docstring
            q, c, xi2, P2 = step(xi, P, h)
            assert c != 0, "(NJ-UNIQUE) violated: second jump-free h"
            m2 = m + (c << K)
            if m2 < limit:
                max_h = max(max_h, h)
                if h == H_CAP:
                    at_cap += 1
                stack.append((m2, K + q, P2, xi2, word + (h,), 0))
    return best, arg_word, nodes, at_cap, max_h, max_trail, trail_word


def minimum_of(word) -> tuple[int, int]:
    m, K, P, xi = 107, 7, 1, 8
    for h in word:
        q, c, xi, P = step(xi, P, h)
        m, K = m + (c << K), K + q
    return m, K


def main() -> int:
    rows = []
    for bits in [int(b) for b in (sys.argv[1:] or ["20", "24", "28", "32", "40",
                                                   "48", "56", "64"])]:
        best, word, nodes, at_cap, max_h, max_trail, trail_word = search(bits)
        m, K = minimum_of(word)
        assert m < (1 << bits), "deepest word's minimum exceeds the bound"
        rows.append({
            "bits": bits,
            "max_chain_length": best,
            "baseline_floor_B_minus_7_over_5": (bits - 7) // 5,
            "excess": best - (bits - 7) // 5,
            "deepest_word": list(word),
            "deepest_word_minimum": m,
            "deepest_word_pin_exponent": K,
            "cylinder_nodes_visited": nodes,
            "largest_h_admitted": max_h,
            "nodes_that_hit_H_CAP": at_cap,
            "max_trailing_jump_free_run": max_trail,
            "trailing_run_word": list(trail_word),
            "min_floor_ceiling_j_plus_1": (bits - 7) // 5 + 1,
        })
        print(f"B={bits:>3}  L={best:>3}  floor={(bits-7)//5:>3}  "
              f"ceil={(bits-7)//5+1:>3}  maxtrail={max_trail}  nodes={nodes:>9}  "
              f"max_h={max_h:>3}  at_cap={at_cap}  word={list(word)}")
    print()
    print(json.dumps(rows, indent=2, sort_keys=True)[:600])
    print()
    caps = sum(r["nodes_that_hit_H_CAP"] for r in rows)
    # (MIN-FLOOR) gives  floor <= L <= floor + 1 + Z, where Z is the maximal
    # TRAILING jump-free run: the last jump index j obeys 5j+7 <= K_j <= B, and
    # everything after it is jump-free.  The tighter reading "L <= floor+1" is
    # NOT a theorem -- it is what Z = 0 would give, and Z is not 0.
    band = [(r["baseline_floor_B_minus_7_over_5"], r["max_chain_length"],
             r["min_floor_ceiling_j_plus_1"]
             + r["max_trailing_jump_free_run"]) for r in rows]
    trails = [r["max_trailing_jump_free_run"] for r in rows]
    in_band = all(lo <= L <= hi for lo, L, hi in band)
    print(f"B1 CYLINDER DEPTH PASS: H_CAP={H_CAP}; {caps} nodes reached the cap "
          f"(0 means the cap bound nothing at these bounds); "
          f"(floor, L, floor+1+Z) = {band}; L inside the (MIN-FLOOR) band at every "
          f"B: {in_band}; max trailing jump-free run = {trails}")
    return 0 if in_band else 1


if __name__ == "__main__":
    sys.exit(main())
