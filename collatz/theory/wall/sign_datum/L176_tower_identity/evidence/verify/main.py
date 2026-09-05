#!/usr/bin/env python3
"""L176 second route: blind rig re-enumeration past the fence.

Independent reimplementation sharing no code with main.py, from the
statement alone: backward tree (children of odd v
are odd positive (2^s v - c)/3, s >= 1), closed-sum channel
R(w) = sum_i 3^{i-1} 2^{s_{i+1}+...+s_r}, and the recursion
R_j = 2^{s_j} R_{j-1} + 3^{j-1} from R_0 = 0 (root-down letters).
At every node of both-sign trees checks, as exact integers:
  (1) identity 3^r v_r = 2^E N - c R(w)
  (2) closed sum == recursion
  (3) pullback equivalence: 2^{i0} v_r <= 3^{b0} N
      iff 2^{i0+E} N <= 3^{b0+r} N + c 2^{i0} R(w), over an (i0, b0) grid
  (4) face disagreement: A := 2^{i0+E} N - 2^{i0} 3^r v_r computed from
      chain values equals c 2^{i0} R(w) exactly
Sweeps in-fence (odd roots < 200, depth 5, letters <= 12, i0 <= 12,
b0 <= 8), then PAST the fence deliberately (roots {11, 13, 121, 331,
999}, depth 7, letters <= 14, i0 <= 16, b0 <= 9). Exit 0 iff all pass.
Quick mode: depth 4, letters <= 6, roots < 60.
"""
import sys

QUICK = "--quick" in sys.argv


def closed_R(word):
    r = len(word)
    tot = 0
    for i in range(1, r + 1):
        tail = sum(word[i:])  # s_{i+1} + ... + s_r  (word is 0-indexed)
        tot += 3 ** (i - 1) * 2 ** tail
    return tot


def rec_R(word):
    R = 0
    for j, s in enumerate(word, start=1):
        R = 2 ** s * R + 3 ** (j - 1)
    return R


def check_node(N, c, word, chain, i0max, b0max):
    r = len(word)
    E = sum(word)
    v_r = chain[-1]
    Rc = closed_R(word)
    Rr = rec_R(word)
    assert Rc == Rr, f"closed/recursion split N={N} c={c} w={word}: {Rc} != {Rr}"
    assert 3 ** r * v_r == 2 ** E * N - c * Rc, \
        f"identity fails N={N} c={c} w={word}"
    for i0 in range(0, i0max + 1):
        lhsA = 2 ** (i0 + E) * N - 2 ** i0 * 3 ** r * v_r
        assert lhsA == c * 2 ** i0 * Rc, \
            f"face disagreement N={N} c={c} w={word} i0={i0}"
        for b0 in range(0, b0max + 1):
            cut = 2 ** i0 * v_r <= 3 ** b0 * N
            pull = 2 ** (i0 + E) * N <= 3 ** (b0 + r) * N + c * 2 ** i0 * Rc
            assert cut == pull, \
                f"pullback split N={N} c={c} w={word} i0={i0} b0={b0}"


def sweep(roots, c, depth, smax, i0max, b0max):
    n_nodes = 0
    for N in roots:
        stack = [(N, (), (N,))]
        while stack:
            v, word, chain = stack.pop()
            if len(word) > 0:
                check_node(N, c, word, chain, i0max, b0max)
                n_nodes += 1
            if len(word) < depth:
                for s in range(1, smax + 1):
                    num = 2 ** s * v - c
                    if num > 0 and num % 3 == 0:
                        u = num // 3
                        if u % 2 == 1:
                            stack.append((u, word + (s,), chain + (u,)))
    return n_nodes


def main():
    if QUICK:
        roots = [n for n in range(1, 60, 2)]
        legs = [(roots, 4, 6, 8, 6)]
    else:
        roots = [n for n in range(1, 200, 2)]
        past = [11, 13, 121, 331, 999]
        legs = [(roots, 5, 12, 12, 8),   # in-fence: depth 5, letters 12
                (past, 7, 14, 16, 9)]   # past the fence deliberately
    total = 0
    for rts, depth, smax, i0max, b0max in legs:
        for c in (+1, -1):
            total += sweep(rts, c, depth, smax, i0max, b0max)
    print(f"OK atk_rig_sweep: {total} nodes checked "
          f"(identity, closed==rec, pullback grid, face-A) both signs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
