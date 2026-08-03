#!/usr/bin/env python3
"""s1_census_orders.py -- ground truth for the periodic_conductor_order_import.

Enumerates every primitive supercritical depth pattern pi in {1,2}^L for
L = 1..LMAX, computes the exact class data (Delta, S, K, C_pi, G, M_pi),
groups patterns into reduced-conductor classes (Delta, S, M), and for every
class computes exactly:
  - factorization of M, phi(M), lambda(M)
  - omega = ord_M(2^S), index = phi(M)/omega, a = v_3(omega), sigma = v_3(S)
  - the <3>-decomposition: ord_M(3), index3 = phi/ord_M(3),
      identity check  index(2^S) = index3 * gcd(ord_M(3), Delta)
  - the <2>-decomposition: ord_M(2), index2, gcd(ord_M(2), S)
  - r_0(pi) per the carrier lead's Section 7 (exact integer arithmetic)
  - the exact failing-r set: {r in [0, r_0) : min_k 2^(k*Delta)*ceil(q/B^k)
      >= ord_q(2^S)}, q = M*3^r
  - r=0 margins: log2(count_min), log2(ord), the smooth-form demand
      Delta + (Delta/S)*log2(M), and index vs M^(1/3)

Exact integers everywhere a verdict is decided; floats only for display.
Usage: python3 s1_census_orders.py LMAX [OUTJSON]
"""
import sys, json, math
from math import gcd
from functools import lru_cache
from itertools import combinations
from sympy import factorint, isprime

LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 18
OUT = sys.argv[2] if len(sys.argv) > 2 else "s1_out.json"

LOG23 = math.log2(3)

# ---------------------------------------------------------------- pattern layer
def pattern_class_data(L):
    """Yield per-necklace data for primitive supercritical patterns of length L."""
    # K = number of 2s; supercritical iff 3^Delta > 2^S, Delta=L+K, S=2L+K
    for K in range(0, L + 1):
        D, S = L + K, 2 * L + K
        if 3 ** D <= 2 ** S:
            continue
        # enumerate patterns with K twos as position sets
        seen = set()
        for pos in combinations(range(L), K):
            pat = tuple(2 if i in set(pos) else 1 for i in range(L))
            if pat in seen:
                continue
            # rotations / primitivity
            rots = [pat[i:] + pat[:i] for i in range(L)]
            canon = min(rots)
            if canon in seen:
                for rp in rots:
                    seen.add(rp)
                continue
            per = L
            for p in range(1, L):
                if L % p == 0 and pat[:p] * (L // p) == pat:
                    per = p
                    break
            for rp in rots:
                seen.add(rp)
            if per != L:
                continue  # non-primitive
            yield K, D, S, canon, rots

def c_pi(pat):
    """Affine numerator: C0=0, C_{i+1} = 3^{d_i} C_i + 2^{s_{i+1}}, s = partial sums of e."""
    C, s = 0, 0
    for d in pat:
        s += 1 + d
        C = 3 ** d * C + 2 ** s
    return C

# ---------------------------------------------------------------- order machinery
FACT_CACHE = {}
def fact(n):
    if n not in FACT_CACHE:
        FACT_CACHE[n] = factorint(n)
    return FACT_CACHE[n]

def ord_prime_power(x, p, a):
    """multiplicative order of x mod p^a (x coprime to p)."""
    # order mod p first
    t = (p - 1)
    o = t
    for q in fact(t):
        while o % q == 0 and pow(x, o // q, p) == 1:
            o //= q
    # lift
    m = p
    for _ in range(a - 1):
        m *= p
        if pow(x, o, m) != 1:
            o *= p
    return o

def ord_mod(x, mfac):
    o = 1
    for p, a in mfac.items():
        pa = p ** a
        oo = ord_prime_power(x % pa, p, a)
        o = o * oo // gcd(o, oo)
    return o

def phi_of(mfac):
    r = 1
    for p, a in mfac.items():
        r *= (p - 1) * p ** (a - 1)
    return r

def lambda_of(mfac):
    r = 1
    for p, a in mfac.items():
        lam = (p - 1) * p ** (a - 1)
        if p == 2 and a >= 3:
            lam = 2 ** (a - 2)
        r = r * lam // gcd(r, lam)
    return r

def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

# ---------------------------------------------------------------- criterion
def count_min(q, D, S):
    """min over k>=1 of 2^(kD) * ceil(q / 2^(kS)), with the achieving k."""
    best, bestk, k = None, None, 1
    while True:
        c = (1 << (k * D)) * ((q + (1 << (k * S)) - 1) >> (k * S))
        if best is None or c < best:
            best, bestk = c, k
        if (1 << (k * S)) >= q:  # ceil hit 1; further k only grow the count
            break
        k += 1
    return best, bestk

def ord_3r_of_B(r, S, sigma):
    """ord_{3^r}(2^S) for r>=1: (2/gcd(2,S)) * 3^{max(0, r-1-sigma)}."""
    if r == 0:
        return 1
    return (2 // gcd(2, S)) * 3 ** max(0, r - 1 - sigma)

def failing_set(M, D, S, omega, sigma, a, r_hi):
    fails = []
    for r in range(0, r_hi):
        q = M * 3 ** r
        t = ord_3r_of_B(r, S, sigma)
        ordq = omega * t // gcd(omega, t)
        cm, _ = count_min(q, D, S)
        if cm >= ordq:
            fails.append(r)
    return fails

def r0_of(M, D, S, omega, sigma, a):
    """least r >= 1+sigma+a with 2^(D*S) * (M*3^r)^D < (omega*3^(r-1-sigma-a))^S."""
    r = 1 + sigma + a
    while True:
        lhs = (1 << (D * S)) * (M * 3 ** r) ** D
        rhs = (omega * 3 ** (r - 1 - sigma - a)) ** S
        if lhs < rhs:
            return r
        r += 1
        if r > 500:
            return -1

# ---------------------------------------------------------------- sweep
classes = {}   # (D,S,M) -> record
layer_meta = {}

for L in range(1, LMAX + 1):
    for K, D, S, canon, rots in pattern_class_data(L):
        F = 3 ** D - 2 ** S
        Gs = sorted({gcd(c_pi(rp), F) for rp in rots})
        ginv = (len(Gs) == 1)
        G = Gs[0]
        M = F // G
        key = (D, S, M)
        rec = classes.setdefault(key, dict(L=L, K=K, D=D, S=S, F=F, M=M, G=G,
                                           necklaces=0, rotations=0,
                                           sample=None, g_rotation_invariant=True,
                                           g_values_seen=set()))
        rec["necklaces"] += 1
        rec["rotations"] += len(rots)
        rec["g_values_seen"].update(Gs)
        rec["g_rotation_invariant"] &= ginv
        if rec["sample"] is None:
            rec["sample"] = canon
        lk = (L, K)
        lm = layer_meta.setdefault(lk, dict(D=D, S=S, F=F, necklaces=0, gset=set()))
        lm["necklaces"] += 1
        lm["gset"].add(G)

print(f"[census] {len(classes)} reduced-conductor classes, L<= {LMAX}", flush=True)

rows = []
for (D, S, M), rec in sorted(classes.items(), key=lambda kv: (kv[1]["L"], kv[0][1], kv[0][2])):
    L, K = rec["L"], rec["K"]
    sigma = v3(S)
    eps_bits = D * LOG23 - S
    row = dict(L=L, K=K, D=D, S=S, gcdDS=gcd(D, S), F=str(rec["F"]), G=rec["G"],
               M=str(M), sample="".join(map(str, rec["sample"])),
               necklaces=rec["necklaces"], rotations=rec["rotations"],
               g_values=sorted(rec["g_values_seen"]),
               g_rot_inv=rec["g_rotation_invariant"],
               eps_bits=round(eps_bits, 4), log2M=(round(math.log2(M), 3) if M > 1 else 0.0),
               sigma=sigma)
    if M == 1:
        # degenerate conductor: handle the r-tail directly (omega=1, a=0)
        omega, a = 1, 0
        r0 = r0_of(1, D, S, omega, sigma, a)
        fails = failing_set(1, D, S, omega, sigma, a, r0)
        row.update(M_is_1=True, omega=1, index=None, r0=r0, failing_r=fails,
                   factorM={}, note="degenerate conductor (traveling point integral)")
        rows.append(row)
        print(f"[class] L={L} K={K} (D,S)=({D},{S}) M=1 DEGENERATE fails r={fails} r0={r0}", flush=True)
        continue
    try:
        mfac = factorint(M)
    except Exception as e:
        row.update(factor_failed=str(e))
        rows.append(row)
        continue
    phi = phi_of(mfac)
    lam = lambda_of(mfac)
    B = pow(2, S, M)
    omega = ord_mod(B, mfac)
    idx = phi // omega
    a = v3(omega)
    o3 = ord_mod(3 % M, mfac) if M % 3 != 0 else None
    o2 = ord_mod(2 % M, mfac)
    idx3 = phi // o3
    idx2 = phi // o2
    # identity checks: <2^S> = <3^D> mod M
    chk3 = (idx == idx3 * gcd(o3, D))
    chk2 = (idx == idx2 * gcd(o2, S))
    r0 = r0_of(M, D, S, omega, sigma, a)
    fails = failing_set(M, D, S, omega, sigma, a, r0)
    cm0, k0 = count_min(M, D, S)
    # margins (display floats; verdicts already exact)
    m13 = M ** (1.0 / 3.0)
    row.update(M_is_1=False,
               factorM={str(p): e for p, e in mfac.items()},
               phi=str(phi), lam=str(lam), omega=str(omega), index=idx,
               a_v3_omega=a, ord3=str(o3), index3=idx3, gcd_ord3_D=gcd(o3, D),
               ord2=str(o2), index2=idx2, gcd_ord2_S=gcd(o2, S),
               identity_3=chk3, identity_2=chk2,
               r0=r0, failing_r=fails,
               count0=str(cm0), k_at_min=k0,
               log2_count0=round(math.log2(cm0), 3),
               log2_ord=round(math.log2(omega), 3),
               margin0=round(math.log2(omega) - math.log2(cm0), 3),
               smooth_demand=round(D + (D / S) * math.log2(M), 3),
               index_over_M13=round(idx / m13, 4))
    rows.append(row)
    tag = "FAIL" if fails else "pass"
    print(f"[class] L={L} K={K} (D,S)=({D},{S}) gcdDS={gcd(D,S)} M={M} G={rec['G']} "
          f"idx={idx} idx3={idx3} a={a} r0={r0} fails={fails if fails else '[]'} [{tag}]", flush=True)

with open(OUT, "w") as f:
    json.dump(rows, f, indent=1, default=str)
print(f"[done] wrote {len(rows)} class rows to {OUT}", flush=True)

# ---------------------------------------------------------------- validation teeth
V = {r["M"]: r for r in rows if not r.get("M_is_1")}
def expect(cond, msg):
    print(("[TOOTH-OK] " if cond else "[TOOTH-FAIL] ") + msg, flush=True)

if LMAX >= 8:
    expect(c_pi((1,2,2,2,2)) == 105124, "C_pi(1,2,2,2,2)=105124 (sibling Sec.11)")
    expect(c_pi((1,1,2,2,2,2,2,2)) == 49350364, "C_pi(1,1,2^6)=49350364 (sibling Sec.5)")
    expect(gcd(49350364, 588665) == 7, "gcd=7 witness (sibling Sec.5)")
    expect("3299" in V and V["3299"]["omega"] == "1649", "ord_3299(2^14)=1649")
    expect("139" in V and V["139"]["omega"] == "138", "ord_139(2^11)=138 primitive")
if LMAX >= 11:
    expect("88519643" in V and V["88519643"]["index"] == 600
           and V["88519643"]["failing_r"] == list(range(0, 16))
           and V["88519643"]["r0"] == 38,
           "period-11 class: index 600, fails r=0..15, r0=38")
if LMAX >= 12:
    expect("14201190425" in V and V["14201190425"]["failing_r"] == list(range(3, 15))
           and V["14201190425"]["r0"] == 41,
           "period-12 gcd1 class fails r=3..14, r0=41")
    expect("2840238085" in V and V["2840238085"]["failing_r"] == list(range(3, 16)),
           "period-12 gcd5 class fails r=3..15")
if LMAX >= 13:
    expect("572410702499" in V and V["572410702499"]["failing_r"] == list(range(3, 16))
           and V["572410702499"]["r0"] == 46,
           "period-13 class fails r=3..15, r0=46")
if LMAX >= 14:
    expect("57646027" in V and V["57646027"]["failing_r"] == [0, 1, 2], "period-14 gcd131 fails r=0,1,2")
    expect("328331719" in V and V["328331719"]["failing_r"] == [0, 1, 2], "period-14 gcd23 fails r=0,1,2")
if LMAX >= 15:
    expect("342842572777" in V and V["342842572777"]["index"] == 1248
           and V["342842572777"]["failing_r"] == list(range(3, 22)),
           "period-15 K=11: index 1248, fails r=3..21")
    expect("3227550973883" in V and V["3227550973883"]["index"] == 190080
           and V["3227550973883"]["failing_r"] == list(range(0, 21)),
           "period-15 K=12: index 190080, fails r=0..20")
    expect("52910671703" in V and V["52910671703"]["failing_r"] == [0, 1, 2, 3],
           "period-15 K=12 gcd61 reduction fails r<=3")
    expect("51038191320467" in V and V["51038191320467"]["index"] == 2112
           and V["51038191320467"]["failing_r"] == list(range(3, 18)),
           "period-15 K=14: index 2112, fails r=3..17")
