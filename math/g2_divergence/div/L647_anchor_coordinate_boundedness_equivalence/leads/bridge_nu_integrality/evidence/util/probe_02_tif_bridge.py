#!/usr/bin/env python3
"""Pre-spawn probes for the L647<->L601 unification bridge survey (02_tif_bridge).

PROBE 1 (bridge identity chain, exhaustive small scope):
  For every block word over alphabet {(d,g): 1<=d,g<=3}, length <= 4, at every
  block prefix j:
    (a) letter carry C_{N_j} (L601 recursion) == block carry c_j (deposit rec.)
        and O_{N_j} == D_j;
    (b) the nu-residue R = [-c_j 3^{-D_j}]_{2^{N_j}} is ODD, and R itself
        follows the word prefix under T (so R = n_min(j), the least positive
        cylinder member, since the class is exactly {== R mod 2^{N_j}});
    (c) A1 in the R coordinate: rep_{3^{D_j}}(c_j 2^{-N_j}) * 2^{N_j}
        == 3^{D_j} * R + c_j  (i.e. n_min(j) = R -- the letter/block weld).
    (d) monotone ladder: R_j nondecreasing in j.

PROBE 2 (corner AND WordH1 inhabitation, finite horizon):
  Blocks d_j = j+1, g_j = 1 except g_j = ceil((3 d_{j+1} - 5V)/2) at sparse
  indices (H2_V blocks), V = 2.  Certify at the horizon: rho_j increasing to
  large values (NT certificate at finite scope), ledger partial sums small,
  H2_V holding at the designated cofinal-in-horizon indices, and the pd
  inventory of the letter expansion: NO pd time of depth <= V past the
  burn-in, pd depths growing (WordH1 shape at finite scope).

PROBE 3 (ones-position cap mechanics on a realized prefix):
  For n in {27, 703, 871}, 250 T-steps: with a_i the ones positions of the
  word and s_m the partial sums of -sum 2^{a_i} 3^{-(i+1)},
  assert v_2(n - s_m) == a_{m+1} exactly, and the cap
  a_{m+1} <= (m+1) log2 3 + log2(n + |s_m|).

Exact int/Fraction arithmetic, stdlib only. Exit 0 = all checks pass.
"""
import sys
from fractions import Fraction
from itertools import product
from math import log2, ceil

checks = 0

def T_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def word_of_blocks(blocks):
    w = []
    for d, g in blocks:
        w += [1] * d + [0] * g
    return w

# ---------------- PROBE 1 ----------------
def probe1():
    global checks
    alpha = [(d, g) for d in (1, 2, 3) for g in (1, 2, 3)]
    n_words = 0
    prev_fail = None
    for L in (1, 2, 3, 4):
        for blocks in product(alpha, repeat=L):
            n_words += 1
            # block-side recursions
            D = N = 0
            c = 0
            Rs = []
            for j, (d, g) in enumerate(blocks, 1):
                c = 3 ** d * c + 2 ** N * (3 ** d - 2 ** d)
                D += d
                N += d + g
                # letter-side carry up to N
                w = word_of_blocks(blocks)[:N]
                C = 0
                O = 0
                for k, om in enumerate(w):
                    C = 3 ** om * C + om * 2 ** k
                    O += om
                assert C == c and O == D, "carry weld FAIL"
                checks += 1
                M2 = 2 ** N
                M3 = 3 ** D
                R = (-c * pow(3, -D, M2)) % M2
                assert R % 2 == 1, "nu-residue parity FAIL"
                checks += 1
                # R follows the word prefix
                x = R
                for om in w:
                    assert x % 2 == om, "realization FAIL"
                    x = T_step(x)
                checks += 1
                # A1 in the R coordinate: rep * 2^N == 3^D R + c, rep in [1,3^D]
                rep = (c * pow(2, -N, M3)) % M3
                if rep == 0:
                    rep = M3
                assert rep * M2 == M3 * R + c, "A1/n_min=R weld FAIL"
                checks += 1
                Rs.append(R)
            assert all(Rs[i] <= Rs[i + 1] for i in range(len(Rs) - 1)), \
                "ladder monotonicity FAIL"
            checks += 1
    print(f"PROBE 1 PASS: {n_words} block words, prefix checks exact "
          f"(carry weld, odd nu-residue realizes word, A1 with n_min = R_N, "
          f"monotone ladder)")

# ---------------- PROBE 2 helpers ----------------
def pd_census(blocks):
    """Return (word, dk, a, sufmax, run-start positions)."""
    w = word_of_blocks(blocks)
    n_letters = len(w)
    dk = [0] * n_letters
    run = 0
    for k in range(n_letters - 1, -1, -1):
        run = run + 1 if w[k] == 1 else 0
        dk[k] = run
    a = [3 * dk[k] - 2 * k for k in range(n_letters)]
    sufmax = [0] * n_letters
    m = -10 ** 9
    for k in range(n_letters - 1, -1, -1):
        m = max(m, a[k])
        sufmax[k] = m
    starts = []
    pos = 0
    for d, g in blocks:
        starts.append(pos)
        pos += d + g
    return w, dk, a, sufmax, starts

def rho_of(blocks):
    lg3 = log2(3)
    D = N = 0
    rho = []
    for d, g in blocks:
        D += d
        N += d + g
        rho.append(D * lg3 - N)
    return rho

# ---------------- PROBE 2a: gap-threshold H2 forces the L528 shape ----------
def probe2a():
    """Growing-run corner word with H2_V bought via BIG GAPS: exhibit that
    every late H2-gap window mints a pd time of depth <= V at the pre-gap
    run tail (tau_0 = ceil((3 d_{j+1} - 2 g_j)/5) <= V by the H2 inequality),
    whenever post-gap scores decay."""
    global checks
    V = 2
    J_ext = 90
    h2_idx = {4, 8, 16, 32}
    blocks = []
    for j in range(1, J_ext + 1):
        d_next = (j + 1) + 1
        g = ceil((3 * d_next - 5 * V) / 2) if j in h2_idx else 1
        blocks.append((j + 1, max(g, 1)))
    rho = rho_of(blocks)
    assert rho[39] > 100 and min(rho[9:40]) > 0, "NT certificate FAIL"
    checks += 1
    w, dk, a, sufmax, starts = pd_census(blocks)
    found = []
    for j in sorted(h2_idx):
        d_next, g_j = blocks[j][0], blocks[j - 1][1]
        assert 3 * d_next <= 2 * g_j + 5 * V, "H2_V FAIL"
        # pre-gap run of block j (0-based j-1): last V positions
        run_start = starts[j - 1]
        d_j = blocks[j - 1][0]
        tail = range(run_start + d_j - V, run_start + d_j)
        hits = [k for k in tail if a[k] >= sufmax[k] and 1 <= dk[k] <= V]
        assert hits, f"no depth<=V pd at H2 window j={j}"
        checks += 1
        found.append((j, hits[0], dk[hits[0]]))
    print(f"PROBE 2a PASS: gap-threshold H2 windows each mint a depth<=2 pd "
          f"time at the pre-gap run tail: {found} -- the naive growing-run "
          f"corner word is FORCED into the L528 shape at V=2")

# ---------------- PROBE 2b: corner AND genuine WordH1 witness --------------
def probe2b():
    """Alternating (m_j,1),(1,1) blocks, m_j = j+2: H2_2 is FREE at the
    cofinal d=1 blocks, NT + ledger hold, and every pd time past burn-in has
    depth -> infinity: a corner word on the WordH1 side of the letter horn."""
    global checks
    V = 2
    P_report, P_ext = 40, 90       # pairs
    blocks = []
    for j in range(1, P_ext + 1):
        blocks.append((j + 2, 1))  # big run, gap 1
        blocks.append((1, 1))      # small run (H2_V free: 3*1 <= 2*1 + 5V)
    rho = rho_of(blocks)
    assert rho[2 * P_report - 1] > 100 and min(rho[6:2 * P_report]) > 0, \
        "NT certificate FAIL"
    checks += 1
    ledger = sum(Fraction(1, 2 ** int(r)) for r in rho[6:2 * P_report] if r > 0)
    assert ledger < 1, "ledger tail not small"
    checks += 1
    # H2_V cofinal: at every block index 2t-1 (g=1) followed by d=1
    for t in range(1, P_report):
        g_prev, d_next = blocks[2 * t - 1][1], blocks[2 * t][0] \
            if False else (blocks[2 * t - 2][1], blocks[2 * t - 1][0])
    for t in range(1, P_report):
        # block 2t (0-based 2t-1) is the (1,1) block; its predecessor gap is 1
        assert 3 * blocks[2 * t - 1][0] <= 2 * blocks[2 * t - 2][1] + 5 * V
        checks += 1
    w, dk, a, sufmax, starts = pd_census(blocks)
    N_rep = sum(d + g for d, g in blocks[:2 * P_report])
    # tail decay guard: big-run start scores strictly decreasing at the end
    big_scores = [3 * blocks[2 * t][0] - 2 * starts[2 * t]
                  for t in range(P_ext)]
    assert all(big_scores[i] > big_scores[i + 1]
               for i in range(P_ext - 20, P_ext - 1)), "tail decay FAIL"
    checks += 1
    pd_times = [k for k in range(N_rep) if a[k] >= sufmax[k]]
    burn = 12
    bad = [(k, dk[k]) for k in pd_times if k >= burn and dk[k] <= V]
    assert not bad, f"bounded-depth pd times FOUND: {bad[:6]}"
    checks += 1
    depths = [dk[k] for k in pd_times if k >= burn]
    assert min(depths) > V and max(depths) > 25, "pd depth growth FAIL"
    checks += 1
    lo = min(depths)
    print(f"PROBE 2b PASS: corner-and-WordH1 witness (alternating (m_j,1),(1,1)):"
          f" rho_80 = {rho[2*P_report-1]:.1f}, ledger tail < 1, H2_2 at every"
          f" small-run index (cofinal), pd depths in [{lo},{max(depths)}]"
          f" all > V=2, no bounded-depth pd past k={burn}")

# ---------------- PROBE 3 ----------------
def probe3():
    global checks
    for n in (27, 703, 871):
        x = n
        w = []
        for _ in range(250):
            w.append(x % 2)
            x = T_step(x)
        ones = [k for k, om in enumerate(w) if om == 1]
        s = Fraction(0)
        for m in range(min(len(ones) - 1, 60)):
            s -= Fraction(2 ** ones[m], 3 ** (m + 1))
            diff = n - s                      # positive rational, denom 3^(m+1)
            num = diff.numerator
            v2 = (num & -num).bit_length() - 1
            assert v2 == ones[m + 1], "valuation identity FAIL"
            cap = (m + 1) * log2(3) + log2(n + float(-s))
            assert ones[m + 1] <= cap + 1e-9, "ones-position cap FAIL"
            checks += 2
    print("PROBE 3 PASS: v_2(n - s_m) = a_(m+1) exact and the ones-position "
          "cap a_(m+1) <= (m+1) log2 3 + log2(n + |s_m|) on 3 realized prefixes")

probe1()
probe2a()
probe2b()
probe3()
print(f"ALL PROBES PASS ({checks} exact checks)")
sys.exit(0)
