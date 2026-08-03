#!/usr/bin/env python3
"""RESOLVE 126.2 — third code path on the frozen-seed identity chain.

Independent of BOTH prior paths:
  * attack (frozen_seed_driver.py): builds c_j by L647's deposit recursion.
  * converge (independent_check.py): builds Gamma from the classical
    per-letter series and slices digits of (-n) mod 2^N.
This script computes c_j DIRECTLY FROM MASTER AS A DEFINITION on literal
shortcut orbits: c_j := 2^{N_j} x_j - 3^{D_j} n, with x_j the actual orbit
value after N_j shortcut steps.  Everything else (recursion, valuations,
window law, tautology, sixteen-cell law) is then CHECKED against that
ground truth.  Exact integer arithmetic throughout; no floats.

Checks (each an assert with a descriptive tuple):
  A. literal positive prefixes 92033/51769/48545:
     A1  c_0 = 0 and L647's c-scaled recursion holds at every block;
     A2  v2(Gamma_{j+1}-Gamma_j) = N_j exactly (2-adic, mod 2^M);
     A3  n == -Gamma_j mod 2^{N_j} at every block;
     A4  window law: W_0 = 2^l - u_0 (NO borrow at j=0) and
         W_j = 2^l - 1 - u_j for j >= 1 (borrow present);
         plus: the UNQUALIFIED law W_0 = 2^l-1-u_0 FAILS at j=0 whenever
         u_0 >= 1 (re-test of CONVERGE's defect finding on SUMMARY C1);
     A5  frozen tautology, three faces at every block j>=1:
         [u_j==0] <=> [W_j all-ones] <=> [3^d X_j + (3^d-2^d) == 0 mod 2^{d+1}]
         with X_j the MINIMAL-REPRESENTATIVE anchor; and the true-anchor
         integrality face 3^d x_j + (3^d-2^d) == 0 mod 2^{d+1} holds at
         EVERY realized block (any u) — the tautology's source;
     A6  strict-convention terminal frozen window counts == [4,3,2].
  B. red fixtures nu=1 ([1]^inf), nu=-5 ([2]^inf), twin 5-7-10 (c=-1):
     closed forms, two-sided limits, window content (all-ones vs zeros),
     deposit signs.
  C. affine covariance: k*n under 3x+k*c replays the word with c_j -> k*c_j
     (k in {5, 5077565}).
  D. the (N1) sixteen-cell all-odd local law, re-derived by DIRECT
     ENUMERATION on my own tree (no closed form consumed): for every node
     and d in {1,2}, the unique u in [0,2^{d+1}) whose refined seed
     realizes (odd^d, even) is found by simulating candidate seeds; it is
     then compared against (N1)'s closed form AND (N1)'s table, including
     the dead-cell law (X=7 mod 8 both parities; X=4 mod 8 D odd; X=6
     mod 8 D even).  Tree grown to --blocks levels; width and max depth-2
     count reported (cross-check: attack census width 241, max 64 at 120).
     (N3) deficit-reset law checked at every tree edge.
Output: JSON via --output; prints one PASS line.
"""

import argparse
import json
import sys


def v2(x):
    assert x != 0
    return (x & -x).bit_length() - 1


def shortcut_orbit(n, c, steps):
    """Values x_0=n, x_1, ..., x_steps under S(x)=(3x+c)/2 if odd, x/2 if even."""
    xs = [n]
    x = n
    for _ in range(steps):
        if x % 2 != 0:
            x = (3 * x + c) // 2
        else:
            x //= 2
    # recompute keeping the list (cheap; steps are small)
    xs = [n]
    x = n
    for _ in range(steps):
        x = (3 * x + c) // 2 if x % 2 != 0 else x // 2
        xs.append(x)
    return xs


def parse_gap_one_blocks(n, c, max_steps=4000):
    """Parse the maximal STRICT gap-one low-lift block prefix of n's orbit.

    Block = d odd letters (1<=d<=2) then exactly one even letter, and the
    letter after the gap must be odd again (strict convention: the last
    block is only counted if its successor letter is odd).
    Returns (depths, xs_at_boundaries) where xs_at_boundaries[j] is the
    orbit value after N_j steps (N_0 = 0).
    """
    xs = shortcut_orbit(n, c, max_steps)
    par = [x % 2 for x in xs]
    depths = []
    bounds = [0]
    i = 0
    while True:
        d = 0
        while i + d < max_steps and par[i + d] == 1:
            d += 1
        if d == 0 or d > 2:
            break
        # need the even gap letter and the strict peek beyond it
        if i + d + 1 >= max_steps:
            break
        if par[i + d] != 0:
            break  # cannot happen (run ended) but keep the guard
        if par[i + d + 1] != 1:
            break  # gap of >= 2: strict convention stops BEFORE this block
        depths.append(d)
        i += d + 1
        bounds.append(i)
    return depths, [xs[b] for b in bounds]


def check_literal(n, c, tag, results):
    """Checks A1-A5 (and B/C reuse this) on seed n with affine constant c."""
    depths, xb = parse_gap_one_blocks(n, c)
    J = len(depths)
    assert J >= 2, (tag, "need at least two blocks", J)
    N = [0]
    D = [0]
    for d in depths:
        N.append(N[-1] + d + 1)
        D.append(D[-1] + d)
    M = N[-1] + 16
    mod = 1 << M

    cs = []
    for j in range(J + 1):
        cj = (1 << N[j]) * xb[j] - 3 ** D[j] * n  # MASTER as a definition
        cs.append(cj)
    assert cs[0] == 0, (tag, "c_0", cs[0])

    gammas = []
    for j in range(J + 1):
        inv3 = pow(3 ** D[j], -1, mod)
        gammas.append((cs[j] * inv3) % mod)

    frozen_flags = []
    for j in range(J):
        d = depths[j]
        ell = d + 1
        # A1: L647 recursion, c-scaled
        assert cs[j + 1] == 3 ** d * cs[j] + c * (1 << N[j]) * (3 ** d - 2 ** d), (
            tag, "A1 recursion", j)
        # A2: exact valuation of the Gamma increment
        diff = (gammas[j + 1] - gammas[j]) % mod
        assert diff != 0 and v2(diff) == N[j], (tag, "A2 v2", j, v2(diff), N[j])
        # A3: n == -Gamma_j mod 2^{N_j}  (j>=1 to have a nonempty prefix)
        if j >= 1:
            assert (n + gammas[j]) % (1 << N[j]) == 0, (tag, "A3", j)
        # window quantities
        u = ((n % (1 << N[j + 1])) - (n % (1 << N[j]))) >> N[j]
        u %= 1 << ell
        W = (gammas[j + 1] % (1 << N[j + 1])) >> N[j]
        if j == 0:
            # A4 at j=0: no borrow (n_0 = 0).  u_0 >= 1 for odd n.
            if c > 0 and n > 0:
                assert W == ((1 << ell) - u) % (1 << ell), (tag, "A4 j0", W, u)
                assert W != (1 << ell) - 1 - u, (
                    tag, "A4 j0 defect-retest: unqualified law must FAIL", W, u)
        else:
            assert W == (1 << ell) - 1 - u, (tag, "A4", j, W, u)
            # A5: the frozen tautology (minimal-representative anchor)
            nj = n % (1 << N[j])
            Xj = (3 ** D[j] * nj + cs[j]) // (1 << N[j])
            assert (3 ** D[j] * nj + cs[j]) % (1 << N[j]) == 0, (tag, "A5 int", j)
            face_admission = (3 ** d * Xj + c * (3 ** d - 2 ** d)) % (1 << (d + 1)) == 0
            face_window = W == (1 << ell) - 1
            face_frozen = u == 0
            assert face_admission == face_window == face_frozen, (
                tag, "A5 tautology", j, face_admission, face_window, face_frozen)
            frozen_flags.append(face_frozen)
        # A5 (source): TRUE-anchor integrality at every realized block
        assert (3 ** d * xb[j] + c * (3 ** d - 2 ** d)) % (1 << (d + 1)) == 0, (
            tag, "A5 true-anchor integrality", j)

    # terminal frozen run length (strict convention), over j>=1 blocks
    term = 0
    for f in reversed(frozen_flags):
        if f:
            term += 1
        else:
            break
    results[tag] = {"blocks": J, "depths_head": depths[:8],
                    "terminal_frozen": term, "N_final": N[-1]}
    return term


def check_fixtures(results):
    # nu = 1: word [1]^inf from seed 1
    n, c = 1, 1
    xs = shortcut_orbit(n, c, 40)
    for j in range(10):
        assert xs[2 * j] == 1 and xs[2 * j + 1] == 2, ("nu=1 orbit", j)
    M = 90
    mod = 1 << M
    for j in range(1, 13):
        cj = (1 << (2 * j)) * 1 - 3 ** j * 1
        gam = (cj * pow(3 ** j, -1, mod)) % mod
        # Gamma_j = (4/3)^j - 1 exactly
        assert cj == 4 ** j - 3 ** j, ("nu=1 c_j closed form", j)
        # windows j>=1 are all-ones (u_j = 0):
        if j >= 1:
            W = (gam % (1 << (2 * j))) >> (2 * (j - 1))
            assert W == 3, ("nu=1 all-ones window", j, W)
    results["nu=1"] = {"word": "[1]^inf", "windows": "all-ones from j=1", "ok": True}

    # nu = -5: word [2]^inf from seed -5 (2-adic; deposits positive, plus lane)
    n, c = -5, 1
    xs = shortcut_orbit(n, c, 30)
    assert xs[0] == -5 and xs[1] == -7 and xs[2] == -10 and xs[3] == -5, "nu=-5 orbit"
    for j in range(1, 9):
        cj = (1 << (3 * j)) * xs[(3 * j) % 3 and 0 or 0] - 3 ** (2 * j) * n
        # anchors cycle with period 1 block: x at every boundary is -5
        cj = (1 << (3 * j)) * (-5) - 3 ** (2 * j) * (-5)
        assert cj == 5 * (9 ** j - 8 ** j), ("nu=-5 c_j closed form", j)
        gam = (cj * pow(3 ** (2 * j), -1, mod)) % mod
        # Gamma -> 5 2-adically: v2(Gamma_j - 5) = 3j
        dgam = (gam - 5) % mod
        assert dgam != 0 and v2(dgam) == 3 * j, ("nu=-5 v2", j)
        # high windows of Gamma_inf = 5 are ZERO (5 = 101b sits below bit 3)
        if j >= 2:
            W = (5 % (1 << (3 * j))) >> (3 * (j - 1))
            assert W == 0, ("nu=-5 zero window", j, W)
    results["nu=-5"] = {"word": "[2]^inf", "Gamma_limit": 5,
                        "windows": "zero above bit 3", "ok": True}

    # twin: 5 -> 7 -> 10 -> 5 under 3x-1 (c = -1)
    n, c = 5, -1
    xs = shortcut_orbit(n, c, 30)
    assert xs[0] == 5 and xs[1] == 7 and xs[2] == 10 and xs[3] == 5, "twin orbit"
    for j in range(1, 9):
        cj = (1 << (3 * j)) * 5 - 3 ** (2 * j) * 5
        assert cj == -5 * (9 ** j - 8 ** j) and cj < 0, ("twin deposits negative", j)
        gam = (cj * pow(3 ** (2 * j), -1, mod)) % mod
        # Gamma -> -5 2-adically; nu = -Gamma = 5 = the positive twin seed
        dgam = (gam - (mod - 5)) % mod
        assert dgam != 0 and v2(dgam) == 3 * j, ("twin v2", j)
        # windows of Gamma_inf = -5 = ...111011: all-ones from bit 3 up
        if j >= 2:
            W = ((mod - 5) % (1 << (3 * j))) >> (3 * (j - 1))
            assert W == 7, ("twin all-ones window", j, W)
    results["twin"] = {"word": "[2]^inf under 3x-1", "Gamma_limit": -5,
                       "nu": 5, "windows": "all-ones (twin-transportable)",
                       "deposit_sign": "negative", "ok": True}


def check_covariance(results):
    """k*n under 3x+k replays n's 3x+1 word with c_j scaled by k."""
    base = 92033
    depths0, xb0 = parse_gap_one_blocks(base, 1)
    for k in (5, 5077565):
        depths, xb = parse_gap_one_blocks(base * k, k)
        assert depths[:len(depths0)] == depths0, ("covariance word", k)
        N = 0
        D = 0
        for j, d in enumerate(depths0):
            cj0 = (1 << N) * xb0[j] - 3 ** D * base
            cjk = (1 << N) * xb[j] - 3 ** D * base * k
            assert cjk == k * cj0, ("covariance c_j scaling", k, j)
            N += d + 1
            D += d
    results["covariance"] = {"k_tested": [5, 5077565], "ok": True}


# ---------- the (N1) law by direct enumeration ----------

def forced_u_by_simulation(X, Dpar_unused, d, threeD):
    """The unique u in [0, 2^{d+1}) such that the seed refined by u realizes
    the block (odd^d, even) — found by simulating X' = X + 3^D * u."""
    hits = []
    for u in range(1 << (d + 1)):
        y = X + threeD * u
        ok = True
        for _ in range(d):
            if y % 2 == 0:
                ok = False
                break
            y = (3 * y + 1) // 2
        if ok and y % 2 == 0:
            hits.append(u)
    assert len(hits) == 1, ("forced u not unique", X, d, hits)
    return hits[0]


N1_TABLE = {
    # (X mod 8) -> {(d, D mod 2): forced u or None (dead)}
    0: {(1, 0): 1, (1, 1): None, (2, 0): 3, (2, 1): 1},
    1: {(1, 0): 0, (1, 1): 0, (2, 0): 2, (2, 1): None},
    2: {(1, 0): None, (1, 1): 1, (2, 0): 1, (2, 1): 3},
    3: {(1, 0): None, (1, 1): None, (2, 0): 0, (2, 1): 0},
    4: {(1, 0): 1, (1, 1): None, (2, 0): None, (2, 1): None},
    5: {(1, 0): 0, (1, 1): 0, (2, 0): None, (2, 1): 2},
    6: {(1, 0): None, (1, 1): 1, (2, 0): None, (2, 1): None},
    7: {(1, 0): None, (1, 1): None, (2, 0): None, (2, 1): None},
}


def check_n1_tree(blocks, results):
    """Grow the all-odd (s=0) gap-one low-lift tree from the empty word by
    DIRECT ENUMERATION; verify the closed form and the table at every
    transition; verify the dead-cell law; verify (N3); report widths."""
    # node: (n, N, D, X, deficit-relevant data); root = empty word
    nodes = [(1, 0, 0, 1)]  # minimal representative 1, X_0 = 1
    transitions = 0
    disagreements = 0
    dead_x7_nodes = 0
    dead_x7_children = 0
    widths = []
    counts = {}
    spot = 0
    for level in range(blocks):
        nxt = []
        for (n, Nn, Dn, X) in nodes:
            threeD = 3 ** Dn
            if X % 8 == 7:
                dead_x7_nodes += 1
            for d in (1, 2):
                u_sim = forced_u_by_simulation(X, None, d, threeD)
                # (N1) closed form: u = -3^{-(D+d)} (3^d X + 3^d - 2^d) mod 2^{d+1}
                m = 1 << (d + 1)
                u_cf = (-pow(3, -(Dn + d), m) * (3 ** d * X + 3 ** d - 2 ** d)) % m
                # table entry
                cell = N1_TABLE[X % 8][(d, Dn % 2)]
                alive_sim = u_sim < (1 << d)
                transitions += 1
                if u_sim != u_cf:
                    disagreements += 1
                if cell is None:
                    if alive_sim:
                        disagreements += 1
                else:
                    if (not alive_sim) or cell != u_sim:
                        disagreements += 1
                counts[(d, u_sim)] = counts.get((d, u_sim), 0) + 1
                if alive_sim:
                    if X % 8 == 7:
                        dead_x7_children += 1
                    n2 = n + (1 << Nn) * u_sim
                    N2 = Nn + d + 1
                    D2 = Dn + d
                    Xmid = X + threeD * u_sim
                    num = 3 ** d * Xmid + (3 ** d - 2 ** d)
                    assert num % (1 << (d + 1)) == 0, ("child integrality", n, d)
                    X2 = num // (1 << (d + 1))
                    # (N3): deficit reset law at this edge
                    defic1 = Nn - n.bit_length()
                    defic2 = N2 - n2.bit_length()
                    if u_sim != 0:
                        assert n2 >= (1 << Nn) and defic2 <= d, ("N3 reset", n, d, defic2)
                    else:
                        assert defic2 == defic1 + d + 1, ("N3 accumulate", n, d)
                    nxt.append((n2, N2, D2, X2))
        # spot-check a few nodes per level by full orbit re-simulation
        for (n2, N2, D2, X2) in nxt[:2]:
            xs = shortcut_orbit(n2, 1, N2)
            assert xs[N2] == X2, ("anchor spot-check", n2, N2)
            spot += 1
        nodes = nxt
        widths.append(len(nodes))
    # max depth-2 count at final level: recover D from word length: D = ... use D directly
    maxD2 = 0
    for (n, Nn, Dn, X) in nodes:
        # blocks so far = `blocks`; depth-2 count = Dn - blocks (d in {1,2})
        maxD2 = max(maxD2, Dn - blocks)
    results["N1_tree"] = {
        "levels": blocks,
        "final_width": widths[-1],
        "max_depth2_count_at_final": maxD2,
        "transitions_checked": transitions,
        "disagreements": disagreements,
        "dead_X7_nodes_seen": dead_x7_nodes,
        "dead_X7_children": dead_x7_children,
        "forced_u_counts": {f"d{d}_u{u}": v for (d, u), v in sorted(counts.items())},
        "anchor_spot_checks": spot,
    }
    assert disagreements == 0, ("N1 disagreements", disagreements)
    assert dead_x7_children == 0, ("X7 dead-cell law violated", dead_x7_children)
    return widths


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    ap.add_argument("--blocks", type=int, default=120)
    args = ap.parse_args()

    results = {"stamp": "126.2", "seat": "RESOLVE", "code_path": "third"}
    terms = []
    for seed in (92033, 51769, 48545):
        terms.append(check_literal(seed, 1, f"seed_{seed}", results))
    assert terms == [4, 3, 2], ("A6 strict terminal frozen counts", terms)
    check_fixtures(results)
    check_covariance(results)
    check_n1_tree(args.blocks, results)

    with open(args.output, "w") as fh:
        json.dump(results, fh, indent=1, sort_keys=True)
    t = results["N1_tree"]
    print(f"RESOLVE VERIFIER PASS: literal_frozen={terms} "
          f"tree_width@{args.blocks}={t['final_width']} maxD2={t['max_depth2_count_at_final']} "
          f"transitions={t['transitions_checked']} disagreements=0 "
          f"deadX7={t['dead_X7_nodes_seen']}/0-children")
    return 0


if __name__ == "__main__":
    sys.exit(main())
