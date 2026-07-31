#!/usr/bin/env python3
"""Exit-determining evidence for the moved-corner residue pincer route.

Exact-integer / exact-rational throughout (stdlib only). Exit 0 = green;
the first failing check exits nonzero naming itself. Expected runtime:
about ten seconds.

Checks:
  C1  MASTER identity: 2^{N_j} x_{r_j} = 3^{D_j} n + c_j on the full
      anchor-block transients of seeds 27, 703, 871, 626331, with the
      per-step carry law (c <- 3c + 2^k at the odd step at elapsed time
      k) and the block deposit recursion
      c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j} (3^{d_{j+1}} - 2^{d_{j+1}})
      agreeing exactly at every block.
  C2  Anchor factorisation: x_{r_j} + 1 = (n+1) 2^{rho_j} Q_j with
      Q_j = prod over even steps (1 + 1/(x_i+1)) exact rational and
      strictly increasing in j (2^{rho_j} = 3^{D_j}/2^{N_j} exact).
  C3  PINCH: past the effective threshold (n+1) Q_j < 2^{N_j}, the least
      positive representative rep_{3^{D_j}}(c_j 2^{-N_j}) equals the
      anchor value x_{r_j} exactly. The four transients carry exactly
      147 blocks total (C1/C2 hold on all of them); exactly 140 sit past
      the threshold and every one passes the pinch -- the 7 early blocks
      sit below it, as the lemma's large-j clause states. Both counts
      are pinned.
  C4  A1 storage identity: rep_{3^{D_j}}(c_j 2^{-N_j}) * 2^{N_j}
      = 3^{D_j} n_min(j) + c_j, where n_min(j) is the least positive
      member of the prefix seed class mod 2^{N_j}, on EVERY (d,g) block
      word with 1 <= d,g <= 3 and length <= 5 (exhaustive, 66429 words,
      checked at every prefix), plus the exact Gamma increment law
      Gamma_{j+1} - Gamma_j = 2^{-rho_j} (1 - (2/3)^{d_{j+1}}) with
      Gamma_j = c_j / 3^{D_j}, plus Phi_j = n_min(j) + Gamma_j STRICTLY
      INCREASING at every prefix step (n_min nondecreasing, Gamma
      strictly increasing).
  C5  Mantissa display: with s_N the least positive member of the
      PROJECTED integrality cylinder {s >= 1 : 3^{D_N} s + C_N = 0
      mod 2^{H_N}}, both (MU) G_N 2^{H_N} = 3^{D_N} s_N + C_N and (U)
      G_N 2^{L_N} / 3^{D_N} = 2^{d_0 - d_{i+1}} (s_N + C_N/3^{D_N})
      hold exactly on EVERY mantissa word with letters <= 3 and length
      <= 4 (exhaustive, 22140 words, every prefix), the exact-depth
      endpoint mantissa satisfies the jaw m_N >= G_N, and the
      exact-cylinder counterexample (d_0,g_0,d_1) = (1,1,2) is
      REPRODUCED: projected seed 5 gives 8/3 = 8/3, exact-depth seed 13
      (x_0 = 25) gives 20/3 -- the display is false under the
      exact-depth convention, which is what pins the projected one.
  C6  CLOSURE and the jaw on the C1 transients: per block,
      (n+1) Q_j = n + Gamma_j + 2^{-rho_j} exactly; past the threshold
      the B1 display rep = (n+1) 2^{rho_j} Q_j - 1 holds; the mantissa
      relation 2^{H_N} m_N = 3^{D_N} m_0 + C_N and the jaw m_N >= G_N
      hold at every block. Same 147/140 pins as C1/C3.
  C7  Wrap margin: A1 never wraps on the engineered shrinking word
      [(2,27),(2,39),(1,33),(1,21),(1,13),(2,21),(2,28),(2,38)] nor on
      a deterministic shrinking family (d <= 2, g in {8,16,24}, length
      <= 3), and the normalized wrap proximity (n_min q + c)/(2^N q)
      reaches EXACTLY 1594208/1594323 = 0.9999279... at N = 233 -- the
      margin is thin, and the pin stops any future "A1 has room" claim.
  C8  Cylinder bridge (the step A1's proof needs): on every (d,g) word
      with d,g <= 2 and length <= 2, a residue r <= min(2^N, 64) follows
      the word's parity vector iff it lies in the divisibility class
      {r : 3^D r + c = 0 mod 2^N}, and for b = 1,2,3 the TRUE shortcut
      orbit of n_min - b 2^N equals the affine image (3^D x + c)/2^N
      and stays nonpositive.
  C9  Defect localization: on a deterministic word family (letters <= 4
      length 2, letters <= 3 length 3; 8609 hops), the hop defect K_N
      is an integer obeying the three-term bound, and K_N != 0 forces
      d_{N+1} > d_N + L_N - c - 2 with c the least exponent making the
      anchor bound G < 2^{rho+c} true at both ends of the hop.
  C10 Coherence enemy (keeps the refutation honest): the explicit chain
      (d_0,d_1,d_2) = (1,3,17), g = 1 has G_1 = G_2 = 1 with defects
      K_0 = 4, K_1 = 3236; ord_{3^k}(2) = 2 3^{k-1} for k = 1..8; and
      the one-hop extension d_3 = 6543101591 keeps G_3 = 1 (verified
      modularly -- 2^{d_3} is never formed) with K_2 > 0 by bit length.
  C11 Twin break site (the leg's falsifier-shaped check): the realized
      3x-1 cycle 5 -> 7 -> 10 -> 5 walked in the minus lane for nine
      blocks has c_j < 0, Gamma_j < 0, NT (3^{D_j} > 2^{N_j}), bank
      P_j = (8/9)^j < 1, and the minus-lane closure
      (n-1) P_j = n + Gamma_j - 2^{-rho_j} identically: an NT word with
      a convergent ledger realized by a NON-divergent orbit, so the
      conversion's divergence half consumes P_j >= 1 -- the +1 -- and
      cannot be reused on the twin.
  C12 Separation criterion: over ALL 31 supercritical letters (d,g) with
      d <= 9, g <= 9 (3^d > 2^{d+g}), the fixed point
      gamma*_t = (3^d - 2^d)/(2^{d+g} - 3^d) satisfies
      gamma*_t = -(-1)^{g_t} mod 3, and for every ordered pair
      v_3(gamma*_s - gamma*_t) = 0 iff g_s, g_t have opposite parity
      (930 pairs; the 72 shared-fixed-point pairs are the g = 0 letters,
      all same-parity, read as v_3 = +infinity).
  C13 Parity-alternation dodge: h_j = v_3(gamma_j - gamma*_{t_j}) equals
      d_{t_j} at EVERY index of every four-letter-period word (o1 e1 o2
      e2)^6 over six odd-g and six even-g supercritical letters (1296
      words) -- bounded dodging is generic, not one alphabet's accident.
  C14 Height ceiling: h_j <= D_j at every index of the separator
      Thue-Morse word (256 letters), a C^120 run, the middle band to 16
      stages, and (53,31)^40; plus the exact hugging-domain verdict --
      3^{2900 d} > 2^{2900(d+g)+d} for (2,1),(3,1),(4,2) (hugging needs
      rho_j/D_j < 1/2900 i.o., excluded on both route alphabets) and
      reversed for the near-critical letter (53,31), which is itself
      supercritical (3^53 > 2^84).
  C15 Counting kill: for both filed macro alphabets (CACB/CBCA at totals
      (13,19) with digits 3500387/3^13, 3092579/3^13; BC/CB at totals
      (7,10) with digits 2579/3^7, 2971/3^7): v_2(a_0 - a_1) < N
      (8 and 3), the code -> S(eps) map is injective on all 2^12
      length-12 codes (zero collisions), and the first-difference law
      v_2(S - S') = N m + v_2(a_0 - a_1) holds on all 4032 ordered pairs
      of distinct length-6 codes.
  C16 Separator family (the constructed enemy): every binary code
      through 10 CA/CB half-macros (1024 codes, 20480 letter prefixes)
      has h_j <= 4 with the maximum attained; the Thue-Morse member
      through 512 letters has rho strictly increasing, ledger partial
      sum < 8, and H2_2 at every index -- the full corner package plus
      the bounded dodge, exhaustively at this horizon.
  C17 Middle band (the strata are not exhaustive): B^1 C^1 B^2 C^2 ...
      through 20 stages has h = 3k at the end of every B^k and h = 4k at
      the end of every C^k (unbounded), H2_2 at every index, and
      h_j/rho_j -> 0 witnessed by the exact end-of-stage ratio bound
      decaying strictly across stages 5/10/15/20 to below 2/5.
  C18 Unified display (U+): on EVERY mantissa word with letters <= 3 and
      length <= 5 (199287 words), the weld 2^{delta_0} C_L
      = c_L - (3^{D_L} - 2^{N_L}), the identification n_min^+
      = 2^{delta_0} s_L - 1 with the least positive solution of
      3^{D_L} n + (c_L + 2^{N_L}) = 0 mod 2^{N_L+delta_L}, and the
      display G_L 2^{N_L+delta_L} = 3^{D_L} n_min^+ + (c_L + 2^{N_L})
      all hold exactly, with G_L in [1, 3^{D_L}].
  C19 Locality (the lever-(c) wall brick): with M_j = Q_t c_j
      - P_t 2^{N_j} (h_j = v_3(M_j)), the run identity M_{j+1}
      = 3^{d_t} M_j inside a run and the switch identity Q_s M_j^{(t)}
      = Q_t M_j^{(s)} + Q_s Q_t 2^{N_j} (gamma*_s - gamma*_t) hold
      exactly, and h_j = d_{t_j} r_j + min(h_before, sigma) whenever
      those two valuations differ, on five words: the separator
      Thue-Morse word, the middle band, a parity-alternating word, the
      same-parity run word (A^5 B^7)^6 (sigma = 2, max h = 23 = 3*7+2),
      and a six-letter mixed-alphabet word.
"""

import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

SEEDS = (27, 703, 871, 626331)
PINCH_BLOCKS_PINNED = None  # set below after derivation; see PIN note
A1_ALPHABET = (1, 2, 3)
A1_MAX_LEN = 5
U_ALPHABET = (1, 2, 3)
U_MAX_LEN = 4
SHRINK_WORD = ((2, 27), (2, 39), (1, 33), (1, 21), (1, 13), (2, 21), (2, 28), (2, 38))
SHRINK_RATIO = Fraction(1594208, 1594323)
ENEMY_DEPTHS = (1, 3, 17)
ENEMY_K = (4, 3236)
ENEMY_NEXT_DEPTH = 6543101591
LETTER_A, LETTER_B, LETTER_C = (2, 1), (3, 1), (4, 2)
NEAR_CRITICAL = (53, 31)
HUG_KAPPA = 2900
MACRO_FAMILIES = (
    ((LETTER_C, LETTER_A, LETTER_C, LETTER_B), (LETTER_C, LETTER_B, LETTER_C, LETTER_A)),
    ((LETTER_B, LETTER_C), (LETTER_C, LETTER_B)),
)
MACRO_CARRIES = ((3500387, 3092579), (2579, 2971))
SEP_HALF_MACROS = 10
SEP_TM_LETTERS = 512
MIDDLE_STAGES = 20
UPLUS_MAX_LEN = 5


def fail(name: str, detail: str):
    print(f"FAIL {name}: {detail}")
    sys.exit(1)


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def anchor_blocks(n: int):
    """Yield per-block data of the T-transient of odd seed n down to 1.

    Block j: d_j odd steps then g_j even steps between odd anchors;
    tracks elapsed steps k, exact carry c (c <- 3c + 2^k at odd steps),
    and the even-step bank product Q as an exact Fraction.
    """
    x, k, c = n, 0, 0
    D = 0
    Q = Fraction(1)
    while x != 1:
        d = v2(x + 1)
        for _ in range(d):
            c = 3 * c + (1 << k)
            k += 1
            x = (3 * x + 1) // 2
        g = v2(x)  # x = A - 1 here, A = 3^d m; g = v2(A - 1)
        for _ in range(g):
            Q *= Fraction(x + 2, x + 1)
            k += 1
            x //= 2
        D += d
        yield d, g, D, k, c, Q, x


def rep3(c: int, N: int, threeD: int) -> int:
    """Least positive representative of c * 2^{-N} mod 3^{D}."""
    if threeD == 1:
        return 1
    r = (c * pow(pow(2, N, threeD), -1, threeD)) % threeD
    return r if r != 0 else threeD


def cylinder_min(q: int, c: int, N: int) -> int:
    """Least positive n with 2^N | q n + c."""
    M = 1 << N
    a = (-c * pow(q, -1, M)) % M
    return a if a else M


def anchor_data(word):
    """(q_j, M_j, c_j, D_j, N_j) per prefix, from the deposit recursion."""
    c = D = N = 0
    out = []
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        out.append((3**D, 1 << N, c, D, N))
    return out


def mantissa_data(depths, gaps):
    """(Q_N, 2^{H_N}, C_N, D_N, H_N, L_N) per prefix from the mantissa hop."""
    C = D = H = L = 0
    out = []
    for i, g in enumerate(gaps):
        d = depths[i]
        C = 3**d * C + (1 << H) * ((1 << g) - 1)
        D += d
        H += g + depths[i + 1]
        L += d + g
        out.append((3**D, 1 << H, C, D, H, L))
    return out


def parity_run_ok(n: int, word) -> bool:
    """True iff n's true shortcut orbit follows the word's parity vector."""
    x = n
    for d, g in word:
        for _ in range(d):
            if x % 2 != 1:
                return False
            x = (3 * x + 1) // 2
        for _ in range(g):
            if x % 2 != 0:
                return False
            x //= 2
    return True


def dlog_two_mod_3k(y: int, k: int) -> int:
    """Discrete log of y base 2 modulo 3^k (2 is a primitive root).

    Pohlig-Hellman on the smooth order 2*3^(k-1).
    """
    q = 3**k
    y %= q
    if y % 3 == 0:
        fail("C10-dlog", f"y {y} not a unit mod 3^{k}")
    n = 2 * 3 ** (k - 1)
    if k == 1:
        return 0 if y == 1 else 1
    e2 = 0 if pow(y, n // 2, q) == 1 else 1
    m = k - 1
    h = pow(2, 2, q)
    hinv = pow(h, -1, q)
    z = pow(y, 2, q)
    base = pow(h, 3 ** (m - 1), q)
    x = 0
    for i in range(m):
        zi = (z * pow(hinv, x, q)) % q
        target = pow(zi, 3 ** (m - 1 - i), q)
        for digit in range(3):
            if pow(base, digit, q) == target:
                x += digit * 3**i
                break
        else:
            fail("C10-dlog", f"no digit at i={i}")
    m3 = 3**m
    e = x + m3 * ((e2 - x) * pow(m3, -1, 2) % 2)
    if pow(2, e, q) != y:
        fail("C10-dlog", f"dlog self-check k={k}")
    return e % n


def run_orbit_checks():
    pinch_checked = 0
    total_blocks = 0
    for n in SEEDS:
        c_rec = 0
        N_prev = 0
        for d, _g, D, N, c, Q, x in anchor_blocks(n):
            total_blocks += 1
            threeD = 3**D
            # C1a: per-step carry vs deposit recursion.
            c_rec = (3**d) * c_rec + (1 << N_prev) * (3**d - 2**d)
            if c_rec != c:
                fail("C1-deposit", f"seed {n} D={D}: recursion {c_rec} != per-step {c}")
            # C1b: MASTER.
            if (1 << N) * x != threeD * n + c:
                fail("C1-master", f"seed {n} D={D}")
            # C2: anchor factorisation via the even-step bank product.
            if (x + 1) * (1 << N) * Q.denominator != (n + 1) * threeD * Q.numerator:
                fail("C2-factorisation", f"seed {n} D={D}")
            # C3: pinch past the effective threshold.
            if (n + 1) * Q < (1 << N):
                r = rep3(c, N, threeD)
                if r != x:
                    fail("C3-pinch", f"seed {n} D={D}: rep {r} != anchor {x}")
                pinch_checked += 1
            N_prev = N
    return total_blocks, pinch_checked


def run_a1_exhaustive():
    checked = 0
    for L in range(1, A1_MAX_LEN + 1):
        for word in product(product(A1_ALPHABET, A1_ALPHABET), repeat=L):
            c = 0
            D = N = 0
            gamma = Fraction(0)
            phi_prev = None
            for d, g in word:
                # Gamma increment law, before the block is applied.
                rho_pow = Fraction(3**D, 1 << N)  # 2^{rho_j} exact
                inc = (1 / rho_pow) * (1 - Fraction(2**d, 3**d))
                c = (3**d) * c + (1 << N) * (3**d - 2**d)
                D += d
                N += d + g
                gamma_next = Fraction(c, 3**D)
                if gamma_next - gamma != inc:
                    fail("C4-gamma", f"word {word} D={D}")
                gamma = gamma_next
                # A1 at this prefix.
                threeD = 3**D
                r = rep3(c, N, threeD)
                inv3 = pow(threeD, -1, 1 << N)
                nm = (-c * inv3) % (1 << N)
                n_min = nm if nm != 0 else (1 << N)
                if r * (1 << N) != threeD * n_min + c:
                    fail("C4-a1", f"word {word} prefix D={D}: rep {r} n_min {n_min}")
                # Phi = n_min + Gamma strictly increasing at every prefix step.
                phi = n_min + gamma
                if phi_prev is not None and phi <= phi_prev:
                    fail("C4-phi-mono", f"word {word} prefix D={D}: {phi} <= {phi_prev}")
                phi_prev = phi
                checked += 1
    return checked


def run_mantissa_display():
    checked_words = 0
    for L in range(1, U_MAX_LEN + 1):
        for flat in product(U_ALPHABET, repeat=2 * L + 1):
            depths = flat[: L + 1]
            gaps = flat[L + 1 :]
            checked_words += 1
            for i, (Q, MH, C, D, H, Lsum) in enumerate(mantissa_data(depths, gaps)):
                G = rep3(C, H, Q)
                s = cylinder_min(Q, C, H)
                # (MU): the projected storage identity.
                if G * MH != Q * s + C:
                    fail("C5-mu", f"depths {depths} gaps {gaps} i={i}")
                # (U): the display with the per-prefix clock factor.
                lhs = Fraction(G * (1 << Lsum), Q)
                shift = Fraction(2) ** (depths[0] - depths[i + 1])
                if lhs != shift * (s + Fraction(C, Q)):
                    fail("C5-u", f"depths {depths} gaps {gaps} i={i}")
                # jaw at the exact-depth endpoint mantissa.
                mod = 2 * MH
                s_exact = ((MH - C) * pow(Q, -1, mod)) % mod or mod
                m_end = (Q * s_exact + C) // MH
                if m_end % 2 == 0 or m_end < G:
                    fail("C5-jaw", f"depths {depths} gaps {gaps} i={i}: m {m_end} G {G}")
    # The exact-cylinder counterexample must be REPRODUCED as a failure of
    # the other convention -- this is what pins the projected convention.
    depths, gaps = (1, 2), (1,)
    (Q, MH, C, D, H, Lsum) = mantissa_data(depths, gaps)[-1]
    G = rep3(C, H, Q)
    s_proj = cylinder_min(Q, C, H)
    mod = 2 * MH
    s_exact = ((MH - C) * pow(Q, -1, mod)) % mod or mod
    lhs = Fraction(G * (1 << Lsum), Q)
    shift = Fraction(2) ** (depths[0] - depths[-1])
    rhs_proj = shift * (s_proj + Fraction(C, Q))
    rhs_exact = shift * (s_exact + Fraction(C, Q))
    if not (
        s_proj == 5
        and s_exact == 13
        and lhs == rhs_proj == Fraction(8, 3)
        and rhs_exact == Fraction(20, 3)
        and 2 ** depths[0] * s_exact - 1 == 25
    ):
        fail(
            "C5-counterexample",
            f"s_proj {s_proj} s_exact {s_exact} lhs {lhs} rhs_exact {rhs_exact}",
        )
    return checked_words


def run_closure_and_jaw():
    blocks = 0
    b1_checked = 0
    for n in SEEDS:
        d0 = v2(n + 1)
        m0 = (n + 1) >> d0
        C = H = 0
        for d, g, D, N, c, Q, x in anchor_blocks(n):
            blocks += 1
            q, M = 3**D, 1 << N
            gamma = Fraction(c, q)
            rho_inv = Fraction(M, q)  # 2^{-rho_j} exact
            # C6a: CLOSURE.
            if (n + 1) * Q != n + gamma + rho_inv:
                fail("C6-closure", f"seed {n} D={D}")
            # C6b: B1 display past the threshold.
            if (n + 1) * Q < M:
                b1_checked += 1
                r = rep3(c, N, q)
                if Fraction(r) != (n + 1) * Q / rho_inv - 1:
                    fail("C6-b1-display", f"seed {n} D={D}")
            # C6c: mantissa relation and jaw at this block's endpoint.
            d_next = v2(x + 1)
            m_end = (x + 1) >> d_next
            C = 3**d * C + (1 << H) * ((1 << g) - 1)
            H += g + d_next
            if (1 << H) * m_end != q * m0 + C:
                fail("C6-mantissa", f"seed {n} D={D}")
            G = rep3(C, H, q)
            if m_end < G:
                fail("C6-jaw", f"seed {n} D={D}: m {m_end} G {G}")
    return blocks, b1_checked


def run_wrap_margin():
    checked = 0
    max_ratio = Fraction(0)
    words = [SHRINK_WORD]
    for L in range(1, 4):
        for flat in product(((1, 8), (1, 16), (1, 24), (2, 8), (2, 16), (2, 24)), repeat=L):
            words.append(flat)
    for word in words:
        for q, M, c, D, N in anchor_data(word):
            checked += 1
            n = cylinder_min(q, c, N)
            r = rep3(c, N, q)
            # A1 == no wrap.
            if r * M != q * n + c:
                fail("C7-wrap", f"word {word} N={N}")
            ratio = Fraction(n * q + c, M * q)
            if ratio > max_ratio:
                max_ratio = ratio
    # PIN: the engineered shrinking word's terminal proximity, exactly.
    if max_ratio != SHRINK_RATIO or max_ratio <= Fraction(999, 1000):
        fail("C7-ratio", f"max ratio {max_ratio} != {SHRINK_RATIO}")
    return checked


def run_cylinder_bridge():
    words_checked = 0
    for L in range(1, 3):
        for word in product(product((1, 2), (1, 2)), repeat=L):
            words_checked += 1
            q, M, c, D, N = anchor_data(word)[-1]
            n = cylinder_min(q, c, N)
            # (a) the least member realizes the word's parity vector.
            if not parity_run_ok(n, word):
                fail("C8-min", f"word {word} n_min {n}")
            # (b) follows-the-word iff in-the-class, on a residue window.
            for r in range(1, min(M, 64) + 1):
                if parity_run_ok(r, word) != ((q * r + c) % M == 0):
                    fail("C8-class", f"word {word} r={r}")
            # (c) nonpositive class members: true orbit == affine image, <= 0.
            for b in range(1, 4):
                npos = n - b * M
                x = npos
                for d, g in word:
                    for _ in range(d + g):
                        x = (3 * x + 1) // 2 if x % 2 else x // 2
                if Fraction(x) != Fraction(q * npos + c, M) or x > 0:
                    fail("C8-nonpositive", f"word {word} b={b}: true {x}")
    return words_checked


def _anchor_c_needed(G: int, D: int, L: int) -> int:
    """Least c with G < 2^{rho+c}, i.e. G 2^L < 2^c 3^D."""
    c = 0
    while G * (1 << L) >= (1 << c) * 3**D:
        c += 1
    return c


def run_defect_localization():
    hops = 0
    domains = [((1, 2, 3, 4), 2), ((1, 2, 3), 3)]
    for alphabet, L in domains:
        for flat in product(alphabet, repeat=2 * L + 1):
            depths = flat[: L + 1]
            gaps = flat[L + 1 :]
            rows = mantissa_data(depths, gaps)
            G_prev = 1
            Lsum_prev = 0
            for i, (Q, MH, C, D, H, Lsum) in enumerate(rows):
                gamma, d, d_next = gaps[i], depths[i], depths[i + 1]
                G = rep3(C, H, Q)
                num = (1 << (gamma + d_next)) * G - 3**d * G_prev - ((1 << gamma) - 1)
                if num % Q != 0:
                    fail("C9-integrality", f"depths {depths} gaps {gaps} i={i}")
                K = num // Q
                hops += 1
                c_here = max(
                    _anchor_c_needed(G_prev, D - d, Lsum_prev),
                    _anchor_c_needed(G, D, Lsum),
                )
                bound = (
                    Fraction(1 << (c_here + d_next), 1 << (d + Lsum_prev))
                    + Fraction(1 << c_here, 1 << Lsum_prev)
                    + Fraction((1 << gamma) - 1, Q)
                )
                if abs(K) > bound:
                    fail("C9-bound", f"depths {depths} gaps {gaps} i={i}: K={K}")
                if K != 0 and d_next <= d + Lsum_prev - c_here - 2:
                    fail("C9-localization", f"depths {depths} gaps {gaps} i={i}: K={K}")
                G_prev = G
                Lsum_prev = Lsum
    return hops


def run_coherence_enemy():
    # ord_{3^k}(2) = 2 * 3^{k-1} for k = 1..8, by direct order tests.
    for k in range(1, 9):
        q, n = 3**k, 2 * 3 ** (k - 1)
        if pow(2, n, q) != 1 or (k > 1 and pow(2, n // 3, q) == 1) or pow(2, n // 2, q) == 1:
            fail("C10-order", f"ord_(3^{k})(2) != 2*3^{k-1}")
    # The explicit chain: depths (1,3,17), gaps all 1.
    depths, gaps = ENEMY_DEPTHS, (1, 1)
    rows = mantissa_data(depths, gaps)
    Gs = [rep3(C, H, Q) for (Q, MH, C, D, H, L) in rows]
    if Gs != [1, 1]:
        fail("C10-G", f"chain G values {Gs} != [1, 1]")
    Ks = []
    G_prev = 1
    for i, (Q, MH, C, D, H, L) in enumerate(rows):
        num = (1 << (gaps[i] + depths[i + 1])) * Gs[i] - 3 ** depths[i] * G_prev - (
            (1 << gaps[i]) - 1
        )
        if num % Q != 0:
            fail("C10-integrality", f"hop {i}")
        Ks.append(num // Q)
        G_prev = Gs[i]
    if tuple(Ks) != ENEMY_K:
        fail("C10-K", f"chain K values {Ks} != {list(ENEMY_K)}")
    # One-hop extension: minimal d_3 keeping G_3 = 1, entirely modular.
    D3 = sum(depths)
    Q3 = 3**D3
    target = (3 ** depths[-1] + 1) % Q3
    e = dlog_two_mod_3k(target, D3)
    order3 = 2 * 3 ** (D3 - 1)
    delta3 = (e - 1) % order3 or order3
    if delta3 != ENEMY_NEXT_DEPTH:
        fail("C10-depth", f"minimal next depth {delta3} != {ENEMY_NEXT_DEPTH}")
    g3 = rep3(target, 1 + delta3, Q3)
    if g3 != 1:
        fail("C10-G3", f"G_3 {g3} != 1")
    # K_2 > 0 by bit length alone: 2^{1+d_3} G_3 exceeds 3^{d_2} G_2 + 2 - 1.
    if not (1 + delta3) > (Q3 + 3 ** depths[-1] + 1).bit_length():
        fail("C10-K2", "K_2 positivity by bit length failed")
    return delta3


def run_twin_break_site():
    n = 5
    x = n
    c = 0
    elapsed = D = 0
    P = Fraction(1)
    blocks = 0
    for j in range(1, 10):
        d = 0
        while x % 2 == 1:
            c = 3 * c - (1 << elapsed)
            x = (3 * x - 1) // 2
            elapsed += 1
            d += 1
        g = 0
        while x % 2 == 0:
            P *= Fraction(x - 2, x - 1)
            x //= 2
            elapsed += 1
            g += 1
        D += d
        blocks += 1
        q, M = 3**D, 1 << elapsed
        gamma = Fraction(c, q)
        if M * x != q * n + c:
            fail("C11-master", f"block {j}")
        if not (gamma < 0 and q > M and P < 1):
            fail("C11-signs", f"block {j}: Gamma {gamma} rho>0 {q > M} P {P}")
        if P != Fraction(8, 9) ** j:
            fail("C11-bank", f"block {j}: P {P} != (8/9)^{j}")
        if (n - 1) * P != n + gamma - Fraction(M, q):
            fail("C11-closure", f"block {j}")
    if x != n or blocks != 9:
        fail("C11-cycle", f"terminal {x} blocks {blocks}")
    return blocks


def v3_frac(fr: Fraction) -> int:
    """3-adic valuation of a nonzero Fraction."""
    n, d = fr.numerator, fr.denominator
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    while d % 3 == 0:
        d //= 3
        v -= 1
    return v


def gamma_fix(d: int, g: int) -> Fraction:
    """Fixed point of the per-letter deposit map in the gamma coordinate."""
    return Fraction(3**d - 2**d, 2 ** (d + g) - 3**d)


def deviation_walk(word):
    """Per index: (h_j, D_j, N_j, c_j) with h_j = v_3(gamma_j - gamma*_{t_j})."""
    c = D = N = 0
    out = []
    for d, g in word:
        c = 3**d * c + (1 << N) * (3**d - 2**d)
        D += d
        N += d + g
        out.append((v3_frac(Fraction(c, 1 << N) - gamma_fix(d, g)), D, N, c))
    return out


def supercritical_letters(dmax: int, gmax: int):
    return [
        (d, g)
        for d in range(1, dmax + 1)
        for g in range(0, gmax + 1)
        if 3**d > 2 ** (d + g)
    ]


def sep_word(code):
    """Concatenation of Q_0 = CA, Q_1 = CB along a binary code."""
    out = []
    for b in code:
        out.extend((LETTER_C, LETTER_A) if b == 0 else (LETTER_C, LETTER_B))
    return out


def middle_band_word(stages: int):
    out = []
    for k in range(1, stages + 1):
        out.extend([LETTER_B] * k + [LETTER_C] * k)
    return out


def h2v_ok(word, V: int) -> bool:
    """3 d_{j+1} <= 2 g_j + 5V at every adjacent index."""
    return all(3 * word[i + 1][0] <= 2 * word[i][1] + 5 * V for i in range(len(word) - 1))


def run_separation_criterion():
    letters = supercritical_letters(9, 9)
    if len(letters) != 31:
        fail("C12-count", f"supercritical letters {len(letters)} != 31")
    for d, g in letters:
        resid = gamma_fix(d, g) + (-1) ** g
        if resid != 0 and v3_frac(resid) < 1:
            fail("C12-residue", f"letter ({d},{g})")
    pairs = shared = 0
    for s in letters:
        for t in letters:
            if s == t:
                continue
            pairs += 1
            fs, ft = gamma_fix(*s), gamma_fix(*t)
            opposite = (s[1] - t[1]) % 2 == 1
            if fs == ft:
                shared += 1
                if opposite:
                    fail("C12-shared", f"{s} {t}: shared fixed point, opposite parity")
                continue
            if (v3_frac(fs - ft) == 0) != opposite:
                fail("C12-sep", f"{s} {t}: v3 {v3_frac(fs - ft)} opposite {opposite}")
    if pairs != 930 or shared != 72:
        fail("C12-pairs", f"pairs {pairs} != 930 or shared {shared} != 72")
    return pairs


def run_parity_alternation():
    odd = [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (4, 3)]
    even = [(4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (7, 4)]
    words = 0
    for o1 in odd:
        for e1 in even:
            for o2 in odd:
                for e2 in even:
                    words += 1
                    word = [o1, e1, o2, e2] * 6
                    for (h, D, N, c), (d, g) in zip(deviation_walk(word), word):
                        if h != d:
                            fail("C13-h", f"{(o1, e1, o2, e2)}: h {h} != d {d}")
    if words != 1296:
        fail("C13-count", f"words {words} != 1296")
    return words


def run_height_ceiling():
    tm = [bin(k).count("1") % 2 for k in range(SEP_TM_LETTERS // 4)]
    stress = (
        sep_word(tm),
        [LETTER_C] * 120,
        middle_band_word(16),
        [NEAR_CRITICAL] * 40,
    )
    checked = 0
    for word in stress:
        for h, D, N, c in deviation_walk(word):
            checked += 1
            if h > D:
                fail("C14-ceiling", f"h {h} > D {D}")
    for d, g in (LETTER_A, LETTER_B, LETTER_C):
        if not 3 ** (HUG_KAPPA * d) > 2 ** (HUG_KAPPA * (d + g) + d):
            fail("C14-excluded", f"letter ({d},{g}) not hugging-excluded")
    d, g = NEAR_CRITICAL
    if not (3**53 > 2**84 and 3 ** (HUG_KAPPA * d) < 2 ** (HUG_KAPPA * (d + g) + d)):
        fail("C14-near-critical", "(53,31) not supercritical-and-permitted")
    return checked


def _macro_totals_and_digits(macros):
    totals = set()
    digits = []
    for m in macros:
        data = anchor_data(m)[-1]
        _, _, c, D, N = data
        totals.add((D, N))
        digits.append(Fraction(c, 3**D))
    if len(totals) != 1:
        fail("C15-totals", f"unequal macro totals {totals}")
    (D, N) = totals.pop()
    return D, N, digits


def run_counting_kill():
    for fam_i, (macros, carries) in enumerate(zip(MACRO_FAMILIES, MACRO_CARRIES)):
        D, N, digits = _macro_totals_and_digits(macros)
        a0, a1 = digits
        if (a0.numerator, a1.numerator) != carries or a0.denominator != 3**D:
            fail("C15-digits", f"family {fam_i}: {a0}, {a1}")
        sep = v2((a0 - a1).numerator)
        if sep >= N:
            fail("C15-sep", f"family {fam_i}: v2(a0-a1) {sep} >= N {N}")
        x = Fraction(1 << N, 3**D)
        values = set()
        for code in range(1 << 12):
            s = sum(
                (a0 if (code >> k) & 1 == 0 else a1) * x**k for k in range(12)
            )
            if s in values:
                fail("C15-collision", f"family {fam_i}: code {code}")
            values.add(s)
        sums6 = [
            sum((a0 if (c >> k) & 1 == 0 else a1) * x**k for k in range(6))
            for c in range(1 << 6)
        ]
        for c1 in range(1 << 6):
            for c2 in range(1 << 6):
                if c1 == c2:
                    continue
                m = next(k for k in range(6) if (c1 >> k) & 1 != (c2 >> k) & 1)
                if v2((sums6[c1] - sums6[c2]).numerator) != N * m + sep:
                    fail("C15-firstdiff", f"family {fam_i}: codes {c1},{c2}")
    return len(MACRO_FAMILIES)


def run_separator_family():
    max_h = 0
    prefixes = 0
    for code in range(1 << SEP_HALF_MACROS):
        word = sep_word([(code >> i) & 1 for i in range(SEP_HALF_MACROS)])
        walk = deviation_walk(word)
        prefixes += len(walk)
        max_h = max(max_h, max(h for h, D, N, c in walk))
    if max_h != 4:
        fail("C16-h", f"max h {max_h} != 4")
    if prefixes != (1 << SEP_HALF_MACROS) * 2 * SEP_HALF_MACROS:
        fail("C16-count", f"prefixes {prefixes}")
    tm = [bin(k).count("1") % 2 for k in range(SEP_TM_LETTERS // 2)]
    word = sep_word(tm)
    walk = deviation_walk(word)
    ledger = Fraction(1)
    rho_prev = None
    for h, D, N, c in walk:
        rho_pow = Fraction(3**D, 1 << N)
        if rho_prev is not None and rho_pow <= rho_prev:
            fail("C16-rho", f"rho not strictly increasing at D {D}")
        rho_prev = rho_pow
        ledger += 1 / rho_pow
    if ledger >= 8:
        fail("C16-ledger", f"ledger partial sum {float(ledger):.3f} >= 8")
    if not h2v_ok(word, 2):
        fail("C16-h2", "H2_2 fails on the Thue-Morse member")
    return prefixes


def run_middle_band():
    word = middle_band_word(MIDDLE_STAGES)
    walk = deviation_walk(word)
    if not h2v_ok(word, 2):
        fail("C17-h2", "H2_2 fails on the middle band")
    idx = 0
    for k in range(1, MIDDLE_STAGES + 1):
        idx += k
        if walk[idx - 1][0] != 3 * k:
            fail("C17-endB", f"stage {k}: h {walk[idx - 1][0]} != {3 * k}")
        idx += k
        if walk[idx - 1][0] != 4 * k:
            fail("C17-endC", f"stage {k}: h {walk[idx - 1][0]} != {4 * k}")
    # h_j/rho_j -> 0 witnessed at the horizon: the end-of-stage upper
    # bound 1000 h / (1584 D - 1000 N) (rho_j > 1.584 D_j - N_j exactly,
    # via 1584/1000 < log2 3) decays strictly across stages 5/10/15/20
    # and ends below 2/5.
    ratios = []
    idx = 0
    for k in range(1, MIDDLE_STAGES + 1):
        idx += 2 * k
        if k % 5 == 0:
            h, D, N, c = walk[idx - 1]
            ratios.append(Fraction(1000 * h, 1584 * D - 1000 * N))
    if not all(ratios[i] > ratios[i + 1] for i in range(len(ratios) - 1)):
        fail("C17-ratio", f"end-of-stage ratio bounds not decaying: {ratios}")
    if not ratios[-1] < Fraction(2, 5):
        fail("C17-ratio-final", f"final ratio bound {ratios[-1]} >= 2/5")
    return len(walk)


def run_unified_display():
    checked_words = 0
    for L in range(1, UPLUS_MAX_LEN + 1):
        for flat in product(U_ALPHABET, repeat=2 * L + 1):
            depths = flat[: L + 1]
            gaps = flat[L + 1 :]
            checked_words += 1
            word = list(zip(depths[:-1], gaps))
            qq, MM, cL, D, N = anchor_data(word)[-1]
            Q, MH, C, D2, H, Lsum = mantissa_data(depths, gaps)[-1]
            if D2 != D:
                fail("C18-D", f"depths {depths} gaps {gaps}")
            delta0, deltaL = depths[0], depths[-1]
            # the weld: 2^{delta_0} C_L = c_L - (3^{D_L} - 2^{N_L}).
            if (1 << delta0) * C != cL - (3**D - (1 << N)):
                fail("C18-weld", f"depths {depths} gaps {gaps}")
            # n_min^+ from the projected seed vs the augmented congruence.
            s = cylinder_min(Q, C, H)
            n_plus = (1 << delta0) * s - 1
            n_cong = cylinder_min(3**D, cL + (1 << N), N + deltaL)
            if n_plus != n_cong:
                fail("C18-nplus", f"depths {depths} gaps {gaps}: {n_plus} {n_cong}")
            # the boxed display, and G in the residue range.
            G = rep3(C, H, Q)
            if not 1 <= G <= Q:
                fail("C18-range", f"depths {depths} gaps {gaps}: G {G}")
            if G * (1 << (N + deltaL)) != 3**D * n_plus + (cL + (1 << N)):
                fail("C18-display", f"depths {depths} gaps {gaps}")
    return checked_words


def _m_witness(letter, c, N):
    d, g = letter
    fix = gamma_fix(d, g)
    return fix.denominator * c - fix.numerator * (1 << N)


def run_locality():
    tm = [bin(k).count("1") % 2 for k in range(64)]
    words = (
        sep_word(tm),
        middle_band_word(12),
        [(2, 1), (4, 2), (3, 1), (5, 2)] * 12,
        ([LETTER_A] * 5 + [LETTER_B] * 7) * 6,
        [(2, 1), (4, 2), (6, 1), (5, 2), (3, 1), (7, 2)] * 8,
    )
    max_h_run_word = 0
    for wi, word in enumerate(words):
        c = D = N = 0
        h_prev = None
        run_len = 0
        prev_letter = None
        for j, (d, g) in enumerate(word):
            c_before, N_before = c, N
            c = 3**d * c + (1 << N) * (3**d - 2**d)
            D += d
            N += d + g
            M_now = _m_witness((d, g), c, N)
            h = v3_frac(Fraction(M_now, 1))
            if prev_letter == (d, g):
                run_len += 1
                # (RUN): M_{j+1} = 3^{d} M_j exactly inside a run.
                M_prev = _m_witness((d, g), c_before, N_before)
                if M_now != 3**d * M_prev:
                    fail("C19-run", f"word {wi} j {j}")
            else:
                run_len = 1
                if prev_letter is not None:
                    # (SWITCH) at the same index j (after applying letter j):
                    # Q_s M^{(t)} = Q_t M^{(s)} + Q_s Q_t 2^N (gamma*_s - gamma*_t)
                    s_letter, t_letter = prev_letter, (d, g)
                    fs, ft = gamma_fix(*s_letter), gamma_fix(*t_letter)
                    Ms = _m_witness(s_letter, c, N)
                    Mt = _m_witness(t_letter, c, N)
                    lhs = fs.denominator * Mt
                    rhs = ft.denominator * Ms + fs.denominator * ft.denominator * (
                        1 << N
                    ) * (fs - ft)
                    if lhs != rhs:
                        fail("C19-switch", f"word {wi} j {j}")
                    # locality: h = d*r + min(h_before, sigma) when they differ.
                    if fs != ft:
                        sigma = v3_frac(fs - ft)
                        if h_prev is not None and h_prev != sigma:
                            if h != d * run_len + min(h_prev, sigma):
                                fail("C19-local", f"word {wi} j {j}: h {h}")
            h_prev = h
            prev_letter = (d, g)
            if wi == 3:
                max_h_run_word = max(max_h_run_word, h)
    if max_h_run_word != 23:
        fail("C19-runword", f"max h on (A^5 B^7)^6 is {max_h_run_word} != 23")
    return len(words)


def main():
    total_blocks, pinch_checked = run_orbit_checks()
    # PIN: the four transients carry exactly 147 blocks (the survey probe's
    # 147/147 count is C1/C2 on all of them); exactly 140 sit past the
    # pinch threshold and all pass. Falsifying the pinch on any threshold
    # block flips C3 before these counts are reached.
    if total_blocks != 147:
        fail("C1-count", f"total blocks {total_blocks} != 147")
    if pinch_checked != 140:
        fail("C3-count", f"threshold blocks checked {pinch_checked} != 140")
    a1_checked = run_a1_exhaustive()
    expected = sum(9**L * L for L in range(1, A1_MAX_LEN + 1))
    if a1_checked != expected:
        fail("C4-count", f"A1 prefixes checked {a1_checked} != {expected}")
    u_words = run_mantissa_display()
    u_expected = sum(3 ** (2 * L + 1) for L in range(1, U_MAX_LEN + 1))
    if u_words != u_expected:
        fail("C5-count", f"mantissa words checked {u_words} != {u_expected}")
    closure_blocks, b1_checked = run_closure_and_jaw()
    if closure_blocks != 147 or b1_checked != 140:
        fail("C6-count", f"blocks {closure_blocks}/147, B1 {b1_checked}/140")
    wrap_checked = run_wrap_margin()
    bridge_words = run_cylinder_bridge()
    if bridge_words != 20:
        fail("C8-count", f"bridge words {bridge_words} != 20")
    hops = run_defect_localization()
    hops_expected = 2 * 4**5 + 3 * 3**7
    if hops != hops_expected:
        fail("C9-count", f"hops {hops} != {hops_expected}")
    enemy_depth = run_coherence_enemy()
    twin_blocks = run_twin_break_site()
    sep_pairs = run_separation_criterion()
    alt_words = run_parity_alternation()
    ceiling_prefixes = run_height_ceiling()
    macro_families = run_counting_kill()
    sep_prefixes = run_separator_family()
    if sep_prefixes != 20480:
        fail("C16-total", f"separator prefixes {sep_prefixes} != 20480")
    band_letters = run_middle_band()
    if band_letters != MIDDLE_STAGES * (MIDDLE_STAGES + 1):
        fail("C17-count", f"band letters {band_letters}")
    uplus_words = run_unified_display()
    uplus_expected = sum(3 ** (2 * L + 1) for L in range(1, UPLUS_MAX_LEN + 1))
    if uplus_words != uplus_expected:
        fail("C18-count", f"(U+) words {uplus_words} != {uplus_expected}")
    locality_words = run_locality()
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    (out / "results.json").write_text(
        json.dumps(
            {
                "seeds": list(SEEDS),
                "total_blocks": total_blocks,
                "pinch_threshold_blocks_checked": pinch_checked,
                "a1_words_alphabet": list(A1_ALPHABET),
                "a1_max_len": A1_MAX_LEN,
                "a1_prefixes_checked": a1_checked,
                "mantissa_words_checked": u_words,
                "closure_blocks": closure_blocks,
                "b1_display_blocks": b1_checked,
                "wrap_prefixes_checked": wrap_checked,
                "max_wrap_proximity": [SHRINK_RATIO.numerator, SHRINK_RATIO.denominator],
                "bridge_words": bridge_words,
                "localization_hops": hops,
                "enemy_chain_K": list(ENEMY_K),
                "enemy_next_depth": enemy_depth,
                "twin_cycle_blocks": twin_blocks,
                "separation_pairs": sep_pairs,
                "alternating_words": alt_words,
                "ceiling_prefixes": ceiling_prefixes,
                "macro_families": macro_families,
                "separator_prefixes": sep_prefixes,
                "middle_band_letters": band_letters,
                "u_plus_words": uplus_words,
                "locality_words": locality_words,
            },
            indent=2,
        )
        + "\n"
    )
    print(
        f"GREEN: {total_blocks} blocks (C1/C2), pinch on {pinch_checked} "
        f"threshold blocks; A1 {a1_checked} prefixes exact with Phi strictly "
        f"increasing; CLOSURE/B1-display/jaw on {closure_blocks}/{b1_checked} "
        f"blocks; (U) {u_words} mantissa words exact with the exact-cylinder "
        f"counterexample; max wrap proximity {SHRINK_RATIO} over "
        f"{wrap_checked} prefixes; cylinder bridge on {bridge_words} words; "
        f"{hops} hops localized; enemy chain K={list(ENEMY_K)} next depth "
        f"{enemy_depth}; twin cycle exhibit {twin_blocks} blocks; separation "
        f"criterion on {sep_pairs} pairs; {alt_words} alternating dodgers; "
        f"height ceiling on {ceiling_prefixes} prefixes with the exact "
        f"hugging-domain verdict; counting kill on {macro_families} macro "
        f"families; separator enemy exhaustive on {sep_prefixes} prefixes "
        f"(max h 4); middle band {band_letters} letters (h unbounded, "
        f"ratio decaying); (U+) on {uplus_words} words; locality on "
        f"{locality_words} words."
    )


if __name__ == "__main__":
    main()
