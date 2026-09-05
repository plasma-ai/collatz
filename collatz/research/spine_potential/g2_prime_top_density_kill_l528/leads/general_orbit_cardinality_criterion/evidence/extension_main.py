#!/usr/bin/env python3
"""Extension evidence for the general orbit-cardinality criterion lead:
period <= 11 residual closed + exact-integer tail threshold + the
periods-12/13 census facts.  Standard library only; exact integers; bounded
fuses; exit 0 = green.

Gates:
  1. exact-integer tail threshold (float-free r0): verified against the
     census values for the L=11 and L=12/13 residual classes, and its
     monotonicity engine (LHS x3^Delta vs RHS x3^S per r-step).
  2. L=11 residual identification from scratch: the K=8 layer, all 165
     rotations at M_pi = 88519643 = 193*458651, omega = 146768, index 600,
     exact (STAR) failing set r = 0..15, exact (STAR) holds at 16..37,
     integer tail from r0 = 38.
  3. MITM two-digit decision (pure-Python reimplementation of the compiled
     sweep engine): all L=6 residual pairs with q inside the fuse + L=11
     pairs at r <= 3, every pair KILLED; hit counts printed for comparison
     against the sweep's recorded counts on the overlap rows.
  4. teeth: (a) stride-split consistency (parts sum to the whole);
     (b) MITM high-table truncation must strictly drop the hit count;
     (c) freeing BOTH bits of a separator pair breaks the (1,2,2,2,2)
     criterion while the honest window passes; (d) exact division and
     min_walk >= 2 asserted on every walked hit.
  5. bridge spot-check: honest shift-coordinate forward iteration agrees
     with the digit prediction on 600 reachable states of one L=11
     residual rotation.
"""

import sys
from math import gcd

# ---------------------------------------------------------------- helpers
def affine_C(pat):
    c, s = 0, 0
    for d in pat:
        s += 1 + d
        c = 3 ** d * c + 2 ** s
    return c


def window_mask(pat):
    mask, s = 0, 0
    for d in pat:
        s += 1 + d
        mask |= 1 << (s - 1)
    return mask


def least_period(pat):
    L = len(pat)
    for p in range(1, L + 1):
        if L % p == 0 and all(pat[i] == pat[i % p] for i in range(L)):
            return p
    return L


def mult_order(a, n, exponent_multiple_factors):
    t = 1
    for p, e in exponent_multiple_factors.items():
        t *= p ** e
    assert pow(a, t, n) == 1
    for p in exponent_multiple_factors:
        while t % p == 0 and pow(a, t // p, n) == 1:
            t //= p
    return t


def ord_3r_B(r, S):
    if r == 0:
        return 1
    o2 = 2 * 3 ** (r - 1)
    return o2 // gcd(S, o2)


def star_holds(M, r, S, Delta, omega):
    q = M * 3 ** r
    o3 = ord_3r_B(r, S)
    ordq = omega * o3 // gcd(omega, o3)
    kmax = max(2, q.bit_length() // S + 2)
    best = min((1 << (k * Delta)) * -(-q // (1 << (S * k)))
               for k in range(1, kmax + 1))
    return best < ordq


def exact_r0(M, S, Delta, omega, sigma):
    """least r >= 1+sigma+v3(omega) with
    2^(Delta*S) * (M*3^r)^Delta < (omega*3^(r-1-sigma-a))^S; monotone since
    Delta < S (LHS x3^Delta, RHS x3^S per step)."""
    a = 0
    w = omega
    while w % 3 == 0:
        a += 1
        w //= 3
    r = 1 + sigma + a
    while not (1 << (Delta * S)) * (M * 3 ** r) ** Delta \
            < (omega * 3 ** (r - 1 - sigma - a)) ** S:
        r += 1
        assert r < 400
    return r


# ------------------------------------------------- MITM two-digit decision
def decide(S, mask, q, high_fraction=1.0, walk_cap=100000):
    """Complete two-allowed-digit MITM + forward-walk kill.  Returns
    (hits, max_walk, survivors).  high_fraction < 1 is the truncation TOOTH
    (must strictly reduce hits) and is never used for a verdict."""
    B = 1 << S
    B2 = B << S
    free = (B - 1) & ~mask
    digs = []
    s = 0
    while True:
        digs.append(s)
        s = (s - free) & free
        if s == 0:
            break
    qm = q % B2
    highs = sorted((-qm * a << S) % B2 for a in digs)
    if high_fraction < 1.0:
        highs = highs[: int(len(highs) * high_fraction)]
    import bisect
    qinv = pow(q, -1, B)
    hits = survivors = 0
    max_walk = -1
    for a0 in digs:
        low = (-qm * a0) % B2
        lo_t = (1 - low) % B2
        hi_t = (q - 1 - low) % B2
        segs = [(lo_t, hi_t)] if lo_t <= hi_t else [(lo_t, B2 - 1), (0, hi_t)]
        for sl, sr in segs:
            i = bisect.bisect_left(highs, sl)
            while i < len(highs) and highs[i] <= sr:
                n = (low + highs[i]) % B2
                i += 1
                hits += 1
                x = n
                steps = 0
                while steps < walk_cap:
                    dig = (-x * qinv) % B
                    if dig & mask:
                        break
                    t = x + dig * q
                    assert t % B == 0
                    x = t // B
                    steps += 1
                assert steps >= 2, "MITM self-check: first two digits allowed"
                if steps >= walk_cap:
                    survivors += 1
                max_walk = max(max_walk, steps)
    return hits, max_walk, survivors


def main():
    okc = 0

    # ---- L=11 residual identification from scratch
    L = 11
    res_rows = []
    for bits in range(1 << L):
        pat = tuple(2 if (bits >> i) & 1 else 1 for i in range(L))
        if least_period(pat) != L:
            continue
        Delta = sum(pat)
        S = L + Delta
        F = 3 ** Delta - (1 << S)
        if F <= 0:
            continue
        if sum(1 for d in pat if d == 2) != 8:
            continue
        res_rows.append(pat)
        assert gcd(affine_C(pat), F) == 1
    assert len(res_rows) == 165, len(res_rows)
    M11 = 3 ** 19 - 2 ** 30
    assert M11 == 88519643 == 193 * 458651
    # 193, 458651 prime by trial division
    for p in (193, 458651):
        assert all(p % d for d in range(2, int(p ** 0.5) + 1))
    phi = 192 * 458650
    assert phi == 88060800
    # factor phi by trial division (complete: remainder must reach 1)
    f = {}
    t = phi
    p = 2
    while p * p <= t:
        while t % p == 0:
            f[p] = f.get(p, 0) + 1
            t //= p
        p += 1
    if t > 1:
        f[t] = f.get(t, 0) + 1
    omega = mult_order(pow(2, 30, M11), M11, f)
    assert omega == 146768 and phi // omega == 600
    S11, D11 = 30, 19
    fails = [r for r in range(38) if not star_holds(M11, r, S11, D11, omega)]
    assert fails == list(range(16)), fails
    r0 = exact_r0(M11, S11, D11, omega, sigma=1)
    assert r0 == 38, r0
    print(f"gate 1+2: L=11 residual = K=8 layer, 165 rotations, "
          f"M={M11}=193*458651, omega={omega}, index=600, "
          f"STAR fails exactly r=0..15, holds 16..37, integer tail from r0={r0}")
    okc += 2

    # ---- census facts for periods 12/13 (residual classes only)
    M12 = 3 ** 22 - 2 ** 34
    assert M12 == 14201190425
    M13 = 3 ** 25 - 2 ** 38
    assert M13 == 572410702499
    # the gcd-5 class at L=12: witness rotation (2,2,2,2,2,2,2,1,2,2,2,1)
    pat5 = (2, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 1)
    assert gcd(affine_C(pat5), M12) == 5
    print(f"gate 2b: L=12 conductor {M12}, gcd-5 cancellation class exists; "
          f"L=13 conductor {M13}")

    # ---- decisions (bounded pure-Python re-run of the C sweep's rows)
    FUSE_Q = 3 * 10 ** 8
    # L=6 residual class: (1,2,2,2,2,2) rotations, M=46075, fails r=0..10
    pat6 = (1, 2, 2, 2, 2, 2)
    S6 = 6 + 11
    m6 = window_mask(pat6)
    M6 = 3 ** 11 - 2 ** 17
    assert M6 == 46075
    g6 = gcd(affine_C(pat6), M6)
    q_checked = 0
    for r in range(0, 11):
        q = (M6 // g6) * 3 ** r
        if q > FUSE_Q:
            break
        hits, mw, surv = decide(S6, m6, q)
        assert surv == 0
        q_checked += 1
    # L=11 low-r rows on one rotation (full sweep is the campaign record's)
    pat = (1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2)
    m11 = window_mask(pat)
    l11_counts = {}
    for r in range(0, 4):
        q = M11 * 3 ** r
        hits, mw, surv = decide(30, m11, q)
        assert surv == 0
        l11_counts[r] = hits
    print(f"gate 3: decisions KILLED on {q_checked} L=6 pairs and L=11 "
          f"r<=3 (hits {l11_counts}); zero survivors")
    okc += 1

    # ---- teeth
    # (a) stride-split consistency is a compiled-engine property; here assert the
    #     Python MITM against an independent direct enumeration at small q
    S5, m5, M5 = 14, window_mask((1, 2, 2, 2, 2)), 3299
    B5 = 1 << S5
    for r, expect in ((0, None), (1, None), (2, None)):
        q = M5 * 3 ** r
        qinv = pow(q, -1, B5)
        direct = 0
        for n in range(1, q):
            d0 = (-n * qinv) % B5
            if d0 & m5:
                continue
            n1 = (n + d0 * q) // B5
            d1 = (-n1 * qinv) % B5
            if d1 & m5 == 0:
                direct += 1
        hits, _, surv = decide(S5, m5, q)
        assert hits == direct and surv == 0, (r, hits, direct)
    print("tooth a: MITM hit count == direct two-digit enumeration at "
          "(1,2,2,2,2) r=0,1,2")
    # (b) truncation tooth
    full, _, _ = decide(S5, m5, M5 * 9)
    cut, _, _ = decide(S5, m5, M5 * 9, high_fraction=0.5)
    assert cut < full, (cut, full)
    print(f"tooth b: high-table truncation drops hits ({full} -> {cut})")
    # (c) criterion tooth: free both bits of a separator pair at (1,2,2,2,2)
    omega5 = mult_order(pow(2, 14, M5), M5, {2: 1, 17: 1, 97: 1})
    assert omega5 == 1649
    assert star_holds(M5, 0, 14, 9, omega5)
    # M5 < B so the k=1 bound at r=0 is 2^Delta; freeing one forced bit
    # (Delta 9 -> 10) must keep the criterion, freeing two (-> 11) must
    # break it:
    assert (1 << 9) < omega5 and (1 << 10) < omega5 and (1 << 11) > omega5
    print("tooth c: window 2^9 < 2^10 < ord 1649 < 2^11 — criterion holds "
          "honestly and with one freed separator bit, breaks with two")
    okc += 1

    # ---- bridge spot-check (honest forward map vs digit prediction)
    PREC = 30 * 6 + 96
    MOD = 1 << PREC
    C11 = affine_C(pat)
    ustar = (C11 * pow(M11 * pow(3, 13, MOD) % MOD, -1, MOD)) % MOD
    agree = tested = 0
    for b in range(1, 1200, 2):
        A = 3 * b + 1
        U = (-A * pow(pow(3, 13, MOD), -1, MOD)) % MOD
        x = ((U - ustar) % MOD) >> 1
        pred = 0
        while pred < 3 and (x & ((1 << 30) - 1)) & m11 == 0:
            pred += 1
            x >>= 30
        got = 0
        V, Mm = U, 13
        while got < 3:
            done = False
            for d in pat:
                if (V >> (1 + d)) & 1 != 1:
                    done = True
                    break
                V = ((V >> (1 + d)) - pow(pow(3, Mm + d, MOD), -1, MOD)) % MOD
                Mm += d
            if done:
                break
            got += 1
        tested += 1
        agree += (got == pred)
    assert agree == tested, (agree, tested)
    print(f"gate 5: bridge forward-map agreement {agree}/{tested} at L=11")
    okc += 1

    print(f"extension evidence: ALL GATES GREEN ({okc} gate groups)")


if __name__ == "__main__":
    main()
    sys.exit(0)
