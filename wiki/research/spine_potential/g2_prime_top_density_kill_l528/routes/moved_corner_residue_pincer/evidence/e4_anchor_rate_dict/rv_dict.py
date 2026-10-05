#!/usr/bin/env python3
"""Independent implementation of DICT from the statements alone.

Statements consumed (live corpus pages; NOT the producer source):

  L647 `_index.md` statement block:
    blocks (d_j, g_j), d_j >= 1 odd steps then g_j >= 1 even steps;
    D_j = sum d_i, N_j = sum (d_i + g_i); 2^{rho_j} = 3^{D_j}/2^{N_j} exact;
    deposit recursion c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j} (3^{d_{j+1}} -
    2^{d_{j+1}}), c_0 = 0; the j-prefix cylinder is the single class
    3^{D_j} n + c_j = 0 (mod 2^{N_j}); n_min(j) its least positive member;
    Phi_j = n_min(j) + Gamma_j with Gamma_j = c_j/3^{D_j}.

  moved_corner_residue_pincer item 5 (b)/(d):
    n_min^+(j) = least positive solution of
      3^{D_j} n + (c_j + 2^{N_j}) = 0 (mod 2^{N_j + d_{j+1}});
    G_j 2^{N_j + d_{j+1}} = 3^{D_j} n_min^+(j) + (c_j + 2^{N_j});
    Z_j = G_j 2^{-rho_j}.

  DICT claims verified (from the filed statements only): (D1) n^+ = n +
  t 2^{N_j} with 0 <= t < 2^d; (D2) t = -(x_min + 1)
  q^{-1} mod 2^d; (D3) 2^d Z_j = Phi_j + t 2^{N_j} + 2^{-rho_j} exactly;
  (D4) t = 0 iff x_min = -1 mod 2^d; (D5) the sandwich; plus the nesting
  inequality n_min(j+1) >= n_min^+(j) that DICT-RATE leans on.

Independent legs this implementation adds (mine, not reruns):
  - n_min re-derived by DIRECT ORBIT SIMULATION at every prefix (the
    congruence minimum's own orbit must realize the parity prefix), plus
    brute-force minimality scans at small N_j (verifying the single-class
    fact without citing it).
  - n_min^+ orbit-checked: follows prefix AND next d_{j+1} steps odd; brute
    minimality scan at small N_j.
  - Edge-case hunts E1-E6: d at the alphabet
    ceiling, t at both extremes with D5 equality, n_min-unchanged runs on
    the full CA/CB code tree to 18 macros (probe-record replication),
    A1 wrap margin, non-NT words, d = 1 blocks.
  - Mutation teeth M1-M4: each mutated law must FAIL on an inhabited case.

Exact integer/Fraction arithmetic; stdlib only; exit 0 = all checks green.
"""

import sys
from fractions import Fraction
from itertools import product

CHECKS = 0
FAILS = []


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL:", label)


# ---------------------------------------------------------------- block words
def word_state(blocks):
    """Yield (j, d_next, D, N, c, q, M) after j blocks, with d_next the depth
    of block j+1 (None at the last state). Deposit recursion per L647."""
    D = N = 0
    c = 0
    states = []
    for j in range(len(blocks)):
        d_next = blocks[j][0]
        states.append((j, d_next, D, N, c))
        d, g = blocks[j]
        c = 3**d * c + 2**N * (3**d - 2**d)
        D += d
        N += d + g
    states.append((len(blocks), None, D, N, c))
    return states


def parity_prefix(blocks, upto=None):
    """Shortcut parity word of the block sequence: 1^d 0^g per block."""
    out = []
    for d, g in blocks:
        out.extend([1] * d + [0] * g)
        if upto is not None and len(out) >= upto:
            return out[:upto]
    return out


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_parities(n, steps):
    out = []
    x = n
    for _ in range(steps):
        out.append(x & 1)
        x = T(x)
    return out, x


def n_min_plain(D, N, c):
    """Least positive member of 3^D n + c = 0 (mod 2^N)."""
    M = 1 << N
    n = (-c * pow(3**D, -1, M)) % M
    return n if n else M


def n_min_aug(D, N, c, d):
    """Least positive solution of 3^D n + (c + 2^N) = 0 (mod 2^{N+d})."""
    Md = 1 << (N + d)
    n = (-(c + (1 << N)) * pow(3**D, -1, Md)) % Md
    return n if n else Md


# ------------------------------------------------------------- the DICT check
def dict_check_word(blocks, tag, stats, simulate_orbits=True, brute_max_N=14):
    """Run every DICT check at every proper prefix of the block word."""
    states = word_state(blocks)
    pw = parity_prefix(blocks)
    prev_nmin = None
    prev_naug = None
    prev_geom = None  # (M, d, g_next) of the previous prefix, for N1's split
    for (j, d_next, D, N, c) in states[1:-1]:  # prefixes with a next block
        q, M = 3**D, 1 << N
        n = n_min_plain(D, N, c)
        x_min = (q * n + c) // M
        check((q * n + c) % M == 0, f"{tag} j={j}: n_min not in cylinder")
        check(1 <= n <= M, f"{tag} j={j}: n_min range")
        d = d_next
        n_plus = n_min_aug(D, N, c, d)
        G_num = q * n_plus + c + M
        check(G_num % (M << d) == 0, f"{tag} j={j}: unified display divisibility")
        G = G_num // (M << d)
        rho = Fraction(q, M)  # 2^{rho_j} exactly
        Z = Fraction(G) / rho
        Gamma = Fraction(c, q)
        Phi = n + Gamma
        eps = Fraction(M, q)  # 2^{-rho_j}

        # (D1)
        diff = n_plus - n
        check(diff % M == 0, f"{tag} j={j}: D1 divisibility")
        t = diff // M
        check(0 <= t < (1 << d), f"{tag} j={j}: D1 range t={t}")
        # (D2)
        t2 = (-(x_min + 1) * pow(q, -1, 1 << d)) % (1 << d)
        check(t == t2, f"{tag} j={j}: D2 formula t={t} vs {t2}")
        # (D3), exact rationals
        check((1 << d) * Z == Phi + t * M + eps, f"{tag} j={j}: D3 identity")
        # (D4)
        check((t == 0) == ((x_min + 1) % (1 << d) == 0), f"{tag} j={j}: D4")
        # (D5)
        check(Phi + eps <= (1 << d) * Z <= Phi + ((1 << d) - 1) * M + eps,
              f"{tag} j={j}: D5 sandwich")
        check(((1 << d) * Z == Phi + eps) == (t == 0), f"{tag} j={j}: D5 left equality")
        # A1 wrap margin (fence: n_min + Gamma <= 2^N, equality never wraps)
        ratio = (n + Gamma) / M
        check(ratio <= 1, f"{tag} j={j}: A1 wrap (Phi > 2^N)")
        if ratio > stats["a1_max"][0]:
            stats["a1_max"] = (ratio, tag, j)

        # nesting inequalities DICT-RATE leans on, and N1's exact split:
        # n_min(j+1) - n_min^+(j) = 2^{N_j + d_{j+1}} s_j with 0 <= s_j < 2^{g_{j+1}}
        if prev_naug is not None:
            check(n >= prev_naug, f"{tag} j={j}: nesting n_min(j+1) >= n_min^+(j)")
            pM, pd, pg = prev_geom
            gap = n - prev_naug
            check(gap % (pM << pd) == 0, f"{tag} j={j}: N1 split divisibility")
            s = gap // (pM << pd)
            check(0 <= s < (1 << pg), f"{tag} j={j}: N1 split range s={s}")
        if prev_nmin is not None:
            check(n >= prev_nmin, f"{tag} j={j}: ladder monotone")
        prev_nmin, prev_naug = n, n_plus
        prev_geom = (M, d, blocks[j][1])

        # orbit simulation: congruence minima realize their definitions
        if simulate_orbits:
            par, _ = orbit_parities(n, N)
            check(par == pw[:N], f"{tag} j={j}: n_min orbit parity mismatch")
            par2, _ = orbit_parities(n_plus, N + d)
            check(par2 == pw[:N] + [1] * d,
                  f"{tag} j={j}: n_min^+ orbit prefix+odd-run mismatch")
        # brute minimality at small N (verifies single-class independently);
        # budgeted so the sweep stays tractable
        if N <= brute_max_N and stats["brute_done"] < 1500:
            stats["brute_done"] += 1
            target = pw[:N]
            found = None
            for cand in range(1, (1 << N) + 1, 2):
                if orbit_parities(cand, N)[0] == target:
                    found = cand
                    break
            check(found == n, f"{tag} j={j}: brute n_min {found} != {n}")
            if N + d <= brute_max_N:
                target2 = pw[:N] + [1] * d
                found2 = None
                for cand in range(1, (1 << (N + d)) + 1, 2):
                    if orbit_parities(cand, N + d)[0] == target2:
                        found2 = cand
                        break
                check(found2 == n_plus,
                      f"{tag} j={j}: brute n_min^+ {found2} != {n_plus}")

        # stats for the edge-case record
        stats["t_hist"][t] = stats["t_hist"].get(t, 0) + 1
        stats["d_hist"][d] = stats["d_hist"].get(d, 0) + 1
        if t == (1 << d) - 1:
            stats["t_max_hits"] += 1
        if t == 0:
            stats["coincidences"] += 1
        if d == 1:
            check(t in (0, 1), f"{tag} j={j}: E6 d=1 t range")
        stats["prefixes"] += 1


# --------------------------------------------------------------- word familes
def separator_word(code):
    """CA/CB separator member: C X_{u_0} C X_{u_1} ...  A=(2,1) B=(3,1) C=(4,2)."""
    out = []
    for b in code:
        out.append((4, 2))
        out.append((3, 1) if b else (2, 1))
    return out


def band_word(c_param, nblocks):
    """A c-logarithmic greedy band word: g_j = 1, D_j tracks
    (j + c log2(j+2))/(log2 3 - 1) so rho_j ~ c log2(j+2). Depths clamp to
    {1, 2} eventually; NT with convergent ledger for c > 1."""
    import math
    lg3 = math.log2(3)
    f = lambda j: (j + c_param * math.log2(j + 2)) / (lg3 - 1)
    blocks = []
    prev = math.ceil(f(0))
    for j in range(1, nblocks + 1):
        cur = math.ceil(f(j))
        d = max(1, cur - prev)
        prev = cur
        blocks.append((d, 1))
    return blocks


def main():
    stats = {"t_hist": {}, "d_hist": {}, "t_max_hits": 0, "coincidences": 0,
             "prefixes": 0, "a1_max": (Fraction(0), "", -1), "brute_done": 0}

    # --- sweep 1: all block words, d in 1..4, g in 1..2, up to 5 blocks ---
    alphabet = [(d, g) for d in (1, 2, 3, 4) for g in (1, 2)]
    n_words = 0
    for L in (1, 2, 3, 4, 5):
        for blocks in product(alphabet, repeat=L):
            dict_check_word(list(blocks), f"all{L}", stats,
                            simulate_orbits=True, brute_max_N=12)
            n_words += 1
    print(f"[sweep all-words] words={n_words} (incl. non-NT: E5 word-generic)")

    # --- sweep 2: separator codes, horizon 6 macros, full tree + deep dive ---
    for m in (1, 2, 3, 4, 5, 6):
        for bits in product((0, 1), repeat=m):
            dict_check_word(separator_word(bits), f"sep{m}", stats,
                            simulate_orbits=True, brute_max_N=12)
    # deep single words at 40 macros (E1: d = 4 = alphabet ceiling throughout)
    for name, code in (("all0", (0,) * 40), ("all1", (1,) * 40),
                       ("tm", tuple(bin(i).count("1") & 1 for i in range(40)))):
        dict_check_word(separator_word(code), f"sepdeep-{name}", stats,
                        simulate_orbits=True, brute_max_N=0)
    print(f"[sweep separator] full tree to 6 macros + 3 deep words at 40 macros")

    # --- sweep 3: band words c = 2 and c = 3/2, 60 blocks ---
    dict_check_word(band_word(2.0, 60), "band-c2", stats,
                    simulate_orbits=True, brute_max_N=0)
    dict_check_word(band_word(1.5, 60), "band-c1.5", stats,
                    simulate_orbits=True, brute_max_N=0)
    print("[sweep band] c=2 and c=1.5 greedy band words, 60 blocks each")

    # --- E2/E1 reporting ---
    dmax = max(stats["d_hist"])
    print(f"[E1] max depth attained d={dmax}; blocks at ceiling:"
          f" {stats['d_hist'][dmax]}")
    print(f"[E2] t=0 coincidences: {stats['coincidences']}/{stats['prefixes']};"
          f" t at max 2^d-1: {stats['t_max_hits']} (D5 equalities verified)")
    check(stats["t_max_hits"] > 0, "E2: max-shift t=2^d-1 never inhabited")
    check(stats["coincidences"] > 0, "E2: coincidence t=0 never inhabited")
    r, tg, jj = stats["a1_max"]
    print(f"[E4] A1 wrap margin: max (n_min+Gamma)/2^N = {float(r):.6f}"
          f" at {tg} j={jj}; no wrap anywhere")

    # --- E3: n_min-unchanged runs on the FULL code tree to 18 macros -------
    # probe-record replication: "no branch kept n_min unchanged for more than
    # four letter extensions" (letter = block).  DFS with incremental state.
    sys.setrecursionlimit(10000)
    max_run = 0

    def dfs(D, N, c, n_prev, run, macros_left):
        nonlocal max_run
        for first, second in (((4, 2), (2, 1)), ((4, 2), (3, 1))):
            DD, NN, cc, nn, rr = D, N, c, n_prev, run
            dead = False
            for (d, g) in (first, second):
                cc = 3**d * cc + 2**NN * (3**d - 2**d)
                DD += d
                NN += d + g
                n_now = n_min_plain(DD, NN, cc)
                rr = rr + 1 if n_now == nn else 0
                if rr > max_run:
                    max_run = rr
                nn = n_now
            if macros_left > 1:
                dfs(DD, NN, cc, nn, rr, macros_left - 1)

    dfs(0, 0, 0, None, 0, 18)
    print(f"[E3] full CA/CB code tree to 18 macros: max n_min-unchanged run ="
          f" {max_run} block extensions")
    check(max_run <= 4, f"E3: probe-record bound violated: run {max_run} > 4")

    # --- RATE c-range: exact-arithmetic confirmation --------------------
    # c=1 divergence: each dyadic block sum_{2^k <= j < 2^{k+1}} 1/(j+2) >=
    # 2^k/(2^{k+1}+2) >= 1/3 exactly (k >= 1) -- unbounded partial sums.
    for k in range(1, 15):
        block = sum(Fraction(1, j + 2) for j in range(1 << k, 1 << (k + 1)))
        check(block >= Fraction(1, 3), f"c-range: dyadic block k={k} below 1/3")
    # c=2 convergence: (j+2)^{-2} < 1/((j+1)(j+2)) telescopes to 1/2 exactly.
    for j in range(1, 2000):
        check(Fraction(1, (j + 2) ** 2)
              < Fraction(1, j + 1) - Fraction(1, j + 2 - 1 + 1),
              f"c-range: telescope majorant fails at j={j}")
    tail = sum(Fraction(1, (j + 2) ** 2) for j in range(1, 2000))
    check(tail < Fraction(1, 2), "c-range: c=2 partial exceeds telescoped 1/2")
    print(f"[c-range] c=1 dyadic blocks >= 1/3 (14 blocks, exact);"
          f" c=2 sum < 1/2 by exact telescoping majorant"
          f" (partial {float(tail):.6f})")

    # --- mutation teeth: each mutated law must fail somewhere -----------
    m_fail = {"M1": 0, "M2": 0, "M3": 0, "M4": 0}
    for bits in product((0, 1), repeat=4):
        blocks = separator_word(bits)
        states = word_state(blocks)
        for (j, d_next, D, N, c) in states[1:-1]:
            q, M, d = 3**D, 1 << N, d_next
            n = n_min_plain(D, N, c)
            x_min = (q * n + c) // M
            n_plus = n_min_aug(D, N, c, d)
            t = (n_plus - n) // M
            # M1: drop the +M term from the augmented congruence
            Md = 1 << (N + d)
            n_m1 = (-c * pow(q, -1, Md)) % Md or Md
            if n_m1 != n_plus:
                m_fail["M1"] += 1
            # M2: wrong sign in D2
            t_m2 = ((x_min + 1) * pow(q, -1, 1 << d)) % (1 << d)
            if t_m2 != t:
                m_fail["M2"] += 1
            # M3: halved window modulus in D2
            t_m3 = (-(x_min + 1) * pow(q, -1, 1 << max(1, d - 1))) % (1 << max(1, d - 1))
            if t_m3 != t:
                m_fail["M3"] += 1
            # M4: D3 with bare n_min instead of Phi
            G = (q * n_plus + c + M) // (M << d)
            Z = Fraction(G * M, q)
            if (1 << d) * Z != Fraction(n) + t * M + Fraction(M, q):
                m_fail["M4"] += 1
    for k, v in m_fail.items():
        check(v > 0, f"mutation {k} never rejected")
    print(f"[teeth] mutation rejections: {m_fail}")

    print(f"checks={CHECKS} fails={len(FAILS)}")
    if FAILS:
        print("FIRST FAILS:", FAILS[:10])
        sys.exit(1)
    print("PASS rv_dict: independent DICT implementation from statements"
          " alone — identities, orbit realizations, brute minimality,"
          " edge cases E1-E6, probe-record E3 replication, c-range, teeth.")


if __name__ == "__main__":
    main()
