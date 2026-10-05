#!/usr/bin/env python3
"""Exit-determining evidence for the delta-partition truth-cell lead.

All arithmetic is exact (Python integers and fractions.Fraction); stdlib
only.  Every floor of a base-2 logarithm is computed as bit_length()-1
on an exact integer; no floats decide anything.  Exit 0 iff every check
passes.  Expected runtime: under two minutes.

Vocabulary.  A block word is W = ((d_1,g_1),(d_2,g_2),...), d_j,g_j>=1,
with D_j = sum d_i, N_j = sum (d_i+g_i), scale S_j = 3^{D_j}/2^{N_j},
deposit c_0 = 0, c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} -
2^{d_{j+1}}), m_j = rep_{3^{D_j}}(c_j 2^{-N_j}) in {1..3^{D_j}},
Phi_j = 2^{N_j} m_j / 3^{D_j}, nu_j = (2^{N_j} m_j - c_j)/3^{D_j},
Gamma_j = c_j/3^{D_j} (the anchor card's (1)-(3), (10.1)-(10.2)).  On
the letter expansion w' the bridge coordinates are O_n = sum_{k<n} w_k,
C_0 = 0, C_{n+1} = 3^{w_n} C_n + w_n 2^n, R_n = (-C_n 3^{-O_n}) mod 2^n,
beta(n) = floor(log2 R_n); the window scalars at an all-one window
[t,t+L) are delta(t,L) = floor(log2 Lambda_t) - t - L with Lambda_t =
3^{O_t} + C_t, and delta-hat(t,L) = floor(O_t log2 3) - t - L.

Checks:

  1. WELD (consistency of the cited identity, bridge_nu_integrality
     B0/B1; the page cites it, never re-claims it): at every block end
     of every sampled word, O_{N_j} = D_j and C_{N_j} = c_j (B0),
     nu_j is an integer with 1 <= nu_j < 2^{N_j}, nu_j = R_{N_j} (B1),
     and Phi_j = nu_j + Gamma_j exactly as fractions, with Gamma_j > 0.
     Sample: 200 seeded pseudo-random block words, the (j,1) gap word
     through block 40, and the stripped tower word sigma(w*) at every
     complete block end.
  2. DISCHARGE (the N1(2) hypothesis discharge the page displays): at
     every sampled window, -delta(t_j,d_j) <= d_j - log2(S_{j-1}) + 1,
     checked in the equivalent exact integer form
     2^{bitlen(Lambda_{t_j})} > 3^{D_{j-1}}; and delta >= delta-hat.
  3. SUBCRITICAL (j,1): on (d_j,g_j) = (j,1), delta-hat at the block
     windows reaches >= 1 at an explicit block index <= 10 and is
     strictly increasing from that index through block 40: the word is
     delta-sub-critical on the checked range (its -delta values are
     bounded above by the finitely many early ones).
  4. TOWER w*: THEOREM T's nine-block standing instance (L_i = 2^{i+4},
     kappa_i = 25(i+1)) rebuilt from the displayed rule; word length
     40302, block ends 64, 190, 470, 1061, 2282, 4772, 9807, 19945,
     40302, first letter 0 (the zero-strip seam is real); at the nine
     anchors (t_i, L_i), delta equals the recorded T5 lock margins
     -17, 1, 57, 192, 491, 1125, 2435, 5105, 10505 (sub-critical on the
     checked range: the maximum of -delta is 17, at block 1, and delta
     strictly increases from block 2), with delta >= delta-hat; beta at
     the block ends equals the recorded table 63, 189, 464, 1058, 2281,
     4771, 9806, 19943, 40300.
  5. ZERO-STRIP (the shift lemma): R_n(w*) = 2 R_{n-1}(sigma w*) at
     every n = 1..40302, hence beta(n; w*) = beta(n-1; sigma w*) + 1
     wherever the representative is nonzero.
  6. DIGIT RECURSION: the incremental forecast-parity walk (which is
     nondecreasing with increments in {0, 2^n} by construction) agrees
     with the direct modular formula R_n = (-C_n 3^{-O_n}) mod 2^n at
     every snapshot index (all sampled block ends and anchors).
  7. LEDGER CONSISTENCY on sigma(w*): every run has depth >= 9, so the
     per-block inverse-scale ratio obeys 9 * 2^{d+1} <= 8 * 3^d and the
     scale S_j strictly increases: finite-prefix consistency of the
     stripped tower's eligibility (an infinite-word claim the page
     carries as candidate prose; nothing here proves it).
"""

import random
import sys
from fractions import Fraction

FAILURES = []
CHECKS = 0


def check(cond, msg):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILURES.append(msg)
        print("FAIL: " + msg)


# ----------------------------------------------------------------------
# bridge walk (letter coordinates)
# ----------------------------------------------------------------------

def walk_iter(w):
    """Yield (n, R_n, O_n, C_n) for n = 1..len(w).

    R is grown by the forecast-parity rule: R_{n+1} = R_n + eps 2^n with
    eps = 1 iff the parity of T^n(R_n) = (3^{O_n} R_n + C_n)/2^n differs
    from w_n.  This is nondecreasing by construction; check 6 pins it to
    the direct modular formula at the snapshot indices.
    """
    R = 0
    C = 0
    O = 0
    p3 = 1
    for n, b in enumerate(w):
        num = p3 * R + C
        if num & ((1 << n) - 1):
            check(False, "cylinder identity broken at n=%d" % n)
            sys.exit(1)
        x = num >> n
        if (x & 1) != b:
            R += 1 << n
        if b:
            C = 3 * C + (1 << n)
            O += 1
            p3 *= 3
        yield n + 1, R, O, C


def walk_snaps(tag, w, snap_at):
    """Run the walk, keep snapshots at snap_at, cross-check each against
    the direct modular formula (check 6)."""
    snaps = {}
    for n, R, O, C in walk_iter(w):
        if n in snap_at:
            snaps[n] = (R, O, C)
            Rd = (-C * pow(3, -O, 1 << n)) % (1 << n)
            check(Rd == R, "%s: digit recursion vs direct formula at n=%d"
                  % (tag, n))
    return snaps


# ----------------------------------------------------------------------
# block-word coordinates and the weld
# ----------------------------------------------------------------------

def letters_of_blocks(blocks):
    w = []
    for d, g in blocks:
        w += [1] * d + [0] * g
    return w


def blocks_of_letters(w):
    """Maximal-run (d,g) decomposition; a trailing incomplete block
    (final one-run with no closing zero-run) is dropped."""
    blocks = []
    i = 0
    n = len(w)
    while i < n:
        d = 0
        while i < n and w[i] == 1:
            d += 1
            i += 1
        g = 0
        while i < n and w[i] == 0:
            g += 1
            i += 1
        if d >= 1 and g >= 1:
            blocks.append((d, g))
        else:
            break
    return blocks


def weld_and_discharge(tag, blocks, snaps):
    """Checks 1 and 2 on one block word: the weld at every block end,
    the discharge inequality and delta >= delta-hat at every window."""
    c = 0
    D = 0
    N = 0
    for j, (d, g) in enumerate(blocks, 1):
        # window j opens at t = N_{j-1} with O_t = D_{j-1}, C_t = c_{j-1}
        Lam = 3 ** D + c
        # -delta(t,d) <= d - log2(S_{j-1}) + 1  <=>
        # floor(log2 Lambda) >= D log2 3 - 1  <=>  2^{bitlen(Lam)} > 3^D
        check((1 << Lam.bit_length()) > 3 ** D,
              "%s: N1(2) discharge inequality at window %d" % (tag, j))
        dh = (3 ** D).bit_length() - 1 - N - d
        de = Lam.bit_length() - 1 - N - d
        check(de >= dh, "%s: delta >= delta-hat at window %d" % (tag, j))
        # advance the deposit ledger through block j
        c = (3 ** d) * c + (1 << N) * (3 ** d - 2 ** d)
        D += d
        N += d + g
        q = 3 ** D
        r = (c * pow(2, -N, q)) % q
        m = r if r else q
        num = (1 << N) * m - c
        check(num % q == 0 and num > 0,
              "%s: nu integrality at block %d" % (tag, j))
        nu = num // q
        check(1 <= nu < (1 << N),
              "%s: 1 <= nu < 2^N at block %d" % (tag, j))
        R, O, C = snaps[N]
        check(O == D and C == c, "%s: carry weld B0 at block %d" % (tag, j))
        check(nu == R, "%s: nu = R_N (B1) at block %d" % (tag, j))
        Gamma = Fraction(c, q)
        check(Gamma > 0 and Fraction((1 << N) * m, q) == nu + Gamma,
              "%s: Phi = nu + Gamma > nu at block %d" % (tag, j))


def run_block_word(tag, blocks):
    w = letters_of_blocks(blocks)
    ends = set()
    N = 0
    for d, g in blocks:
        N += d + g
        ends.add(N)
    snaps = walk_snaps(tag, w, ends)
    weld_and_discharge(tag, blocks, snaps)


# ----------------------------------------------------------------------
# 1+2 on the random sample and the (j,1) word; 3 on (j,1)
# ----------------------------------------------------------------------

def random_sample():
    rng = random.Random(20260805)
    for k in range(200):
        nb = rng.randint(4, 8)
        blocks = [(rng.randint(1, 6), rng.randint(1, 6))
                  for _ in range(nb)]
        run_block_word("random word %d" % k, blocks)


def j1_word():
    blocks = [(i, 1) for i in range(1, 41)]
    run_block_word("(j,1) word", blocks)
    # check 3: the delta-hat crossing
    dh = []
    D = 0
    N = 0
    for i, (d, g) in enumerate(blocks, 1):
        dh.append((3 ** D).bit_length() - 1 - N - d)
        D += d
        N += d + g
    i0 = None
    for i in range(len(dh)):
        if all(v >= 1 for v in dh[i:]):
            i0 = i + 1
            break
    check(i0 is not None and i0 <= 10,
          "(j,1): delta-hat >= 1 from an explicit block <= 10")
    if i0 is not None:
        check(all(dh[i + 1] > dh[i] for i in range(i0 - 1, len(dh) - 1)),
              "(j,1): delta-hat strictly increasing from block %d" % i0)
        print("  (j,1): delta-hat >= 1 from block %d on; "
              "delta-hat at block 40 = %d" % (i0, dh[-1]))


# ----------------------------------------------------------------------
# the tower w* (THEOREM T standing instance) and the zero-strip lemma
# ----------------------------------------------------------------------

T5_MARGINS = [-17, 1, 57, 192, 491, 1125, 2435, 5105, 10505]
BETA_TABLE = [63, 189, 464, 1058, 2281, 4771, 9806, 19943, 40300]
BLOCK_ENDS = [64, 190, 470, 1061, 2282, 4772, 9807, 19945, 40302]


def build_tower():
    """THEOREM T: block i = W(L_i, kappa_i) then 1^{L_i}, glued;
    L_i = 2^{i+4}, kappa_i = 25(i+1); W(L,kappa) is the pattern
    0 1^{D_r} 0 1^{D_{r-1}} 0 ... 1^{D_1} 0 from the greedy headroom
    rule u_0 = 3L; D_k = floor((u_{k-1}-3)/5), u_k = u_{k-1} - 2D_k - 2
    while u_{k-1} > kappa."""
    w = []
    anchors = []
    ends = []
    for i in range(1, 10):
        L = 2 ** (i + 4)
        kappa = 25 * (i + 1)
        u = 3 * L
        runs = []
        while u > kappa:
            Dk = (u - 3) // 5
            runs.append(Dk)
            u = u - 2 * Dk - 2
        pat = [0]
        for Dk in reversed(runs):
            pat += [1] * Dk + [0]
        w += pat
        anchors.append(len(w))
        w += [1] * L
        ends.append(len(w))
    return w, anchors, ends


def tower_checks():
    w, anchors, ends = build_tower()
    check(len(w) == 40302, "w*: word length 40302")
    check(ends == BLOCK_ENDS, "w*: block ends match the recorded table")
    check(w[0] == 0, "w*: first letter is 0 (the zero-strip seam)")
    Ls = [2 ** (i + 4) for i in range(1, 10)]

    snap_at = set(anchors) | set(ends)
    snaps = walk_snaps("w*", w, snap_at)

    # check 4: T5 margins as exact-delta values at the anchors
    deltas = []
    for i, (t, L) in enumerate(zip(anchors, Ls)):
        R, O, C = snaps[t]
        Lam = 3 ** O + C
        de = Lam.bit_length() - 1 - t - L
        dh = (3 ** O).bit_length() - 1 - t - L
        deltas.append(de)
        check(de >= dh, "w*: delta >= delta-hat at anchor %d" % (i + 1))
    check(deltas == T5_MARGINS,
          "w*: delta(t_i,L_i) equals the recorded T5 lock margins")
    check(max(-d for d in deltas) == 17,
          "w*: max of -delta on the checked range is 17 (block 1)")
    check(all(deltas[i + 1] > deltas[i] for i in range(1, len(deltas) - 1)),
          "w*: delta strictly increases from block 2 on")

    # check 4: beta table at the block ends
    betas = [snaps[N][0].bit_length() - 1 for N in ends]
    check(betas == BETA_TABLE,
          "w*: beta at block ends equals the recorded table")

    # check 5: the zero-strip lemma, every index
    sigma = w[1:]
    gw = walk_iter(w)
    n1, Rw, Ow, Cw = next(gw)
    check(Rw == 0, "w*: R_1 = 0 after the leading zero")
    strip_bad = 0
    sigma_snaps = {}
    sigma_snap_at = set()
    # sigma block ends for the weld (complete blocks only)
    sblocks = blocks_of_letters(sigma)
    N = 0
    for d, g in sblocks:
        N += d + g
        sigma_snap_at.add(N)
    for (ns, Rs, Os, Cs), (nw, Rw, Ow, Cw) in zip(walk_iter(sigma), gw):
        if Rw != 2 * Rs:
            strip_bad += 1
        if ns in sigma_snap_at:
            sigma_snaps[ns] = (Rs, Os, Cs)
            Rd = (-Cs * pow(3, -Os, 1 << ns)) % (1 << ns)
            check(Rd == Rs,
                  "sigma(w*): digit recursion vs direct formula at n=%d"
                  % ns)
    check(strip_bad == 0,
          "zero-strip: R_n(w*) = 2 R_{n-1}(sigma w*) at every n "
          "(%d mismatches)" % strip_bad)

    # checks 1+2 on the stripped tower as a block word
    weld_and_discharge("sigma(w*)", sblocks, sigma_snaps)

    # check 7: unit gaps, run depths >= 9, scale strictly increasing
    check(all(g == 1 for _, g in sblocks),
          "sigma(w*): unit gaps throughout")
    check(min(d for d, _ in sblocks) >= 9,
          "sigma(w*): every complete run depth >= 9")
    check(all(9 * 2 ** (d + 1) <= 8 * 3 ** d for d, _ in sblocks),
          "sigma(w*): per-block inverse-scale ratio <= 8/9")
    print("  sigma(w*): %d complete blocks; deltas at w* anchors: %s"
          % (len(sblocks), deltas))


def main():
    print("delta_partition_truth_cell evidence driver")
    random_sample()
    print("  200 random block words: weld + discharge checks done")
    j1_word()
    tower_checks()
    print("checks run: %d, failures: %d" % (CHECKS, len(FAILURES)))
    if FAILURES:
        print("RED")
        return 1
    print("GREEN")
    return 0


if __name__ == "__main__":
    sys.exit(main())
