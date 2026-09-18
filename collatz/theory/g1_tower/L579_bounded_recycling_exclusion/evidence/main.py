#!/usr/bin/env python3
"""Exact-integer verification of the bounded-recycling exclusion (L579).

Sections:
  S1  machinery from definitions; THEOREM U on every anchor hop (raw orbits)
  S2  LTE facts: v3(2^t - 1); ord(2 mod 3^b) = 2*3^(b-1)
  S3  the recurrence-sparsity lemma (i), direct grid enumeration + bound
  S4  in-vivo same-type hop recurrences obey the separation bound
  S5  the depth pinch (ii) under the hop identity (integer certificates)
  S6  bounded-(g, m) stretch scan (illustrative on this battery) and the
      certified d*(G, M) uppers pinned to the statement's displayed values
  S7  companion instruments on the saturation skeletons (2^N-1, 2^N-3,
      2^N-5) and the battery: the L578 certificates and even-step budget,
      the cofactor law, the pd cap; mutation controls
  S8  the bank telescope (vi) in exact integers
The claim's own legs are S1-S6 and S8; S7 re-checks neighboring rows'
finite content on the same machinery. The four mutation controls the card
names (S1 carry, S2 LTE, S3 sparsity, S7 N3) are exit-determining: a control
that does not fire fails the run. No floats in any PASS/FAIL decision.
Exit 0 iff all checks pass. Expected runtime: seconds.
"""
import json
import math
import sys
from fractions import Fraction

OUT = sys.argv[1] if len(sys.argv) > 1 else None
results = {"checks": {}, "counts": {}, "mutations_fire": {}, "notes": {}}
FAIL = []


def check(name, ok):
    results["checks"][name] = bool(ok)
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAIL.append(name)


def v2(n):
    return (n & -n).bit_length() - 1


def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(x, cap=500_000, extra=6):
    """Full T-orbit until value 1 (then `extra` more steps). None if cap hit."""
    xs = [x]
    while xs[-1] != 1 and len(xs) < cap:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        return None
    for _ in range(extra):
        xs.append(T(xs[-1]))
    return xs


def depths(xs):
    return [v2(x + 1) if x & 1 else 0 for x in xs]


def anchors_of(xs, a):
    """Anchor indices: odd-run starts (a_r >= 1 and (r == 0 or a_{r-1} == 0))."""
    return [k for k in range(len(xs)) if a[k] >= 1 and (k == 0 or a[k - 1] == 0)]


def d3_scores(a):
    """B_k = 3 a_k - 2k, suffix max; D3_k = suffmax_k + 2k (valid away from end:
    the trivial tail past value 1 has strictly decreasing scores, certified by
    3 a_j - 2j <= 3 - 2j)."""
    n = len(a)
    B = [3 * a[k] - 2 * k for k in range(n)]
    suff = [0] * n
    m = -(10 ** 18)
    for k in range(n - 1, -1, -1):
        m = max(m, B[k])
        suff[k] = m
    return B, suff


# ---------------------------------------------------------------- batteries
small_seeds = list(range(1, 3000, 2))
skeleton_seeds = []
for N in (20, 40, 60, 100, 160, 200):
    skeleton_seeds += [2 ** N - 1, 2 ** N - 3, 2 ** N - 5]
skeleton_seeds += [3 * 2 ** 150 - 1, 5 * 2 ** 120 - 1]
climbers = [27, 703, 26623, 837799, 8400511, 63728127]
battery = list(dict.fromkeys(small_seeds + skeleton_seeds + climbers))

# ------------------------------------------------------------------- S1
# THEOREM U on every hop of every battery orbit, computed from raw orbits.
hops = []          # (seed, n, d, m, g, dp, mp) per consecutive-anchor hop
theoremU_ok = True
anchor_frame_ok = True
n_hops = 0
orbits = {}
for s in battery:
    xs = orbit_to_one(s)
    if xs is None:
        continue
    a = depths(xs)
    anc = anchors_of(xs, a)
    orbits[s] = (xs, a, anc)
    for i in range(len(anc) - 1):
        r, rp = anc[i], anc[i + 1]
        d, dp = a[r], a[rp]
        m = (xs[r] + 1) >> d
        mp = (xs[rp] + 1) >> dp
        e = r + d
        # frame: exit is even, exit value 3^d m - 1, gap = v2 of it
        y = 3 ** d * m - 1
        g = rp - e
        if xs[e] != y or g != v2(y) or g < 1 or dp < 1 or (m & 1) == 0:
            anchor_frame_ok = False
        # THEOREM U
        if mp * 2 ** (dp + g) != 3 ** d * m + (2 ** g - 1):
            theoremU_ok = False
        hops.append((s, i, d, m, g, dp, mp))
        n_hops += 1
check("S1_anchor_frame_from_definitions", anchor_frame_ok)
check("S1_theorem_U_every_hop", theoremU_ok)
results["counts"]["orbits"] = len(orbits)
results["counts"]["hops"] = n_hops
# mutation control: the reversed carry must FAIL on some hop (exit-determining)
mut = any(mp * 2 ** (dp + g) != 3 ** d * m - (2 ** g - 1)
          for (_, _, d, m, g, dp, mp) in hops[:2000])
check("S1_mutation_carry_reversed_fires", mut)
results["mutations_fire"]["theorem_U_carry_reversed"] = bool(mut)

# ------------------------------------------------------------------- S2
lte_ok = True
for t in range(1, 2001):
    val = v3(2 ** t - 1)
    pred = 0 if t & 1 else 1 + v3(t // 2)
    if val != pred:
        lte_ok = False
check("S2_v3_of_2t_minus_1_LTE", lte_ok)
ord_ok = True
for b in range(1, 8):
    mod, t, p = 3 ** b, 1, 2
    while p % mod != 1:
        p = (p * 2) % mod
        t += 1
    if t != 2 * 3 ** (b - 1):
        ord_ok = False
check("S2_ord2_mod_3b", ord_ok)
# mutation control: LTE without the +1 must FAIL at some even t
mut_lte = any(v3(2 ** t - 1) != v3(t) for t in range(2, 100, 2))
check("S2_mutation_lte_without_plus_one_fires", mut_lte)
results["mutations_fire"]["lte_without_plus_one"] = mut_lte

# ------------------------------------------------------------------- S3
# Pillai sparsity: all solutions of 2^a mu = 3^b mu' + c in the grid.
A_MAX, B_MAX = 64, 40
MUS = [m for m in range(1, 34, 2)]
CS = [2 ** g - 1 for g in range(1, 7)]
sols = {}
pow3 = [3 ** b for b in range(B_MAX + 1)]
for mu in MUS:
    for mup in MUS:
        for c in CS:
            key = (mu, mup, c)
            found = []
            for b in range(1, B_MAX + 1):
                rhs = pow3[b] * mup + c
                # rhs = 2^a * mu exactly?
                if rhs % mu == 0:
                    q = rhs // mu
                    if q & (q - 1) == 0:  # power of two
                        aa = q.bit_length() - 1
                        if 1 <= aa <= A_MAX:
                            found.append((aa, b))
            if len(found) >= 1:
                sols[key] = found
sep_ok = True
pairs_checked = 0
mut_no_offset_fails = False   # mutated bound da*3^{v3mu} >= 2*3^{bmin} (one 3 stronger)
for (mu, mup, c), found in sols.items():
    for i in range(len(found)):
        for j in range(i + 1, len(found)):
            (a1, b1), (a2, b2) = found[i], found[j]
            if b1 == b2 or a1 == a2:
                sep_ok = False
            da, bmin = abs(a2 - a1), min(b1, b2)
            # claimed: da >= 2*3^(bmin-1-v3(mu)), integer form:
            if da * 3 ** (v3(mu) + 1) < 2 * 3 ** bmin:
                sep_ok = False
            if da * 3 ** (v3(mu)) < 2 * 3 ** bmin:
                mut_no_offset_fails = True
            pairs_checked += 1
check("S3_pillai_separation_grid", sep_ok)
# mutation control: the bound one power of 3 stronger must FAIL on some pair
check("S3_mutation_separation_one_power_stronger_fires", mut_no_offset_fails)
results["counts"]["S3_types_with_solutions"] = len(sols)
results["counts"]["S3_types_multi_solution"] = sum(1 for f in sols.values() if len(f) >= 2)
results["counts"]["S3_pairs_checked"] = pairs_checked
results["mutations_fire"]["S3_separation_one_power_stronger"] = mut_no_offset_fails

# ------------------------------------------------------------------- S4
# In-vivo: same-type hop recurrences across the whole battery.
by_type = {}
for (s, i, d, m, g, dp, mp) in hops:
    by_type.setdefault((mp, m, 2 ** g - 1), set()).add((dp + g, d))
vivo_ok = True
vivo_pairs = 0
multi = 0
for (mu, mup, c), ab in by_type.items():
    ab = sorted(ab)
    if len(ab) >= 2:
        multi += 1
    for i in range(len(ab)):
        for j in range(i + 1, len(ab)):
            (a1, b1), (a2, b2) = ab[i], ab[j]
            if b1 == b2 or a1 == a2:
                vivo_ok = False
                continue
            da, bmin = abs(a2 - a1), min(b1, b2)
            if da * 3 ** (v3(mu) + 1) < 2 * 3 ** bmin:
                vivo_ok = False
            vivo_pairs += 1
check("S4_in_vivo_same_type_separation", vivo_ok)
results["counts"]["S4_types"] = len(by_type)
results["counts"]["S4_types_with_distinct_recurrence"] = multi
results["counts"]["S4_pairs_checked"] = vivo_pairs

# ------------------------------------------------------------------- S5
# Depth growth pinch: on every hop with 2^g <= 3^d:
#   lower: 2^(dp+g) mp >= 3^d + 1     (bank-financed lower rate)
#   upper: 2^(dp+g) mp <  3^d (m+1)   (bank-capped upper rate)
low_ok = up_ok = True
for (s, i, d, m, g, dp, mp) in hops:
    lhs = 2 ** (dp + g) * mp
    if lhs < 3 ** d + 1:
        low_ok = False
    if 2 ** g <= 3 ** d and lhs >= 3 ** d * (m + 1):
        up_ok = False
check("S5_depth_growth_lower", low_ok)
check("S5_depth_growth_upper", up_ok)

# ------------------------------------------------------------------- S6
# Certified d*(G, M) uppers pinned to the statement's displayed values, and
# the bounded-(g, m) stretch scan. The scan is illustrative on this battery:
# no stretch reaches P + 1 hops, so its viol == 0 checks cannot fail here;
# the exclusion is proved on the claim page, not tested by them.
L3_UP = Fraction(8, 5)          # L3 < 8/5 (3^5 = 243 < 256 = 2^8)
D_STAR_DISPLAYED = {(1, 9): 17, (2, 9): 28, (3, 27): 261}


def d_star(G, M):
    P = ((M + 1) // 2) ** 2 * G
    # smallest D with 2*3^(D-1) > M*( (8/5)^(P+1) * (D + 2*log2(M+1)) + G )
    lg = 2 * (M + 1).bit_length()
    for D in range(1, 10_000):
        lhs = Fraction(2 * 3 ** (D - 1))
        rhs = M * (L3_UP ** (P + 1) * (D + lg) + G)
        if lhs > rhs:
            return D, P
    raise RuntimeError(f"d_star({G}, {M}): no D < 10000 violates the display")


scan = {}
for (G, M) in ((1, 9), (2, 9), (3, 27)):
    ds, P = d_star(G, M)
    best_len, best_depth_start, cur, cur_start_depth = 0, 0, 0, None
    viol = 0
    for s, (xs, a, anc) in orbits.items():
        cur, cur_start_depth = 0, None
        for i in range(len(anc) - 1):
            r, rp = anc[i], anc[i + 1]
            d, dp = a[r], a[rp]
            m = (xs[r] + 1) >> d
            mp = (xs[rp] + 1) >> dp
            g = rp - (r + d)
            if g <= G and m <= M and mp <= M:
                if cur == 0:
                    cur_start_depth = d
                cur += 1
                if cur > best_len:
                    best_len, best_depth_start = cur, cur_start_depth
                if cur > P and cur_start_depth is not None and cur_start_depth > ds:
                    viol += 1
            else:
                cur, cur_start_depth = 0, None
    scan[f"G{G}_M{M}"] = {"P": P, "d_star_upper": ds,
                          "longest_stretch": best_len,
                          "its_start_depth": best_depth_start,
                          "violating_windows": viol}
    check(f"S6_d_star_certified_upper_G{G}_M{M}",
          ds == D_STAR_DISPLAYED[(G, M)])
    check(f"S6_no_violating_window_G{G}_M{M}", viol == 0)
results["notes"]["S6_scan"] = scan

# ------------------------------------------------------------------- S7
# Instruments on skeletons + battery: pd/clearance machinery from scratch.
a1_ok = a2_ok = n1i_ok = n1iii_ok = n1iv_ok = n3_ok = wit_ok = True
n_pd = n_wind = n_tail6 = n_n3 = 0
mut_a1 = mut_n1iv = mut_n3 = False
n3_mut_witness = None
skel = set(skeleton_seeds)
for s, (xs, a, anc) in orbits.items():
    B, suff = d3_scores(a)
    n = len(xs)
    trusted = n - 8            # keep clear of the appended tail steps
    pd = [B[k] == suff[k] for k in range(n)]
    anc_set = set(anc)
    pd_anchors = [r for r in anc if pd[r]]
    for idx in range(len(anc) - 1):
        r = anc[idx]
        d = a[r]
        e = r + d
        if e >= trusted:
            continue
        Q = max(0, suff[e] + 2 * e)      # D3(x_e); trivial tail certified
        m = (xs[r] + 1) >> d
        # ---- N3 cofactor law on the hop out of r
        rp = anc[idx + 1]
        g = rp - e
        mp = (xs[rp] + 1) >> a[rp]
        sgcd = math.gcd(m, mp)
        if (2 ** g - 1) % sgcd != 0:
            n3_ok = False
        # mutation control: the carry mutated to 2^g + 1 must FAIL on some hop
        # (a firing control records the mutated divisibility failing, proving
        # the real check gcd | 2^g - 1 is not vacuous on this domain)
        if (2 ** g + 1) % sgcd != 0:
            mut_n3 = True
            if n3_mut_witness is None:
                n3_mut_witness = {"seed": s, "m": m, "m_next": mp, "g": g,
                                  "gcd": sgcd, "carry_plus_one": 2 ** g + 1}
        n_n3 += 1
        # ---- A1 at pd anchors
        if pd[r]:
            n_pd += 1
            if Q > 5 * d or 2 ** d > xs[r] + 1:
                a1_ok = False
            if Q > 4 * d:
                mut_a1 = True
        if Q <= 0:
            continue
        # attaining witness: earliest anchor rho > e with 3 a_rho - 2(rho-e) == Q
        rho = None
        for r2 in anc:
            if r2 > e and 3 * a[r2] - 2 * (r2 - e) == Q:
                rho = r2
                break
        if rho is None or rho >= trusted:
            continue
        # canonical witness = next pd anchor
        nxt = next((p for p in pd_anchors if p > r), None)
        if nxt != rho:
            wit_ok = False
        tau = rho - e
        Dw = a[rho]
        if 3 * Dw != Q + 2 * tau:
            wit_ok = False
        Aprod = Bprod = 1
        O = 0
        wmin = None
        for j in range(e, rho):
            if xs[j] & 1:
                O += 1
                Aprod *= 3 * xs[j] + 1
                Bprod *= 3 * xs[j]
                wmin = xs[j] if wmin is None else min(wmin, xs[j])
        E = tau - O
        xe = xs[e]
        n_wind += 1
        # A2 certificate, tau-form: 2^(Q+5tau) B^3 <= 8 xe^3 3^(3tau) A^3
        if 2 ** (Q + 5 * tau) * Bprod ** 3 > 8 * xe ** 3 * 3 ** (3 * tau) * Aprod ** 3:
            a2_ok = False
        # N1(i) sharper form: 3^(3O)
        if 2 ** (Q + 5 * tau) * Bprod ** 3 > 8 * xe ** 3 * 3 ** (3 * O) * Aprod ** 3:
            n1i_ok = False
        # tail >= 6 windows: N1(iii) and (iv)
        if wmin is None or wmin >= 6:
            n_tail6 += 1
            if 2 ** (5 * tau) * 6 ** (3 * O) >= 8 * xe ** 3 * 19 ** (3 * O):
                n1iii_ok = False
            if 32 ** E >= 8 * xe ** 3:
                n1iv_ok = False
            if 32 ** E >= 8 * xe ** 2:
                mut_n1iv = True
check("S7_A1_pd_cap", a1_ok)
check("S7_A2_certificate_tau_form", a2_ok)
check("S7_N1_i_certificate_EO_form", n1i_ok)
check("S7_N1_iii_tail6_certificate", n1iii_ok)
check("S7_N1_iv_even_step_budget", n1iv_ok)
check("S7_N3_cofactor_divides_carry", n3_ok)
check("S7_N3_mutation_carry_plus_one_fires", mut_n3)
check("S7_canonical_witness_is_next_pd_anchor", wit_ok)
results["counts"]["S7_pd_anchors"] = n_pd
results["counts"]["S7_witness_windows"] = n_wind
results["counts"]["S7_tail6_windows"] = n_tail6
results["counts"]["S7_hops_n3"] = n_n3
results["mutations_fire"]["A1_five_to_four"] = mut_a1
results["mutations_fire"]["N1_iv_cube_to_square"] = mut_n1iv
results["mutations_fire"]["N3_carry_plus_one"] = mut_n3
results["notes"]["N3_mutation_witness"] = n3_mut_witness

# ------------------------------------------------------------------- S8
# Bank telescope (corollary (vi) engine), exact integers, per-orbit prefix:
#   m_N * 2^(sum(d'+g)) * prod y_n  ==  m_0 * 3^(sum d) * prod (y_n + c_n)
tel_ok = True
brk_ok = True
n_tel = 0
by_seed = {}
for h in hops:
    by_seed.setdefault(h[0], []).append(h)
for s, hs in by_seed.items():
    hs = hs[:40]
    if not hs:
        continue
    m0 = hs[0][3]
    sumA = sumD = 0
    prodY = prodYC = 1
    for (_, _, d, m, g, dp, mp) in hs:
        y, c = 3 ** d * m, 2 ** g - 1
        sumA += dp + g
        sumD += d
        prodY *= y
        prodYC *= y + c
        if mp * 2 ** sumA * prodY != m0 * 3 ** sumD * prodYC:
            tel_ok = False
        # L379 f-bracket: 1 + 1/(2x'+1) <= f < 1 + 1/x', x' = next anchor value
        xp = 2 ** dp * mp - 1
        if not (c * (2 * xp + 1) >= y and c * xp < y):
            brk_ok = False
        n_tel += 1
check("S8_bank_telescope_identity", tel_ok)
check("S8_theorem_U_f_bracket", brk_ok)
results["counts"]["S8_prefixes"] = n_tel

# ------------------------------------------------------------------ done
print(json.dumps(results, indent=1, sort_keys=True, default=str))
if OUT:
    with open(OUT, "w") as f:
        json.dump(results, f, indent=1, sort_keys=True, default=str)
print("ALL CHECKS PASS" if not FAIL else f"FAILURES: {FAIL}")
sys.exit(0 if not FAIL else 1)
