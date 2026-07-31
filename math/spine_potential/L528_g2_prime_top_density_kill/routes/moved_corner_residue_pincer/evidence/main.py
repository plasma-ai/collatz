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
        f"{enemy_depth}; twin cycle exhibit {twin_blocks} blocks."
    )


if __name__ == "__main__":
    main()
