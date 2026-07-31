#!/usr/bin/env python3
"""Theorem P: the periodic-word t-criterion, with an exact
certificate sweep over ALL periodic NT block words of per-period clock
N <= N_MAX.

THEOREM P (candidate proof; machine leg here).  Let w be a periodic block
word with period P blocks and per-period totals (D, N), NT (3^D > 2^N).
Its unique 2-adic seed is the fixed point xi = c_P / (2^N - 3^D) < 0 of the
period's affine map n -> (3^D n + c_P)/2^N; n_min(j) is the representative
of xi mod 2^{N_j} in [1, 2^{N_j}]; by the seed-window dictionary (N1,
verified at value level below), t_j is the integer coded by xi's 2-adic
digits in the odd-run window [N_j, N_j + d_{j+1}), which is exactly the
parity-1 run of block j+1.  Write xi = -a/m' in lowest terms (m' odd),
p = ord_{m'}(2) (the eventual digit period), g = gcd(N, p), and
W c Z/N = the parity-1 positions of one period.  Then:

  (i)  m' = 1 (negative-integer seed): digits are eventually all 1, so
       t_j != 0 for ALL large j.
  (ii) coverage: if W mod g = Z/g then every residue class mod p meets the
       window positions at infinitely many j; the digit period of a
       non-integer (or negative) seed contains a 1; hence t_j != 0
       infinitely often.
  (iii) in general t_j != 0 i.o.  <=>  some 1-digit of the eventual digit
       period sits in a class congruent (mod g) to a member of W.  Finite,
       exact, decidable per word.

Consequence: t_j != 0 i.o. gives n_min(j+1) >= n_min(j) + 2^{N_j}
infinitely often (nesting, verified in rv_dict.py), hence n_min -> infinity
-- for periodic words that much was already known by rationality; the new
content is that the t-MECHANISM (the N6 lead's criterion) is decidable and
certified on the periodic class, or refuted by a found counterexample.

Sweep verdict semantics: any word classified NONE (no 1-digit in any window
class) is an exact COUNTEREXAMPLE to the N6 lead as stated -- printed loud
and re-verified by a direct t-walk.  No NONE across the sweep = per-word
proofs of t_j != 0 i.o. for every swept word (modulo recorded SKIPs).

Exact integer arithmetic; stdlib only; exit 0 = green.
"""

import math
import sys
from itertools import product

CHECKS = 0
FAILS = []
ORD_CAP = 30_000_000  # cap on ord_{m'}(2); larger words recorded as SKIP


def check(cond, label):
    global CHECKS
    CHECKS += 1
    if not cond:
        FAILS.append(label)
        print("FAIL:", label)


def blocks_of_parity(bits):
    """Parse a parity string (starts 1, ends 0) into blocks (d, g)."""
    blocks = []
    i = 0
    n = len(bits)
    while i < n:
        d = 0
        while i < n and bits[i] == 1:
            d += 1
            i += 1
        g = 0
        while i < n and bits[i] == 0:
            g += 1
            i += 1
        blocks.append((d, g))
    return blocks


def period_data(blocks):
    """(D, N, c_P) for one period, deposit recursion per L647."""
    D = N = 0
    c = 0
    for d, g in blocks:
        c = 3**d * c + 2**N * (3**d - 2**d)
        D += d
        N += d + g
    return D, N, c


def unrolled_states(blocks, reps):
    """States (j, d_next, D_j, N_j, c_j) for the word repeated reps times."""
    seq = blocks * reps
    D = N = 0
    c = 0
    out = []
    for j in range(len(seq)):
        out.append((j, seq[j][0], D, N, c))
        d, g = seq[j]
        c = 3**d * c + 2**N * (3**d - 2**d)
        D += d
        N += d + g
    return out, seq


def n_min_plain(D, N, c):
    M = 1 << N
    n = (-c * pow(3**D, -1, M)) % M
    return n if n else M


def n_min_aug(D, N, c, d):
    Md = 1 << (N + d)
    n = (-(c + (1 << N)) * pow(3**D, -1, Md)) % Md
    return n if n else Md


def _factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def _carmichael(m):
    lam = 1
    for q, e in _factorize(m).items():
        if q == 2:
            lq = 1 if e == 1 else (2 if e == 2 else 2 ** (e - 2))
        else:
            lq = q ** (e - 1) * (q - 1)
        lam = lam * lq // math.gcd(lam, lq)
    return lam


def mult_order_2(m, cap):
    """Exact ord_m(2) (m odd) by factoring lambda(m) and reducing; None only
    if the resulting order exceeds cap (kept as a scan-size safety)."""
    lam = _carmichael(m)
    order = lam
    for q in _factorize(lam):
        while order % q == 0 and pow(2, order // q, m) == 1:
            order //= q
    assert pow(2, order, m) == 1
    return order if order <= cap else None


def seed_digits(a, m_red, L):
    """First L 2-adic digits of xi = -a/m_red (m_red odd), as an int X with
    X = xi mod 2^L (bit i of X = digit i)."""
    return ((-a) * pow(m_red, -1, 1 << L)) % (1 << L)


def classify_word(blocks, validate_budget):
    """Return (class, detail) for one periodic NT word; run validations."""
    P = len(blocks)
    D, N, cP = period_data(blocks)
    m0 = 3**D - (1 << N)
    assert m0 > 0  # NT filter upstream
    g0 = math.gcd(cP, m0)
    a, m_red = cP // g0, m0 // g0

    # --- seed identification check (every word): n_min(j) == xi mod 2^{N_j}
    states, seq = unrolled_states(blocks, 3)
    for (j, d_next, Dj, Nj, cj) in states[1:]:
        n = n_min_plain(Dj, Nj, cj)
        xi_mod = seed_digits(a, m_red, Nj)
        xi_rep = xi_mod if xi_mod else (1 << Nj)
        check(n == xi_rep, f"seed-id {blocks} j={j}")

    # windows = parity-1 positions of one period
    W = []
    pos = 0
    for d, g in blocks:
        W.extend(range(pos, pos + d))
        pos += d + g
    assert pos == N

    if m_red == 1:
        return "INT", {"D": D, "N": N}

    p = mult_order_2(m_red, ORD_CAP)
    if p is None:
        return "SKIP", {"D": D, "N": N, "m_red": m_red}

    g = math.gcd(N, p)
    Wg = {w % g for w in W}
    covered = len(Wg) == g

    # digit pattern past the pre-period, with verified periodicity.
    # Bits handled as a little-endian string (one conversion per word) so
    # scans are O(L), never per-bit bigint shifts.
    q0 = a // m_red
    i0 = q0.bit_length() + 4
    L = i0 + 3 * p + 8
    X = seed_digits(a, m_red, L)
    s = bin(X)[2:][::-1]
    s += "0" * (L - len(s))
    tries = 0
    while s[i0:i0 + p] != s[i0 + p:i0 + 2 * p]:
        i0 += p
        tries += 1
        if i0 + 2 * p + 8 > L:
            L = i0 + 3 * p + 8
            X = seed_digits(a, m_red, L)
            s = bin(X)[2:][::-1]
            s += "0" * (L - len(s))
        check(tries < 50, f"periodicity never stabilized {blocks}")
        if tries >= 50:
            return "SKIP", {"D": D, "N": N, "m_red": m_red, "why": "preperiod"}
    ones_in_window = [i for i in range(i0, i0 + p)
                      if s[i] == "1" and (i % g) in Wg]
    pattern_has_one = "1" in s[i0:i0 + p]
    check(pattern_has_one, f"non-integer seed with all-zero pattern {blocks}")

    if covered:
        cls = "COVERED"
        check(bool(ones_in_window), f"coverage but no window 1-digit {blocks}")
    elif ones_in_window:
        cls = "DIGIT"
    else:
        cls = "NONE"  # exact counterexample to the N6 lead

    detail = {"D": D, "N": N, "m_red": m_red, "p": p, "g": g,
              "witness": ones_in_window[0] if ones_in_window else None}

    # --- validation: direct t-walk vs digit prediction (value level), on
    # words with small joint period, on every NONE, and within budget
    lcm = N * p // g
    walk_blocks = P + 2 * (lcm // N) * P
    if cls == "NONE" or (walk_blocks <= 260 and validate_budget[0] > 0):
        validate_budget[0] -= 1
        reps = (walk_blocks // P) + 2
        st2, seq2 = unrolled_states(blocks, reps)
        for (j, d_next, Dj, Nj, cj) in st2[1:-1]:
            n = n_min_plain(Dj, Nj, cj)
            n_plus = n_min_aug(Dj, Nj, cj, d_next)
            t_cong = (n_plus - n) >> Nj
            # digit prediction: xi's digits in [Nj, Nj + d_next)
            Xw = seed_digits(a, m_red, Nj + d_next)
            t_dig = (Xw >> Nj) & ((1 << d_next) - 1)
            check(t_cong == t_dig,
                  f"N1 value-level {blocks} j={j}: cong {t_cong} != dig {t_dig}")
        detail["walk_blocks"] = len(st2) - 1
    return cls, detail


def main():
    counts = {"INT": 0, "COVERED": 0, "DIGIT": 0, "NONE": 0, "SKIP": 0}
    skips = []
    nones = []
    validate_budget = [400]  # value-level t-walk validations across the sweep
    n_words = 0
    N_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14

    for N in range(2, N_MAX + 1):
        for mid in product((0, 1), repeat=N - 2):
            bits = (1,) + mid + (0,)
            blocks = blocks_of_parity(list(bits))
            D = sum(d for d, _ in blocks)
            if 3**D <= (1 << N):  # NT filter: per-period rho increment > 0
                continue
            n_words += 1
            cls, detail = classify_word(blocks, validate_budget)
            counts[cls] += 1
            if cls == "SKIP":
                skips.append((blocks, detail))
            if cls == "NONE":
                nones.append((blocks, detail))
                print("!!! COUNTEREXAMPLE CANDIDATE (t_j = 0 eventually):",
                      blocks, detail)

    print(f"[sweep] periodic NT words with per-period clock N <= {N_MAX}:"
          f" {n_words}")
    print(f"[classes] {counts}")
    print(f"[validation] value-level t-walks performed:"
          f" {400 - validate_budget[0]}")
    if skips:
        print(f"[skips] {len(skips)} words over ORD_CAP={ORD_CAP}:")
        for b, d in skips[:10]:
            print("   ", b, "m_red =", d["m_red"])
    if nones:
        print(f"[NONE] {len(nones)} exact counterexamples to the N6 lead on"
              " the periodic class — the lead is REFUTED as stated.")
    else:
        print("[NONE] none — every non-skipped periodic NT word at this"
              " horizon carries an exact certificate that t_j != 0 i.o.")

    # --- cross-record check: (CA)^infinity against the recorded N9 -------
    ca = [(4, 2), (2, 1)]
    D, N, cP = period_data(ca)
    check((D, N, cP) == (6, 9, 905), "CA period data")
    m0 = 3**D - (1 << N)
    check(m0 == 217, "CA denominator")
    p = mult_order_2(217, 10**6)
    check(p == 15, "CA ord_217(2) = 15")
    check(math.gcd(9, 15) == 3, "CA g = 3")
    # tail t-pattern over one joint period (10 blocks), from congruences
    st, seq = unrolled_states(ca, 20)
    ts = []
    for (j, d_next, Dj, Nj, cj) in st[1:-1]:
        n = n_min_plain(Dj, Nj, cj)
        n_plus = n_min_aug(Dj, Nj, cj, d_next)
        ts.append((n_plus - n) >> Nj)
    tail = ts[-10:]
    check(ts[-20:-10] == tail, "CA tail t-period 10")
    check(0 not in tail, "CA tail must contain no zero (N9)")
    n9 = [3, 3, 10, 3, 10, 2, 9, 2, 7, 1]
    check(any(tail[k:] + tail[:k] == n9 for k in range(10)),
          "CA tail must be a rotation of the recorded N9 period")
    print(f"[CA cross-record] tail t-period 10, no zero; one period = {tail}"
          f" (rotation of N9's [3, 3, 10, 3, 10, 2, 9, 2, 7, 1])")

    # --- mutation teeth ---------------------------------------------------
    # On a DIGIT/COVERED validation word, each mutated prediction must break.
    word = [(2, 1), (1, 2)]  # 110 100 -> D=3, N=6: 27 > 64? no -- pick NT
    word = [(3, 1), (2, 1)]  # D=5, N=7: 243 > 128 NT
    D, N, cP = period_data(word)
    check(3**D > (1 << N), "teeth word NT")
    m0 = 3**D - (1 << N)
    g0 = math.gcd(cP, m0)
    a, m_red = cP // g0, m0 // g0
    st, seq = unrolled_states(word, 30)
    m_bad = {"shift+1": 0, "gap-window": 0, "sign-flip": 0}
    for (j, d_next, Dj, Nj, cj) in st[1:-1]:
        n = n_min_plain(Dj, Nj, cj)
        n_plus = n_min_aug(Dj, Nj, cj, d_next)
        t_cong = (n_plus - n) >> Nj
        Xw = seed_digits(a, m_red, Nj + d_next + 2)
        t_true = (Xw >> Nj) & ((1 << d_next) - 1)
        check(t_cong == t_true, f"teeth base j={j}")
        t_s1 = (Xw >> (Nj + 1)) & ((1 << d_next) - 1)
        if t_s1 != t_cong:
            m_bad["shift+1"] += 1
        g_next = seq[j][1]
        Xg = seed_digits(a, m_red, Nj + d_next + g_next + 2)
        t_gap = (Xg >> (Nj + d_next)) & ((1 << g_next) - 1)
        if t_gap != t_cong:
            m_bad["gap-window"] += 1
        Xf = ((a) * pow(m_red, -1, 1 << (Nj + d_next))) % (1 << (Nj + d_next))
        t_f = (Xf >> Nj) & ((1 << d_next) - 1)
        if t_f != t_cong:
            m_bad["sign-flip"] += 1
    for k, v in m_bad.items():
        check(v > 0, f"mutation {k} never rejected")
    print(f"[teeth] mutation rejections: {m_bad}")

    print(f"checks={CHECKS} fails={len(FAILS)}")
    if FAILS:
        print("FIRST FAILS:", FAILS[:10])
        sys.exit(1)
    print("PASS rv_periodic_t: Theorem P machine leg — seed identification,"
          " N1 value-level walks, exact certificate sweep, CA cross-record,"
          " teeth.")


if __name__ == "__main__":
    main()
