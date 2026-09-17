#!/usr/bin/env python3
"""Exit-determining evidence for L647 (anchor-coordinate boundedness
equivalence).

Exact-integer / exact-rational arithmetic (stdlib only). Exit 0 with
the PASS lines = green; the first failing check exits nonzero naming
itself. Expected runtime: a few seconds. Computational conventions
adapted from the moved_corner_residue_pincer route's gate; this file
is self-contained.

The gate machine-checks the checkable mechanisms of the equivalence on
finite families -- it proves nothing about infinite words or divergent
orbits; it exists to stop a wrong identity, normalization, or ladder
mechanism from being built on.

Checks:
  E1  Ladder, A1, and strict monotonicity, exhaustively: on every
      (d,g) block word with 1 <= d,g <= 3 and length <= 4 (28,602
      prefixes, count pinned), the carry is positive (Gamma_j > 0 on
      the plus lane), the exact Gamma increment law
      Gamma_{j+1} - Gamma_j = 2^{-rho_j} (1 - (2/3)^{d_{j+1}}) holds,
      the A1 storage identity rep_{3^{D_j}}(c_j 2^{-N_j}) 2^{N_j}
      = 3^{D_j} n_min(j) + c_j holds, the prefix cylinders NEST
      (n_min(j+1) lies in the j-cylinder, hence n_min nondecreasing),
      and Phi_j = rep/2^{rho_j} = n_min(j) + Gamma_j is STRICTLY
      increasing at every prefix step.
  E2  Corner grammar (the route's constructed corner family): every
      CA/CB separator code through 8 half-macros (256 codes, 4,096
      letter prefixes, count pinned; letters A=(2,1), B=(3,1),
      C=(4,2)) has 2^{rho_j} strictly increasing (NT at this horizon)
      and H2_2 at every index, with A1, the nondecreasing ladder, and
      strict Phi monotonicity at every prefix; the Thue-Morse member
      at 128 letters has ledger partial sum < 8 (convergent-ledger
      calibration at this horizon, no asymptotic claim).
  E3  Ladder stabilization on realized words (mechanism (a) run
      forward): for each of 12 odd seeds, the block word read off the
      seed's true T-transient keeps the realizer n in every prefix
      cylinder, n_min(j) is nondecreasing and <= n throughout (so
      Phi_j = n_min(j) + Gamma_j <= n + Gamma_j: the bounded-ladder
      hypothesis holds on the sampled range), n_min(j) = n EXACTLY
      once 2^{N_j} > n -- the nondecreasing integer ladder stabilizes
      -- and the stabilized integer lies in EVERY prefix cylinder
      (asserted at every j; 206 blocks total, count pinned).
  E4  B1 converse display (mechanism (b) on the realized sample): on
      the four honest transients 27/703/871/626331 (147 blocks, count
      pinned), the per-step carry law agrees with the deposit
      recursion, (MASTER) holds, the anchor factorization
      x_{r_j} + 1 = (n+1) 2^{rho_j} P_j holds exactly with the
      even-step bank P_j >= 1 nondecreasing; on all 140
      past-threshold blocks ((n+1) P_j < 2^{N_j}, count pinned) the
      residue is its own positive representative (rep = x_{r_j}) and
      Phi_j = (n+1) P_j - 2^{-rho_j} < (n+1) max_j P_j exactly -- the
      bounded-Phi display of the converse.
  E5  Mutation controls (the gate must be able to fail): corrupting
      the deposit letter 3^d - 2^d to 3^d - 2^{d+1} breaks (MASTER)
      on every block of seed 27's realized word (17/17, pinned), and
      corrupting the carry by +2 at every prefix (independent residue
      classes -- the nesting hypothesis broken) breaks ladder
      monotonicity on the E1 family (38 violations, pinned). Both
      observed failures are asserted.
"""

import sys
from fractions import Fraction
from itertools import product

SEEDS = (27, 703, 871, 626331)
LADDER_SEEDS = (7, 9, 15, 25, 27, 31, 39, 63, 127, 703, 871, 626331)
E1_ALPHABET = (1, 2, 3)
E1_MAX_LEN = 4
E1_PREFIXES = sum(9**L * L for L in range(1, E1_MAX_LEN + 1))
LETTER_A, LETTER_B, LETTER_C = (2, 1), (3, 1), (4, 2)
SEP_HALF_MACROS = 8
SEP_TM_LETTERS = 128
LADDER_BLOCKS = 206
TOTAL_BLOCKS = 147
THRESHOLD_BLOCKS = 140
SEED27_BLOCKS = 17
E5_VIOLATIONS = 38


def fail(name: str, detail: str):
    print(f"FAIL {name}: {detail}")
    sys.exit(1)


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def rep3(c: int, N: int, threeD: int) -> int:
    """Least positive representative of c * 2^{-N} mod 3^{D}."""
    if threeD == 1:
        return 1
    r = (c * pow(pow(2, N, threeD), -1, threeD)) % threeD
    return r if r != 0 else threeD


def cylinder_min(q: int, c: int, N: int) -> int:
    """Least positive n with 2^N | q n + c (the prefix cylinder minimum)."""
    M = 1 << N
    a = (-c * pow(q, -1, M)) % M
    return a if a else M


def anchor_data(word, deposit_shift=0, carry_bump=0):
    """(3^{D_j}, 2^{N_j}, c_j, D_j, N_j) per prefix, deposit recursion.

    deposit_shift / carry_bump implement the E5 mutations; both are 0
    on every honest call.
    """
    c = D = N = 0
    out = []
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2 ** (d + deposit_shift))
        D += d
        N += d + g
        out.append((3**D, 1 << N, c + carry_bump, D, N))
    return out


def anchor_blocks(n: int):
    """Yield per-block data of the T-transient of odd seed n down to 1.

    Block j: d_j odd steps then g_j even steps between odd anchors;
    tracks elapsed steps k, exact carry c (c <- 3c + 2^k at odd steps),
    and the even-step bank product P as an exact Fraction.
    """
    x, k, c = n, 0, 0
    D = 0
    P = Fraction(1)
    while x != 1:
        d = v2(x + 1)
        for _ in range(d):
            c = 3 * c + (1 << k)
            k += 1
            x = (3 * x + 1) // 2
        g = v2(x)
        for _ in range(g):
            P *= Fraction(x + 2, x + 1)
            k += 1
            x //= 2
        D += d
        yield d, g, D, k, c, P, x


def sep_word(code):
    """Concatenation of Q_0 = CA, Q_1 = CB along a binary code."""
    out = []
    for b in code:
        out.extend((LETTER_C, LETTER_A) if b == 0 else (LETTER_C, LETTER_B))
    return out


def h2v_ok(word, V: int) -> bool:
    """3 d_{j+1} <= 2 g_j + 5V at every adjacent index."""
    return all(3 * word[i + 1][0] <= 2 * word[i][1] + 5 * V for i in range(len(word) - 1))


def ladder_walk(rows, tag: str, context: str):
    """Assert A1, nesting, the nondecreasing ladder, and strict Phi
    monotonicity along one word's prefix rows; return the n_min ladder."""
    n_prev = None
    phi_prev = None
    row_prev = None
    ladder = []
    for q, M, c, D, N in rows:
        r = rep3(c, N, q)
        nm = cylinder_min(q, c, N)
        # A1 storage identity at this prefix.
        if r * M != q * nm + c:
            fail(f"{tag}-a1", f"{context} D={D}: rep {r} n_min {nm}")
        # Phi = rep / 2^{rho} = n_min + Gamma, exactly.
        phi = Fraction(r * M, q)
        if phi != nm + Fraction(c, q):
            fail(f"{tag}-phi", f"{context} D={D}")
        if row_prev is not None:
            q0, M0, c0 = row_prev
            # nesting: the (j+1)-minimum lies in the j-cylinder ...
            if (q0 * nm + c0) % M0 != 0:
                fail(f"{tag}-nesting", f"{context} D={D}")
            # ... hence the ladder is nondecreasing.
            if nm < n_prev:
                fail(f"{tag}-ladder", f"{context} D={D}: {nm} < {n_prev}")
        # Phi strictly increasing at every prefix step.
        if phi_prev is not None and phi <= phi_prev:
            fail(f"{tag}-mono", f"{context} D={D}: {phi} <= {phi_prev}")
        ladder.append(nm)
        n_prev, phi_prev, row_prev = nm, phi, (q, M, c)
    return ladder


def run_e1():
    prefixes = 0
    for L in range(1, E1_MAX_LEN + 1):
        for word in product(product(E1_ALPHABET, E1_ALPHABET), repeat=L):
            rows = anchor_data(word)
            gamma_prev = Fraction(0)
            rho_inv = Fraction(1)  # 2^{-rho_0} = 1 (D_0 = N_0 = 0)
            for i, (q, M, c, D, N) in enumerate(rows):
                d = word[i][0]
                # plus-lane positivity: Gamma_j > 0.
                if c <= 0:
                    fail("E1-positivity", f"word {word} D={D}")
                # exact Gamma increment law at the pre-block clock.
                gamma = Fraction(c, q)
                if gamma - gamma_prev != rho_inv * (1 - Fraction(2**d, 3**d)):
                    fail("E1-gamma", f"word {word} D={D}")
                gamma_prev = gamma
                rho_inv = Fraction(M, q)
                prefixes += 1
            ladder_walk(rows, "E1", f"word {word}")
    return prefixes


def run_e2():
    prefixes = 0
    for code_bits in range(1 << SEP_HALF_MACROS):
        code = [(code_bits >> i) & 1 for i in range(SEP_HALF_MACROS)]
        word = sep_word(code)
        # corner package at this horizon: H2_2 everywhere, NT (rho
        # strictly increasing).
        if not h2v_ok(word, 2):
            fail("E2-h2", f"code {code_bits}")
        rows = anchor_data(word)
        rho_prev = None
        for q, M, c, D, N in rows:
            rho_pow = Fraction(q, M)  # 2^{rho_j} exact
            if rho_prev is not None and rho_pow <= rho_prev:
                fail("E2-nt", f"code {code_bits} D={D}")
            rho_prev = rho_pow
            prefixes += 1
        ladder_walk(rows, "E2", f"code {code_bits}")
    # Thue-Morse member: convergent-ledger calibration at 128 letters.
    tm = [bin(k).count("1") % 2 for k in range(SEP_TM_LETTERS // 2)]
    word = sep_word(tm)
    ledger = Fraction(0)
    for q, M, c, D, N in anchor_data(word):
        ledger += Fraction(M, q)  # 2^{-rho_j}
    if not (h2v_ok(word, 2) and ledger < 8):
        fail("E2-ledger", f"partial sum {float(ledger):.3f}")
    return prefixes


def run_e3():
    blocks = 0
    for n in LADDER_SEEDS:
        word = [(d, g) for d, g, D, N, c, P, x in anchor_blocks(n)]
        rows = anchor_data(word)
        ladder = ladder_walk(rows, "E3", f"seed {n}")
        for j, ((q, M, c, D, N), nm) in enumerate(zip(rows, ladder)):
            blocks += 1
            # the realizer lies in every prefix cylinder.
            if (q * n + c) % M != 0:
                fail("E3-cylinder", f"seed {n} j={j}")
            # bounded by the realizer: n_min <= n, so Phi <= n + Gamma.
            if nm > n:
                fail("E3-bounded", f"seed {n} j={j}: {nm} > {n}")
            # stabilization: 2^{N_j} > n forces n_min(j) = n exactly.
            if M > n and nm != n:
                fail("E3-stabilize", f"seed {n} j={j}: {nm} != {n}")
        # the stabilized integer lies in every prefix cylinder.
        m = ladder[-1]
        if m != n:
            fail("E3-value", f"seed {n}: stabilized {m} != {n}")
        for q, M, c, D, N in rows:
            if (q * m + c) % M != 0:
                fail("E3-stab-cylinder", f"seed {n}")
    return blocks


def run_e4():
    total = threshold = 0
    for n in SEEDS:
        c_rec = 0
        N_prev = 0
        P_prev = Fraction(1)
        rows = []
        for d, g, D, N, c, P, x in anchor_blocks(n):
            total += 1
            q, M = 3**D, 1 << N
            # per-step carry law vs the block deposit recursion.
            c_rec = 3**d * c_rec + (1 << N_prev) * (3**d - 2**d)
            if c_rec != c:
                fail("E4-deposit", f"seed {n} D={D}")
            # (MASTER).
            if M * x != q * n + c:
                fail("E4-master", f"seed {n} D={D}")
            # anchor factorization with the even-step bank, exact.
            if (x + 1) * M * P.denominator != (n + 1) * q * P.numerator:
                fail("E4-factorization", f"seed {n} D={D}")
            # the bank: P_j >= 1, nondecreasing (the +1's second entry).
            if P < 1 or P < P_prev:
                fail("E4-bank", f"seed {n} D={D}")
            P_prev = P
            rows.append((q, M, c, N, x, P))
            N_prev = N
        p_max = rows[-1][5]  # P nondecreasing, so the max is the last
        for q, M, c, N, x, P in rows:
            if (n + 1) * P < M:  # past the B1 threshold
                threshold += 1
                r = rep3(c, N, q)
                # the residue is its own positive representative.
                if r != x:
                    fail("E4-b1", f"seed {n} N={N}: rep {r} != anchor {x}")
                # bounded-Phi display: Phi = (n+1) P - 2^{-rho} < (n+1) max P.
                phi = Fraction(r * M, q)
                if phi != (n + 1) * P - Fraction(M, q):
                    fail("E4-display", f"seed {n} N={N}")
                if phi >= (n + 1) * p_max:
                    fail("E4-bound", f"seed {n} N={N}")
    return total, threshold


def run_e5():
    # (a) corrupted deposit letter breaks (MASTER) on seed 27's word.
    n = 27
    per_block = list(anchor_blocks(n))
    word = [(d, g) for d, g, D, N, c, P, x in per_block]
    anchors = [x for d, g, D, N, c, P, x in per_block]
    master_broken = 0
    for (q, M, c, D, N), x in zip(anchor_data(word, deposit_shift=1), anchors):
        if M * x != q * n + c:
            master_broken += 1
    if master_broken != len(word):
        fail("E5-deposit", f"MASTER broken on {master_broken}/{len(word)} blocks")
    # (b) carry bump +2 (independent classes, no nesting) breaks ladder
    # monotonicity on the E1 family.
    violations = 0
    for L in range(2, 4):
        for word in product(product(E1_ALPHABET, E1_ALPHABET), repeat=L):
            n_prev = 0
            for q, M, c, D, N in anchor_data(word, carry_bump=2):
                nm = cylinder_min(q, c, N)
                if nm < n_prev:
                    violations += 1
                n_prev = nm
    if violations == 0:
        fail("E5-control", "carry mutation produced no ladder violation")
    return len(word), master_broken, violations


def main():
    e1 = run_e1()
    if e1 != E1_PREFIXES:
        fail("E1-count", f"prefixes {e1} != {E1_PREFIXES}")
    print(f"[PASS] E1 A1/nesting/ladder/strict-Phi on {e1} prefixes (exhaustive)")
    e2 = run_e2()
    if e2 != (1 << SEP_HALF_MACROS) * 2 * SEP_HALF_MACROS:
        fail("E2-count", f"prefixes {e2}")
    print(
        f"[PASS] E2 corner grammar: {e2} separator prefixes (NT + H2_2 + "
        f"ladder + strict Phi), Thue-Morse ledger bounded at {SEP_TM_LETTERS} letters"
    )
    e3 = run_e3()
    if e3 != LADDER_BLOCKS:
        fail("E3-count", f"blocks {e3} != {LADDER_BLOCKS}")
    print(
        f"[PASS] E3 ladder stabilization on {len(LADDER_SEEDS)} realized words "
        f"({e3} blocks): n_min nondecreasing, <= n, = n past 2^N > n, "
        f"stabilized value in every prefix cylinder"
    )
    total, threshold = run_e4()
    if total != TOTAL_BLOCKS or threshold != THRESHOLD_BLOCKS:
        fail("E4-count", f"blocks {total}/{TOTAL_BLOCKS}, threshold {threshold}/{THRESHOLD_BLOCKS}")
    print(
        f"[PASS] E4 B1 converse: factorization/bank on {total} blocks, "
        f"rep = anchor and Phi = (n+1)P - 2^-rho < (n+1) max P on {threshold}"
    )
    _, master_broken, violations = run_e5()
    if master_broken != SEED27_BLOCKS or violations != E5_VIOLATIONS:
        fail(
            "E5-count",
            f"seed-27 blocks {master_broken} != {SEED27_BLOCKS} "
            f"or violations {violations} != {E5_VIOLATIONS}",
        )
    print(
        f"[PASS] E5 mutation controls: corrupted deposit breaks MASTER on "
        f"{master_broken}/{master_broken} blocks; carry bump breaks the "
        f"ladder ({violations} violations observed)"
    )
    print("PASS: all L647 checks green")


if __name__ == "__main__":
    main()
