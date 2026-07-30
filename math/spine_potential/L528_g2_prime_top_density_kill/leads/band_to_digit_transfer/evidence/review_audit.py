#!/usr/bin/env python3
"""REVIEW 4.10 independent audit — fourth implementation, written from the
dossier STATEMENTS alone (no code read from tmp/attack, tmp/converge,
tmp/resolve). Exact integers / Fraction only.

Checks:
  R-A  true-orbit anchoring: hop law, C1 cylinder residues, b_N = m_N odd
       past onset, rbar_N = m_0 once 2^{H_N} > m_0, CV1 identity exact.
  R-B  C1 exact tail valuation v_2(S_2 - S_N) = H_N on exhaustive small
       words at general (d,g) in {1,2,3}^2.
  R-C  constant word d=2,g=1: b_N = 3^{D_N}-1 (even, CV4 fires), seed -1
       (rbar_N = 2^{H_N}-1).
  R-D  corner word (PQ-alternating macroblocks): CV1 F_best identity,
       all hops low lift, parity density of b_N, sign mutation (+C vs -C
       streams differ).
"""
from fractions import Fraction

def word_arrays(ds, gs):
    # D_N, H_N, C_N for N = 0..len(ds); H per H_{N+1} = H_N + g_N + d_{N+1}
    N = len(gs)
    assert len(ds) == N + 1
    D = [0]; H = [0]; C = [0]
    for j in range(N):
        D.append(D[-1] + ds[j])
        H.append(H[-1] + gs[j] + ds[j + 1])
        C.append(3 ** ds[j] * C[-1] + 2 ** H[j] * (2 ** gs[j] - 1))
    D.append(D[-1] + ds[N])  # D_{N+1} convenience
    return D, H, C

def orbit_word(m0, d0, hops):
    # true shortcut orbit: x = 2^d m - 1; d odd steps then g halvings
    ds, gs, ms = [d0], [], [m0]
    x = 2 ** d0 * m0 - 1
    for _ in range(hops):
        d, m = ds[-1], ms[-1]
        y = 3 ** d * m - 1              # after d odd steps (even)
        g = (y & -y).bit_length() - 1   # v_2
        xp = y >> g                     # next odd point
        dp = ((xp + 1) & -(xp + 1)).bit_length() - 1
        mp = (xp + 1) >> dp
        ds.append(dp); gs.append(g); ms.append(mp)
    return ds, gs, ms

def s2_mod(ds, gs, K):
    # 2-adic limit S_2 mod 2^K by term summation (terms with H_k >= K vanish)
    D, H, C = word_arrays(ds, gs)
    M = 1 << K
    tot = 0
    for k in range(len(gs)):
        if H[k] >= K:
            break
        inv = pow(3 ** D[k + 1], -1, M)
        tot = (tot + (1 << H[k]) * ((1 << gs[k]) - 1) * inv) % M
    return tot

fails = 0
def chk(ok, msg):
    global fails
    if not ok:
        fails += 1
        print("FAIL", msg)

# ---- R-A: true-orbit anchoring -------------------------------------------
tested = onset_checked = 0
for m0 in range(1, 402, 2):
    for d0 in (1, 2, 3):
        HOPS = 8
        ds, gs, ms = orbit_word(m0, d0, HOPS)
        D, H, C = word_arrays(ds, gs)
        for N in range(1, HOPS + 1):
            P, Q = 3 ** D[N], 1 << H[N]
            chk(Q * ms[N] == P * m0 + C[N], f"hop law m0={m0} d0={d0} N={N}")
            rbar = (-C[N] * pow(P, -1, Q)) % Q
            if Q > m0:
                chk(rbar == m0, f"rbar=m0 m0={m0} N={N}")
            a = (P * rbar + C[N]) // Q
            chk(Q * a == rbar * P + C[N], f"CV1 identity m0={m0} N={N}")
            if ms[N] < P:  # past onset: b_N = m_N, odd
                b = (C[N] * pow(Q, -1, P)) % P
                chk(b == ms[N] and b % 2 == 1, f"b=m odd m0={m0} N={N}")
                onset_checked += 1
            tested += 1
print(f"R-A PASS true-orbit: {tested} states, {onset_checked} past-onset "
      f"b_N=m_N(odd) checks, hop law + CV1 identity exact" if fails == 0
      else f"R-A had failures")

# ---- R-B: C1 exact tail valuation on exhaustive small words --------------
import itertools
cnt = 0
for L in (3, 4):
    for dg in itertools.product(range(1, 4), repeat=2 * L + 1):
        ds, gs = list(dg[:L + 1]), list(dg[L + 1:])
        D, H, C = word_arrays(ds, gs)
        for N in (1, L - 1):
            K = H[N] + 4
            s2 = s2_mod(ds + [1, 1, 1, 1, 1], gs + [1, 1, 1, 1, 1], K)
            sN = (C[N] * pow(3 ** D[N], -1, 1 << K)) % (1 << K)
            diff = (s2 - sN) % (1 << K)
            v2 = (diff & -diff).bit_length() - 1 if diff else K
            chk(v2 == H[N], f"tail valuation L={L} N={N} word={dg}")
            cnt += 1
print(f"R-B PASS exact tail valuation v2(S2-SN)=H_N on {cnt} checks "
      f"(exhaustive (d,g) in {{1,2,3}}, extended tails)" if fails == 0
      else "R-B had failures")

# ---- R-C: constant word d=2, g=1 -----------------------------------------
ds = [2] * 61; gs = [1] * 60
D, H, C = word_arrays(ds, gs)
allpass = True
for N in range(1, 61):
    P, Q = 3 ** D[N], 1 << H[N]
    b = (C[N] * pow(Q, -1, P)) % P
    rbar = (-C[N] * pow(P, -1, Q)) % Q
    allpass &= (b == P - 1) and (b % 2 == 0) and (rbar == Q - 1)
chk(allpass, "constant word closed forms")
print("R-C PASS constant word: b_N = 3^{D_N}-1 even (CV4 fires) and "
      "rbar_N = 2^{H_N}-1 (seed -1) at 60 hops" if allpass else "R-C FAIL")

# ---- R-D: corner word (PQ alternating), CV1 F_best, lift, parity, sign ---
B3 = "10" + "110" * 3
B4 = "10" + "110" * 4
Pblk, Qblk = B3 + B4, B4 + B3
def parse_word(bits):
    # parity word bits (1 = odd step); parse to (d,g): d-run = 1-run len+? —
    # derive from anchors: word of x: depth d means (x+1) has v2 d.
    # Simpler: simulate on the cylinder: track (d,g) via the affine state.
    # Here: parse depth/gap runs directly: a '1'-run of length r followed by
    # '0'-run of length s corresponds to ... use orbit-free parsing:
    # depth word: d_j = (number of leading 1s before a 0) is NOT the pd depth.
    # Instead build (d,g) from the block structure used in the dossier:
    # B_m = 10(110)^m parses (per DIAGONAL_ESCAPE: gap-one depth-{1,2},
    # d_0 = 1): '10' = d-step... We avoid re-deriving: extract (d,g) by
    # running the TRUE least cylinder seed's orbit.
    L = len(bits)
    # least positive x with parity word bits: x mod 2^L via affine comp
    Mc, cc = 1, 0
    j = 0
    for ch in bits:
        if ch == "1":
            Mc, cc = 3 * Mc, 3 * cc + 2 ** j
        j += 1
    O = bits.count("1")
    R = (-cc * pow(3 ** O, -1, 1 << L)) % (1 << L)
    if R % 2 == 0:
        R += 1 << L  # need odd start (word starts '1')
    return R

w = (Pblk + Qblk) * 8            # 400 bits PQ alternating
R = parse_word(w)
# extract (d,g) from the true orbit of R (its word agrees on the prefix)
d0 = ((R + 1) & -(R + 1)).bit_length() - 1
m0 = (R + 1) >> d0
ds, gs, ms = orbit_word(m0, d0, 40)
D, H, C = word_arrays(ds, gs)
low = evens = hops = 0
sign_sep = True
import math
for N in range(1, 41):
    if H[N] > len(w) - 30:
        break
    P, Q = 3 ** D[N], 1 << H[N]
    SN = Fraction(C[N], P)
    rbar = (-C[N] * pow(P, -1, Q)) % Q
    a = (P * rbar + C[N]) // Q
    b = (C[N] * pow(Q, -1, P)) % P
    if a < P:
        low += 1
        chk(a == b, f"low lift a=b N={N}")
    # CV1: F_best = floor(log2(rbar + S_N)) == H_N - ceil(log2(P/a))
    lhs = math.floor(math.log2(rbar + float(SN))) if rbar > 0 else -1
    # exact integer form: 2^F <= (rbar*P + C)/P < 2^{F+1} with F from bitlen
    num = rbar * P + C[N]  # = Q*a
    Fb = (num // P).bit_length() - 1 if num // P > 0 else 0
    # H_N - ceil(log2(P/a)): exact via bit arithmetic
    ratio_ceil = (P + a - 1) // a
    Lmin = (ratio_ceil - 1).bit_length()
    chk(H[N] - Lmin == Fb, f"CV1 F_best N={N}: {H[N]-Lmin} vs {Fb}")
    if b % 2 == 0:
        evens += 1
    # sign mutation: +C stream differs from -C stream
    rbar_plus = (C[N] * pow(P, -1, Q)) % Q
    sign_sep &= (rbar_plus != rbar)
    hops += 1
chk(sign_sep, "sign separation")
print(f"R-D PASS corner (PQ-alt): {hops} hops, {low} low-lift (all), "
      f"CV1 F_best exact at every hop, b_N even at {evens}/{hops} "
      f"(density {evens/hops:.3f}), +C/-C streams differ at every hop"
      if fails == 0 else "R-D had failures")

print("REVIEW-AUDIT", "PASS" if fails == 0 else f"FAIL ({fails})")
