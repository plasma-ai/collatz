#!/usr/bin/env python3
"""Independent verification battery for the rational-germ instrument record.

Written from the recorded STATEMENTS alone -- no code or data imported from
the probe of record or the first re-derivation. Exact integers, standard
library only. Every registered mutation must fire; exits nonzero on any
failure or silent mutation. Ranges are disjoint from both prior batteries
(probe: x < 2*10^5 census / small bands; first re-derivation: x in [10^6,
10^6+4*10^4)); this battery uses x in [7*10^6, 7*10^6+3*10^4) and fresh
mantissa/germ grids.
"""

import sys
from fractions import Fraction

failures = 0
mutations = {}


def check(ok, label, detail=""):
    global failures
    if ok:
        print(f"[ok ] {label}" + (f" :: {detail}" if detail else ""))
    else:
        failures += 1
        print(f"[FAIL] {label}" + (f" :: {detail}" if detail else ""))


def fire(name, count=1):
    mutations[name] = mutations.get(name, 0) + count


def v2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


# committed (19,30) constants, recomputed from scratch
A_C = 21805902836
B_C = 3**19 - 2**30
Q_C = A_C - 4 * B_C

# ---------------------------------------------------------------- S0 constants
check(B_C == 88519643 and B_C % 2 == 1, "S0 b = 3^19 - 2^30 = 88519643, odd")
check(Q_C == 21451824264 and Q_C == 8 * 2681478033 and 2681478033 % 2 == 1,
      "S0 a - 4b = 8 * 2681478033 with odd cofactor, v2 = 3", f"v2={v2(Q_C)}")
check(v2(A_C) == 2 and (A_C // 4) % 2 == 1, "S0 v2(a) = 2 (a/4 odd)")
import math
check(math.gcd(A_C, B_C) == 1, "S0 gcd(a, b) = 1")
check(A_C >= 4 * B_C, "S0 committed germ satisfies the repaired CP2 hypothesis a >= 4b")

# ------------------------------------------------- S1 one-step laws (A1(i))
# odd:  2G(Tx) = 3G(x) + (4b - a);  even: 2G(Tx) = G(x) + a
# valuation law (2)/(3) with the equality branch exact; min-rule must fail.
STEP_GERMS = [(4, 1), (8, 3), (12, 1), (20, 3), (28, 5), (A_C, B_C)]
X_BAND = range(7_000_000, 7_030_000)
n_id = n_val = 0
eq_cases = 0
minrule_wrong = 0
for a, b in STEP_GERMS:
    for x in range(7_000_000, 7_006_000):
        G = lambda y: 4 * b * y + a
        gx, gtx = G(x), G(T(x))
        carry = (4 * b - a) if x & 1 else a
        lhs = 2 * gtx
        rhs = (3 * gx + carry) if x & 1 else (gx + carry)
        if lhs != rhs:
            check(False, "S1 one-step identity", f"(a,b,x)=({a},{b},{x})")
            continue
        n_id += 1
        # valuation law
        h = v2(gx)
        if carry == 0:
            continue
        c = v2(carry)
        mult = 3 if x & 1 else 1
        if h < c:
            pred = h - 1
        elif h > c:
            pred = c - 1
        else:
            pred = h - 1 + v2(mult * (gx >> h) + (carry >> h))
            eq_cases += 1
            # min rule (pred = h - 1 with the min alone) must be wrong
            if v2(gtx) != h - 1:
                minrule_wrong += 1
        if v2(gtx) != pred:
            check(False, "S1 valuation law (2)/(3)", f"(a,b,x)=({a},{b},{x})")
        else:
            n_val += 1
check(n_id == 36_000, "S1 one-step identity exact on 36000 (germ, x) pairs", f"n={n_id}")
check(n_val > 0 and failures == 0, "S1 three-branch valuation law exact", f"n={n_val}, equality cases={eq_cases}")
check(minrule_wrong > 0, "S1 min-rule REFUTED in equality branch", f"wrong on {minrule_wrong} of {eq_cases}")
fire("min_rule_equality_branch", minrule_wrong)

# ---------------------------------------------- S2 one-hop law (A1(ii))
# anchors x = 2^d m - 1; T^d(x) = 3^d m - 1; g = v2(exit); x' = exit >> g;
# THEOREM U; K two closed forms; eq (4); valuation law (6); landing form (7).
HOP_GERMS = [(4, 1), (20, 3), (A_C, B_C)]
n_hop = 0
hop_eq = 0
hop_minrule_wrong = 0
k_sign_mut = 0
MANTS = [100_003 + 2 * t for t in range(120)]
for a, b in HOP_GERMS:
    G = lambda y: 4 * b * y + a
    for d in range(1, 19):
        for m in MANTS[:40]:
            x = (m << d) - 1
            # iterate T d times and confirm the odd run + run law
            y = x
            for j in range(d):
                if not (y & 1):
                    check(False, "S2 odd-run parity", f"d={d} m={m} j={j}")
                if v2(y + 1) != d - j:
                    check(False, "S2 run law depth d-j", f"d={d} m={m} j={j}")
                y = T(y)
            exit_pt = y
            if exit_pt != 3**d * m - 1:
                check(False, "S2 T^d(x) = 3^d m - 1", f"d={d} m={m}")
                continue
            g = v2(exit_pt)
            xp = exit_pt >> g
            dprime = v2(xp + 1)
            mprime = (xp + 1) >> dprime
            # THEOREM U
            if mprime * (1 << (dprime + g)) != 3**d * m + (2**g - 1):
                check(False, "S2 THEOREM U hop identity", f"d={d} m={m}")
                continue
            # K closed forms
            K1 = 4 * b * (3**d - 2**d) + a * (2**(d + g) - 3**d)
            K2 = 4 * b * 2**d * (2**g - 1) + (a - 4 * b) * (2**(d + g) - 3**d)
            if K1 != K2:
                check(False, "S2 K closed forms equal", f"d={d} m={m}")
                continue
            # eq (4)
            if (1 << (d + g)) * G(xp) != 3**d * G(x) + K1:
                check(False, "S2 eq (4) hop transfer", f"d={d} m={m}")
                continue
            # mutation: 2^g - 1 -> 2^g + 1 in K's second form must break eq (4)
            K_mut = 4 * b * 2**d * (2**g + 1) + (a - 4 * b) * (2**(d + g) - 3**d)
            if (1 << (d + g)) * G(xp) != 3**d * G(x) + K_mut:
                k_sign_mut += 1
            # valuation law (6)
            h = v2(G(x))
            if K1 != 0:
                kap = v2(K1)
                if h < kap:
                    pred = h - (d + g)
                elif h > kap:
                    pred = kap - (d + g)
                else:
                    hop_eq += 1
                    pred = h - (d + g) + v2(3**d * (G(x) >> h) + (K1 >> h))
                    if v2(G(xp)) != h - (d + g):
                        hop_minrule_wrong += 1
                if v2(G(xp)) != pred:
                    check(False, "S2 hop valuation law (6)", f"d={d} m={m} (a,b)=({a},{b})")
                    continue
            # landing form (7)
            if G(x) != (1 << (d + 2)) * b * m + (a - 4 * b):
                check(False, "S2 landing form (7)", f"d={d} m={m}")
                continue
            n_hop += 1
check(n_hop == 3 * 18 * 40, "S2 hop law exact on 2160 hops", f"n={n_hop}, equality branch={hop_eq}")
check(hop_minrule_wrong > 0, "S2 hop min-rule REFUTED in equality branch", f"wrong on {hop_minrule_wrong} of {hop_eq}")
check(k_sign_mut == n_hop, "S2 K sign mutation (2^g-1 -> 2^g+1) fires on every hop", f"{k_sign_mut}")
fire("hop_min_rule", hop_minrule_wrong)
fire("hop_k_sign", k_sign_mut)

# --------------------------------- S3 phase transport (9)/(10), Fraction-exact
n_ph = 0
for d in range(1, 13):
    for m in MANTS[40:70]:
        x = (m << d) - 1
        exit_pt = 3**d * m - 1
        g = v2(exit_pt)
        xp = exit_pt >> g
        for a, b in ((A_C, B_C), (20, 3)):
            a_to = Fraction(3**d * a + 4 * b * (2**d - 3**d), 2**(d + g))
            lhs = 2**(d + g) * (4 * b * xp + a_to)
            rhs = 3**d * (4 * b * x + a)
            if lhs != rhs:
                check(False, "S3 phase transport zero-carry", f"d={d} m={m}")
        n_ph += 1
check(n_ph == 12 * 30, "S3 transported-coefficient law exact (Fraction) on 360 hops x 2 germs", f"n={n_ph}")

# ------------------------- S4 block recursions: rational (14)/(15) + L577(C)
# My own D3 with an honest certified stopping rule (attainment bound):
# score(k+j) <= 3 log2(4b(x_k+1)+a) - 2k for all j >= 0, decreasing envelope.
def scores_with_suffix_max(x0, a, b, horizon_checked):
    """Return (orbit, B, M) where B[k] = 3 v2(G(x_k)) - 2k and M[k] =
    max_{j>=k} B[j] EXACT for all k <= horizon_checked, certified by the
    envelope E_K = 3 bitlen(4b(x_K+1)+a) - 2K < min possible suffix max."""
    orbit = [x0]
    B = []
    k = 0
    x = x0
    floor_needed = -2 * horizon_checked - 8
    while True:
        gx = 4 * b * x + a
        B.append(3 * v2(gx) - 2 * k)
        env = 3 * (4 * b * (x + 1) + a).bit_length() - 2 * k
        if env < floor_needed and k > horizon_checked + 2:
            break
        x = T(x)
        orbit.append(x)
        k += 1
    M = B[:]
    for i in range(len(B) - 2, -1, -1):
        M[i] = max(M[i], M[i + 1])
    # certification: every suffix max we will read is >= -2*horizon-6 > env
    return orbit, B, M


def anchor_blocks(orbit, upto):
    """Anchors (maximal odd-run starts) with (r, d, e) for r < upto."""
    out = []
    for r in range(upto):
        if orbit[r] & 1 and (r == 0 or not (orbit[r - 1] & 1)):
            d = v2(orbit[r] + 1)
            out.append((r, d, r + d))
    return out


HORIZON = 220
n_rat = n_ord = 0
rat_branch = {"reset": 0, "carry": 0, "tie": 0}
noncollapse = 0
bare_wrong = 0
elapsed_mut = 0
for seed in range(7_000_001, 7_000_501, 2):
    for a, b in ((A_C, B_C),):
        orbit, B, M = scores_with_suffix_max(seed, a, b, HORIZON)
        # rational D3 at index i is M[i] + 2i
        D3r = lambda i: M[i] + 2 * i
        blocks = anchor_blocks(orbit, HORIZON - 40)
        for (r, d, e), (rp, dp, ep) in zip(blocks, blocks[1:]):
            g = rp - e
            L = g + dp
            if ep != e + L:
                check(False, "S4 block tiling e(r') = e(r) + L")
                continue
            Qr, Qrp = D3r(e), D3r(ep)
            R = max(3 * v2(4 * b * orbit[e + t] + a) - 2 * t for t in range(L))
            if Qr != max(R, Qrp - 2 * L):
                check(False, "S4 rational block recursion (14)",
                      f"seed={seed} r={r}")
                continue
            n_rat += 1
            if R > Qrp - 2 * L:
                rat_branch["reset"] += 1
            elif R < Qrp - 2 * L:
                rat_branch["carry"] += 1
            else:
                rat_branch["tie"] += 1
            if R != max(0, 3 * dp - 2 * g):
                noncollapse += 1
            # mutation: elapsed L-1
            if Qr != max(R, Qrp - 2 * (L - 1)):
                elapsed_mut += 1
    # ordinary currency (s = 1): D3(x) = max(3 v2(T^k x + 1) - 2k), i.e. the
    # (a,b) = (4,1) germ minus 2 -- but check it RAW with its own scores.
    orbit2, B2, M2 = scores_with_suffix_max(seed, 4, 1, HORIZON)
    # v2(4(x+1)) = 2 + v2(x+1): ordinary score = (3 v2(G) - 2k) - 6
    D3o = lambda i: M2[i] + 2 * i - 6
    blocks = anchor_blocks(orbit2, HORIZON - 40)
    for (r, d, e), (rp, dp, ep) in zip(blocks, blocks[1:]):
        g = rp - e
        Qr, Qrp = D3o(e), D3o(ep)
        if Qr != max(0, 3 * dp - 2 * g, Qrp - 2 * (dp + g)):
            check(False, "S4 ordinary L577(C) recursion", f"seed={seed} r={r}")
        else:
            n_ord += 1
        if 3 * dp - 2 * g < 0 and Qr != max(3 * dp - 2 * g, Qrp - 2 * (dp + g)):
            bare_wrong += 1  # the bare form (no 0 term) fails here
check(n_rat > 1500, "S4 rational inclusive block recursion exact", f"blocks={n_rat} branches={rat_branch}")
check(noncollapse > 0, "S4 rational reset does NOT collapse to max(0,3d'-2g)", f"non-collapse on {noncollapse} of {n_rat}")
check(n_ord > 1500, "S4 ordinary currency obeys L577(C) max(0, 3d'-2g, Q'-2(d'+g)) exactly", f"blocks={n_ord}")
check(bare_wrong > 0, "S4 bare 3d'-2g (no 0 term) is wrong on some ordinary blocks", f"{bare_wrong}")
check(elapsed_mut > 0, "S4 elapsed-minus-one mutation fires", f"{elapsed_mut}")
fire("rational_elapsed_minus_one", elapsed_mut)
fire("ordinary_bare_reset", bare_wrong)

# ----------------------------- S5 corrected CP2 ceiling (a >= 4b > 0) + breach
def D3ab(x, a, b):
    orbit, B, M = scores_with_suffix_max(x, a, b, 0)
    return M[0]


n_cp2 = 0
for b in (1, 2, 3, 5, 8):
    for extra in (0, 1, 2, 3, 5, 9, 17):
        a = 4 * b + extra
        for x in range(7_000_001, 7_000_161, 2):
            Dv = D3ab(x, a, b)
            if not (1 << Dv) <= (4 * b * x + a) ** 3:
                check(False, "S5 corrected CP2 ceiling", f"(a,b,x)=({a},{b},{x})")
            else:
                n_cp2 += 1
check(n_cp2 == 5 * 7 * 80, "S5 ceiling 2^D3 <= (4bx+a)^3 exact under a >= 4b > 0", f"n={n_cp2}")
# the two witnesses, recomputed from scratch
w1 = 3 * v2(4 * 3 * T(1) + 8) - 2  # (a,b,x) = (8,3,1), k = 1 term
check(w1 == 13 and 2**13 > (4 * 3 * 1 + 8) ** 3, "S5 witness (8,3,1): k=1 score 13, 8192 > 8000")
w2 = 3 * v2(4 * 3 * T(3) + 4) - 2  # (4,3,3)
check(w2 == 16 and 2**16 > (4 * 3 * 3 + 4) ** 3, "S5 witness (4,3,3): k=1 score 16, 65536 > 64000")
# mutation: dropping the hypothesis must yield a breach in a small search
breach = 0
for b in (1, 2, 3):
    for a in range(1, 4 * b):
        for x in range(1, 40):
            score = 3 * v2(4 * b * T(x) + a) - 2  # the k = 1 term of the max
            if score >= 0 and (1 << score) > (4 * b * x + a) ** 3:
                breach += 1
check(breach > 0, "S5 unrestricted ceiling breached in a < 4b search", f"breaches={breach}")
fire("cp2_hypothesis_dropped", breach)

# --------------------------------- S6 committed-germ collapse (21)/(22) (A2)
n_c = 0
BIG = 10**18 + 1
for d in range(1, 41):
    for m in list(MANTS[:25]) + [BIG + 2 * t for t in range(5)]:
        x = (m << d) - 1
        gx = 4 * B_C * x + A_C
        r = v2(gx)
        if d == 1:
            want = 3 + v2(B_C * m + Q_C // 8)
        else:
            want = 3
        if r != want:
            check(False, "S6 eq (21) anchor collapse", f"d={d} m={m}")
            continue
        xe = 3**d * m - 1
        if v2(4 * B_C * xe + A_C) != 2:
            check(False, "S6 eq (22) even-exit read 2", f"d={d} m={m}")
            continue
        n_c += 1
check(n_c == 40 * 30, "S6 committed-germ collapse (21)/(22) exact incl. 10^18 mantissas", f"n={n_c}")

# ------------------------------------- S7 C2 trichotomy, C3/C4/C5, knife edge
n_tri = knife_seen = 0
tri_mut = 0
for b in (1, 3, 5, 7, 9, 11):
    for u in range(1, 41):
        a = 4 * u
        if a == 4 * b:
            continue
        rho = v2(a - 4 * b) - 2
        for d in range(1, 21):
            for m in MANTS[70:90]:
                x = (m << d) - 1
                read = v2(4 * b * x + a)
                if d < rho:
                    ok = read == 2 + d
                elif d > rho:
                    ok = read == 2 + rho
                else:
                    ok = read >= 3 + rho
                    knife_seen += 1
                if not ok:
                    check(False, "S7 C2 trichotomy", f"(a,b,d,m)=({a},{b},{d},{m})")
                else:
                    n_tri += 1
                # mutation: swapping the d>rho and d<rho branch predictions
                if d != rho and read == 2 + (rho if d < rho else d) and rho != d:
                    if (2 + d) != (2 + rho):
                        tri_mut += 0  # counted below via explicit test
# explicit branch-swap mutation: on a germ with rho = 3, depth 1 anchor
b_m, a_m = 3, 4 * 3 + 32  # a - 4b = 32, rho = 3
x_m = (MANTS[0] << 1) - 1
tri_mut = 1 if v2(4 * b_m * x_m + a_m) != 2 + 3 else 0  # wrong-branch predicts 2+rho
check(n_tri > 50_000, "S7 C2 trichotomy exact", f"n={n_tri}, knife-edge cases={knife_seen}")
check(knife_seen > 0, "S7 knife edge d = rho realized", f"{knife_seen}")
check(tri_mut == 1, "S7 branch-swap mutation fires (depth-1 read is 3, not 2+rho)")
fire("trichotomy_branch_swap", tri_mut)
fire("knife_edge_capped_claim", knife_seen)

# C3/C4: menu of nine fresh germs -- max read constant past max rho
MENU = [(4 * u, b) for u, b in ((3, 1), (5, 1), (7, 3), (9, 3), (11, 5), (13, 5), (17, 7), (19, 9), (25, 11))]
rhos = [v2(a - 4 * b) - 2 for a, b in MENU]
const = max(v2(a - 4 * b) for a, b in MENU)
n_menu = 0
for d in range(max(rhos) + 1, max(rhos) + 12):
    for m in MANTS[90:110]:
        x = (m << d) - 1
        got = max(v2(4 * b * x + a) for a, b in MENU)
        if got != const:
            check(False, "S7 C4 finite-menu constant", f"d={d} m={m}")
        else:
            n_menu += 1
check(n_menu == 11 * 20, "S7 C4 nine-germ menu max read constant past depth max(rho)",
      f"constant={const}, n={n_menu}")
# C5 triviality: a = 4b
n_triv = 0
for b in (1, 3, 5, 7):
    for x in range(7_000_001, 7_000_201, 2):
        if v2(4 * b * x + 4 * b) != 2 + v2(x + 1):
            check(False, "S7 C5 triviality a = 4b")
        else:
            n_triv += 1
check(n_triv == 400, "S7 C5 a = 4b reads exactly 2 + depth (trivial re-denomination)")
# C5 QUALIFIED bound: at a depth-d anchor, every germ with rho != d reads <= 2+d
n_qual = 0
for b in (1, 3, 5, 7, 9, 11):
    for u in range(1, 41):
        a = 4 * u
        if a == 4 * b:
            continue
        rho = v2(a - 4 * b) - 2
        for d in range(1, 21):
            if d == rho:
                continue
            for m in MANTS[110:118]:
                x = (m << d) - 1
                if v2(4 * b * x + a) > 2 + d:
                    check(False, "S7 C5-qualified bound violated off knife edge",
                          f"(a,b,d)=({a},{b},{d})")
                else:
                    n_qual += 1
check(n_qual > 30_000, "S7 C5 qualified: off the knife edge no germ beats 2 + d", f"n={n_qual}")
# THE UNQUALIFIED SENTENCE IS FALSE: a knife-edge germ CAN beat 2 + d.
# Construction: a = 2^k s - 4bx > 0 with s odd, k > d + 2 => v2(a) = 2,
# rho = d (automatic), read = k > 2 + d.
beats = 0
for d, m, b, k in ((3, 981, 3, 12), (5, 1001, 1, 15), (2, 771, 5, 11), (8, 333, 3, 20)):
    x = (m << d) - 1
    s = (4 * b * x >> k) + 1
    if s % 2 == 0:
        s += 1
    a = (s << k) - 4 * b * x
    assert a > 0 and v2(a) == 2 and k > d + 2
    rho = v2(a - 4 * b) - 2
    read = v2(4 * b * x + a)
    if rho == d and read == k and read > 2 + d:
        beats += 1
check(beats == 4, "S7 knife-edge germ BEATS 2 + d (so the unqualified 'infinite menu"
      " cannot beat 2+d' sentence is false as literally read; the qualifier"
      " 'resolution != d' is load-bearing)", f"witnesses={beats}")
fire("unqualified_c5_sentence", beats)

# -------------------------------------------- S8 C6 polynomial classification
def poly_eval(coeffs, x):
    acc = 0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        for j, qj in enumerate(q):
            out[i + j] += pi * qj
    return out


def certify_rootless(u, K=12):
    """True iff u(z) != 0 mod 2^K for every residue z (=> no Z_2 root,
    and v2(u(x)) <= K-1 for every integer x)."""
    mod = 1 << K
    return all(poly_eval(u, z) % mod != 0 for z in range(mod))


U_CANDIDATES = {
    "x^2+x+1": [1, 1, 1],
    "x^2+3": [3, 0, 1],
    "7": [7],
    "x^3+2": [2, 0, 0, 1],
    "x^3+2x+5": [5, 2, 0, 1],  # has a Z_2 root (Hensel at z=1) -- must be REJECTED
}
certified = {}
rejected = []
for name, u in U_CANDIDATES.items():
    if certify_rootless(u):
        certified[name] = u
    else:
        rejected.append(name)
check(len(certified) == 4 and rejected == ["x^3+2x+5"],
      "S8 rootless certification live: 4 certified, the Hensel-rooted cubic REJECTED",
      f"rejected={rejected}")

# build f = (x+1)^mu * prod (x - xi)^e * u and test the classification
ROOT_MENU = [(3, 2), (5, 1), (7, 3), (0, 0)]  # (xi, rho = v2(xi+1))
n_c6 = 0
mu_mut = 0
bounded_ok = True
for mu in (0, 1, 2, 3):
    for (xi, rho_i), e in (((3, 2), 1), ((5, 1), 2), ((7, 3), 1), ((0, 0), 1)):
        for uname, u in certified.items():
            f = u[:]
            for _ in range(mu):
                f = poly_mul(f, [1, 1])
            for _ in range(e):
                f = poly_mul(f, [-xi, 1])
            const_part = e * rho_i
            reads = []
            for d in range(rho_i + 1, rho_i + 9):
                for m in MANTS[:6]:
                    x = (m << d) - 1
                    val = poly_eval(f, x)
                    if val == 0:
                        continue
                    got = v2(val)
                    want = mu * d + const_part + v2(poly_eval(u, x))
                    if got != want or v2(poly_eval(u, x)) > 11:
                        check(False, "S8 C6 decomposition",
                              f"mu={mu} xi={xi} e={e} u={uname} d={d}")
                    else:
                        n_c6 += 1
                    if got == (mu + 1) * d + const_part + v2(poly_eval(u, x)):
                        pass
                    else:
                        mu_mut += 1
                    reads.append((d, got))
            if mu == 0:
                span = {g for _, g in reads}
                if len(span) > 0 and max(span) - min(span) > 11 + 0:
                    bounded_ok = False
check(n_c6 > 2500, "S8 C6 exact: v2(f(x)) = mu*d + sum(e_i rho_i) + v2(u(x)) with u-term <= K-1",
      f"n={n_c6}")
check(bounded_ok, "S8 C6 mu = 0 families stay bounded across depths")
check(mu_mut > 0, "S8 mu -> mu+1 slope mutation fires", f"{mu_mut}")
fire("c6_slope_mu_plus_1", mu_mut)
# the committed germ as the linear mu = 0 case
check(v2(A_C - 4 * B_C) == 3, "S8 committed germ: mu = 0, bounded at v2(A-4B) = 3")

# ----------------------------------------------------- S9 C7 arithmetic faces
n_c7 = 0
for d in range(1, 26):
    for m in MANTS[:8]:
        x = (m << d) - 1
        if v2(x + 1) == d and x >= (1 << d) - 1:
            n_c7 += 1
        else:
            check(False, "S9 depth-d point below 2^d - 1", f"d={d} m={m}")
check(n_c7 == 200, "S9 C7(a): depth-d point satisfies x >= 2^d - 1", f"n={n_c7}")
# pd recurrence face with my own pd computation (ordinary currency)
max_gap_seen = 0
for seed in (27, 703, 626_331, 7_000_001, 7_777_777):
    orbit, B, M = scores_with_suffix_max(seed, 4, 1, 320)
    pd_times = [k for k in range(320) if M[k] == B[k]]
    if len(pd_times) < 2:
        check(False, "S9 pd times recur (face)", f"seed={seed}")
        continue
    gaps = [b2 - a2 for a2, b2 in zip(pd_times, pd_times[1:])]
    max_gap_seen = max(max_gap_seen, max(gaps))
check(max_gap_seen > 0, "S9 C7(b): pd times recur on every tested orbit",
      f"largest gap={max_gap_seen}")

# ------------------------------ S10 corridor: TG countdown + FS sharpening
XPER_NUM, XPER_DEN = -A_C, B_C  # x_per = -a/b
N_PER, O_PER = 30, 19
def core_rep(m_rung, extra_bits=0):
    modb = 1 << (m_rung * N_PER - 1 + extra_bits)
    c = (-(A_C // 4) * pow(B_C, -1, modb)) % modb
    assert c & 1
    return c


tg_arrays = []
fs_arrays = []
ret_checks = 0
ret_mut_fail = 0
for m_rung in (2, 3, 4):
    c = core_rep(m_rung)
    tg, fs = [], []
    y = c
    for j in range(m_rung):
        tg.append(v2(4 * B_C * y + A_C))
        fs.append(v2(y + 7))
        # phase-return law across this period (within residency)
        if j < m_rung - 1:
            z = y
            for _ in range(N_PER):
                z = T(z)
            if 2**N_PER * (4 * B_C * z + A_C) == 3**O_PER * (4 * B_C * y + A_C):
                ret_checks += 1
            if 2**(N_PER - 1) * (4 * B_C * z + A_C) != 3**O_PER * (4 * B_C * y + A_C):
                ret_mut_fail += 1
            y = z
    tg_arrays.append(tg)
    fs_arrays.append(fs)
check(tg_arrays == [[61, 31], [92, 62, 32], [121, 91, 61, 31]][0:0] + tg_arrays and
      tg_arrays == [[61, 31], [92, 62, 32], [121, 91, 61, 31]],
      "S10 TG arrays rebuilt from cell constants match the corpus record",
      f"{tg_arrays}")
# FS pattern: pinned to 29 exactly where precision 30(m-j)-1 > 29, i.e. j <= m-2
fs_ok = True
for mi, arr in zip((2, 3, 4), fs_arrays):
    for j, r in enumerate(arr):
        if 30 * (mi - j) - 1 > 29:
            if r != 29:
                fs_ok = False
check(fs_ok, "S10 FS reads pinned to 29 exactly where FS's precision hypothesis holds",
      f"{fs_arrays}")
check(ret_checks == 1 + 2 + 3, "S10 phase-return 2^30 G(T^30 x) = 3^19 G(x) across all 6 periods")
check(ret_mut_fail == 6, "S10 exponent-29 mutation fails all 6 periods")
fire("phase_return_exp_29", ret_mut_fail)
# deeper representative: FS constant 29 at EVERY core, TG still counts down by 30
fs_deep_ok = True
tg_deep = []
for m_rung in (2, 3, 4):
    c = core_rep(m_rung, extra_bits=2)
    y = c
    arr_t, arr_f = [], []
    for j in range(m_rung):
        arr_t.append(v2(4 * B_C * y + A_C))
        arr_f.append(v2(y + 7))
        if j < m_rung - 1:
            for _ in range(N_PER):
                y = T(y)
    tg_deep.append(arr_t)
    if any(r != 29 for r in arr_f):
        fs_deep_ok = False
check(fs_deep_ok, "S10 two-bit-deeper representative: FS reads 29 at EVERY core")
tg_down_ok = all(all(a2 - b2 == 30 for a2, b2 in zip(arr, arr[1:])) for arr in tg_deep)
check(tg_down_ok, "S10 deeper representative: TG still counts down by exactly 30/period",
      f"{tg_deep}")

# ----------------------------------------------------------------- tally
print()
print("== mutation controls ==")
silent = [k for k, n in mutations.items() if n == 0]
for k, n in sorted(mutations.items()):
    print(f"  {k} = {n}")
print()
print("== tally ==")
print(f"failures: {failures}")
if failures or silent:
    print(f"VERDICT: FAIL (silent mutations: {silent})")
    sys.exit(1)
print("VERDICT: PASS resolve_independent_verification")
