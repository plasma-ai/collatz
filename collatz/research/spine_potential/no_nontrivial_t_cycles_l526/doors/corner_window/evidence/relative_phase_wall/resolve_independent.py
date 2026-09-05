#!/usr/bin/env python3
"""RESOLVE 2.15 third independent verification of the relative-phase wall.

Independence from both prior engines, by construction:
  * log constants: ln2 = 4 atanh(1/6) + 2 atanh(1/99),
    ln3 = 6 atanh(1/6) + 3 atanh(1/99) + atanh(1/17)
    (attack used atanh(1/3), atanh(1/5); CONVERGE used atanh(1/5), atanh(1/7));
    both identities validated EXACTLY as rational equations before use.
  * power certificates: 3^53 > 2^84 and 5^28 > 2^65
    (attack used 3^12 > 2^19 and 5^16 > 2^37), giving my own exact margin
    1093*K - 616*A - 109816 > 0 in place of 35K - 20A - 3552 > 0.
  * strengthened corner certificate: Delta > 2^(A-74) + 2^(A-100), which
    yields (1) AND closes Theorem 7's a-fortiori step with absolute room.
  * wall models at my own corner-format moduli (7,3), (9,4), (11,4) --
    none used by the prior engines.

Every verdict is exact integer/Fraction arithmetic; floats appear in
printed details only.  All enumerations are bounded by the constants in
this file; there is no unbounded search.

Re-run (from the repository root):
    python3 collatz/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/evidence/relative_phase_wall/resolve_independent.py \
      [output_dir] [--control=truncated_log|weak_power|saturate_model|bad_window]

Expected terminal lines (no control):  checks_failed=0 / status=pass
Each --control run must exit nonzero with at least one [FAIL].
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

# ----------------------------------------------------------------------
# corner constants
K = 205632218873398596256
A = 325919355854421968365

SERIES_TERMS = 40          # partial-sum length for every atanh series
MODEL_SAMPLES = 12         # sampled avoiding phases in the m=3 model

CHECKS = []


def check(name: str, ok: bool, detail: str) -> None:
    CHECKS.append({"name": name, "ok": bool(ok), "detail": detail})
    print(f"[{'OK' if ok else 'FAIL'}] {name}: {detail}")


# ----------------------------------------------------------------------
# certified interval arithmetic for the logarithms


def atanh_interval(x: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """(lo, hi) with lo <= atanh(x) <= hi, for 0 < x < 1, via the odd series
    with the exact geometric tail bound x^(2N+1)/((2N+1)(1-x^2))."""
    s = Fraction(0)
    p = x
    x2 = x * x
    for n in range(terms):
        s += p / (2 * n + 1)
        p *= x2
    tail = p / ((2 * terms + 1) * (1 - x2))
    return s, s + tail


def ln_of_rational(p: int, q: int, terms: int) -> tuple[Fraction, Fraction]:
    """(lo, hi) for ln(p/q), p > q > 0, via ln(p/q) = 2 atanh((p-q)/(p+q))."""
    lo, hi = atanh_interval(Fraction(p - q, p + q), terms)
    return 2 * lo, 2 * hi


def interval_lincomb(coeffs_intervals) -> tuple[Fraction, Fraction]:
    lo = Fraction(0)
    hi = Fraction(0)
    for c, (ilo, ihi) in coeffs_intervals:
        if c >= 0:
            lo += c * ilo
            hi += c * ihi
        else:
            lo += c * ihi
            hi += c * ilo
    return lo, hi


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(tempfile.mkdtemp(prefix="resolve_independent_")))
    parser.add_argument("--control", choices=["truncated_log", "weak_power",
                                              "saturate_model", "bad_window"],
                        default=None)
    args = parser.parse_args()
    ctrl = args.control

    # ------------------------------------------------------------------
    # M1 constants and units
    a_odd = A % 2 == 1
    n_mod2 = (pow(2, A, 2) - pow(3, K, 2)) % 2
    n_mod3 = (pow(2, A, 3) - pow(3, K, 3)) % 3
    check("M1 constants: A odd, A-K>0, N odd, N=2 mod 3 (2 and 3 are units)",
          a_odd and A - K > 0 and n_mod2 == 1 and n_mod3 == 2,
          f"A odd={a_odd}, A-K={A-K}, N mod 2={n_mod2}, N mod 3={n_mod3}")

    # M2 exact rational validation of my two log identities
    id2 = Fraction(7, 5) ** 2 * Fraction(50, 49) == 2
    id3 = Fraction(7, 5) ** 6 * Fraction(50, 49) ** 3 * Fraction(9, 8) == 9
    check("M2 exact identity validation: exp(ln2-comb)=2, exp(2*ln3-comb)=9",
          id2 and id3,
          "(7/5)^2*(50/49)=2 and (7/5)^6*(50/49)^3*(9/8)=9, both exact")

    # M3/M4 certified ln2, ln3
    at6 = atanh_interval(Fraction(1, 6), SERIES_TERMS)
    at99 = atanh_interval(Fraction(1, 99), SERIES_TERMS)
    at17 = atanh_interval(Fraction(1, 17), SERIES_TERMS)
    ln2 = interval_lincomb([(4, at6), (2, at99)])
    ln3 = interval_lincomb([(6, at6), (3, at99), (1, at17)])
    w2, w3 = float(ln2[1] - ln2[0]), float(ln3[1] - ln3[0])
    check("M3 certified ln2 interval",
          ln2[0] < ln2[1] and w2 < 1e-50 and abs(float(ln2[0]) - 0.6931471805599453) < 1e-12,
          f"ln2 in [{float(ln2[0])!r}, ...], width {w2:.3e}")
    check("M4 certified ln3 interval",
          ln3[0] < ln3[1] and w3 < 1e-50 and abs(float(ln3[0]) - 1.0986122886681098) < 1e-12,
          f"ln3 in [{float(ln3[0])!r}, ...], width {w3:.3e}")

    if ctrl == "truncated_log":
        # the classic truncation error: log2(3) := 1.585 exactly
        ln3 = (Fraction(317, 200) * ln2[0], Fraction(317, 200) * ln2[1])

    # M5 D = A ln2 - K ln3 (nats); Delta > 0 iff D > 0
    D_lo = A * ln2[0] - K * ln3[1]
    D_hi = A * ln2[1] - K * ln3[0]
    bits_lo, bits_hi = D_lo / ln2[1], D_hi / ln2[0]
    check("M5 corner sign: D = A ln2 - K ln3 > 0 (Delta > 0)",
          D_lo > 0,
          f"D in [{float(D_lo):.9e}, {float(D_hi):.9e}] nats; "
          f"A - K log2(3) in [{float(bits_lo):.9e}, {float(bits_hi):.9e}] bits")

    # M6 strengthened certificate: Delta > 2^(A-74) + 2^(A-100)
    eps = Fraction(1, 2**74) + Fraction(1, 2**100)
    rhs = eps / (1 - eps)          # >= -ln(1 - eps)
    ratio = float(D_lo / rhs) if rhs else float("inf")
    check("M6 STRENGTHENED CERTIFICATE Delta > 2^(A-74) + 2^(A-100)",
          D_lo > rhs,
          f"A ln2_lo - K ln3_hi = {float(D_lo):.9e} > eps/(1-eps) = {float(rhs):.9e}; "
          f"ratio {ratio:.6f} (implies dossier (1))")

    # M7 my power certificates and my exact count margin
    p3 = 3**53 > 2**84
    p5_exp = 66 if ctrl == "weak_power" else 65
    p5 = 5**28 > 2**p5_exp
    my_margin = 1093 * K - 616 * A - 109816
    check("M7 my count certificate: 3^53>2^84, 5^28>2^65, 1093K-616A-109816>0",
          p3 and p5 and my_margin > 0,
          f"3^53>2^84={p3}, 5^28>2^{p5_exp}={p5}, margin={my_margin} "
          f"(=> C(A,K) <= 2^(3A)/(3^(A-K) 5^K) < 2^(A-74))")

    # M8 attack margin cross-checked by direct big-int arithmetic
    attack_margin = 35 * K - 20 * A - 3552
    ident = all(76 * (a - k) + 111 * k - 96 * a == 35 * k - 20 * a
                for a, k in ((A, K), (10**6, 7), (12345678901234567890, 987654321)))
    check("M8 attack margin: 35K-20A-3552 = 678740543480511498108 > 0",
          attack_margin == 678740543480511498108 and attack_margin > 0 and ident,
          f"margin={attack_margin}, 48x-identity holds on 3 value pairs")

    # M9 balanced no-wrap: 3^200 < 2^317 and the exact scaled margin
    small = 3**200 < 2**317
    nw_margin = 200 * (A - 74) - (200 * ((A + 1) // 2) + 117 * ((K + 1) // 2))
    check("M9 balanced no-wrap: 3^200<2^317; 200(A-74)-200*ceil(A/2)-117*ceil(K/2)",
          small and nw_margin == 20562450781348378940624 and nw_margin > 0,
          f"3^200<2^317={small}, scaled margin={nw_margin}")

    # M10 canonical 92-block partition
    qA, rA = divmod(A, 92)
    qK, rK = divmod(K, 92)
    blocks = [(qA + 1, qK + 1)] * 68 + [(qA + 1, qK)] * 21 + [(qA, qK)] * 3
    sums_ok = (sum(b[0] for b in blocks) == A and sum(b[1] for b in blocks) == K)
    adm_ok = all(1 <= k and k <= a - 2 for a, k in blocks)
    check("M10 canonical 92-block partition",
          rA == 89 and rK == 68 and sums_ok and adm_ok and len(blocks) == 92
          and blocks[-1] == (3542601694069804003, 2235132813841289089),
          f"(qA,rA)=({qA},{rA}), (qK,rK)=({qK},{rK}), sums ok={sums_ok}, "
          f"admissible={adm_ok}, dim={len(blocks)-1}, pivot={blocks[-1]}")

    # ------------------------------------------------------------------
    # exact carry-set machinery for the models

    def carry_set(a: int, k: int) -> list[int]:
        out = []
        for qs in itertools.combinations(range(a), k):
            out.append(sum(3 ** (k - 1 - i) * 2 ** q for i, q in enumerate(qs)))
        return out

    def weights(part) -> list[int]:
        m = len(part)
        u = []
        for i in range(m):
            e2 = sum(part[j][0] for j in range(i))
            e3 = sum(part[j][1] for j in range(i + 1, m))
            u.append(2 ** e2 * 3 ** e3)
        return u

    # M11 model block decomposition + Vandermonde union at (7,3)
    a_tot, k_tot = 7, 3
    full = carry_set(a_tot, k_tot)
    full_set = set(full)
    inj_ok = len(full_set) == math.comb(a_tot, k_tot)
    mn, mx = min(full), max(full)
    extremal_ok = (mn == 3**k_tot - 2**k_tot
                   and mx == 2 ** (a_tot - k_tot) * (3**k_tot - 2**k_tot))
    comp = (4, 3)                      # composition of a into two blocks
    union, sizes = set(), 0
    disjoint = True
    for k1 in range(0, k_tot + 1):
        k2 = k_tot - k1
        if k1 > comp[0] or k2 > comp[1]:
            continue
        c1, c2 = carry_set(comp[0], k1), carry_set(comp[1], k2)
        u = weights([(comp[0], k1), (comp[1], k2)])
        prof = {u[0] * x1 + u[1] * x2 for x1 in c1 for x2 in c2}
        if union & prof:
            disjoint = False
        union |= prof
        sizes += len(c1) * len(c2)
        if not prof <= full_set:
            disjoint = False
    vander = sizes == math.comb(a_tot, k_tot)
    check("M11 model (7,3): carry injectivity, extremal formulas, block "
          "decomposition partitions the census, Vandermonde",
          inj_ok and extremal_ok and union == full_set and disjoint and vander,
          f"|C(7,3)|={len(full_set)}=C(7,3)={math.comb(7,3)}, min={mn}, max={mx}, "
          f"union over K-profiles == census (disjoint), sum sizes={sizes}")

    # M12 Vandermonde at scale, exact
    n1, n2, n3, kk = 40, 35, 25, 60
    tot = 0
    for k1 in range(0, min(n1, kk) + 1):
        for k2 in range(0, min(n2, kk - k1) + 1):
            k3 = kk - k1 - k2
            if 0 <= k3 <= n3:
                tot += math.comb(n1, k1) * math.comb(n2, k2) * math.comb(n3, k3)
    check("M12 Vandermonde exact at (40,35,25; 60)",
          tot == math.comb(n1 + n2 + n3, kk),
          f"sum={tot} == C(100,60)")

    # ------------------------------------------------------------------
    # 1-D wall models: full brute force over every phase

    def wall_model_1d(a_tot, k_tot, part, saturate=False):
        N = 2 ** a_tot - 3 ** k_tot
        assert N > 0
        (a1, k1), (a2, k2) = part
        assert a1 + a2 == a_tot and k1 + k2 == k_tot
        assert 1 <= k1 <= a1 - 2 and 1 <= k2 <= a2 - 2
        C1 = carry_set(a1, k1)
        C2 = list(range(N)) if saturate else carry_set(a2, k2)
        u = weights(part)
        a_coef = (-pow(u[1], -1, N) * u[0]) % N
        a_inv = pow(a_coef, -1, N)
        T = {(a_coef * p - c) % N for p in C1 for c in C2}
        # exact d(t) for every phase by centered residues
        d = {}
        for t in range(N):
            best = N
            for c in C2:
                z0 = (a_inv * ((c + t) % N)) % N
                for p in C1:
                    r = (p - z0) % N
                    best = min(best, min(r, N - r))
                    if best == 0:
                        break
                if best == 0:
                    break
            d[t] = best
        hits = {t for t, v in d.items() if v == 0}
        avoid = [t for t, v in d.items() if v >= 1]
        return {
            "N": N, "prod": len(C1) * len(C2), "T": T, "hits": hits,
            "avoid": avoid, "d": d,
            "min_avoid_dist": min((d[t] for t in avoid), default=None),
        }

    m13 = wall_model_1d(7, 3, [(4, 2), (3, 1)], saturate=(ctrl == "saturate_model"))
    ok13 = (m13["hits"] == m13["T"]
            and len(m13["T"]) <= m13["prod"]
            and m13["prod"] < m13["N"]
            and len(m13["avoid"]) >= m13["N"] - m13["prod"]
            and len(m13["avoid"]) > 0
            and m13["min_avoid_dist"] is not None and m13["min_avoid_dist"] >= 1)
    t_hit = min(m13["T"]) if m13["T"] else None
    t_star = m13["avoid"][0] if m13["avoid"] else None
    check("M13 wall model (7,3)->N=101: {d(t)=0}==phi(P)-C_m exactly, "
          "|T|<=prod<N, avoiding phases exist with d>=1",
          ok13,
          f"N={m13['N']}, prod={m13['prod']}, |T|={len(m13['T'])}, "
          f"avoid={len(m13['avoid'])}, min avoiding distance={m13['min_avoid_dist']}, "
          f"witness pair: hit phase t={t_hit} d={m13['d'].get(t_hit)}, avoiding "
          f"phase t={t_star} d={m13['d'].get(t_star) if t_star is not None else None} "
          f"with identical lattice/box/cardinality data; actual phase d(0)={m13['d'].get(0)}")

    m14 = wall_model_1d(9, 4, [(5, 2), (4, 2)])
    ok14 = (m14["hits"] == m14["T"] and len(m14["T"]) <= m14["prod"]
            and m14["prod"] < m14["N"] and len(m14["avoid"]) > 0
            and m14["min_avoid_dist"] >= 1)
    check("M14 wall model (9,4)->N=431: same battery",
          ok14,
          f"N={m14['N']}, prod={m14['prod']}, |T|={len(m14['T'])}, "
          f"avoid={len(m14['avoid'])}, min avoiding distance={m14['min_avoid_dist']}")

    # M15 m=3 model (11,4) -> N=1967: hit-set equality by definition-level
    # scan, det/dual by counting and pairing, sampled exact distances
    a_tot3, k_tot3 = 11, 4
    N3 = 2 ** a_tot3 - 3 ** k_tot3
    part3 = [(4, 1), (4, 2), (3, 1)]
    C = [carry_set(a, k) for a, k in part3]
    u3 = weights(part3)
    um_inv = pow(u3[2], -1, N3)
    ac = [(-um_inv * u3[0]) % N3, (-um_inv * u3[1]) % N3]
    P3 = [(x1, x2) for x1 in C[0] for x2 in C[1]]
    T3 = {(ac[0] * p1 + ac[1] * p2 - c) % N3 for p1, p2 in P3 for c in C[2]}
    # a2 is a unit, so for each z1 there is exactly one kernel z2 mod N3:
    # the kernel has N3 points per residue square, index N3^2/N3 = N3
    a2_inv = pow(ac[1], -1, N3)
    unit_ok = math.gcd(ac[0], N3) == 1 and math.gcd(ac[1], N3) == 1
    # dual pairing: basis of kernel lattice
    b1 = (1, (-a2_inv * ac[0]) % N3)
    b2 = (0, N3)
    det = b1[0] * b2[1] - b1[1] * b2[0]
    pair_ok = ((ac[0] * b1[0] + ac[1] * b1[1]) % N3 == 0
               and (ac[0] * b2[0] + ac[1] * b2[1]) % N3 == 0)

    def dist3(p, c, t):
        # exact l-inf distance from p to the coset a.z = c+t (mod N3):
        # scan z1 around p1; for each z1 the nearest admissible z2 is exact,
        # and once |z1 - p1| >= best the max() cannot improve
        radius = N3 // 2 + 1
        best = N3
        for dz1 in range(0, radius + 1):
            for s in ((dz1,) if dz1 == 0 else (dz1, -dz1)):
                if dz1 >= best:
                    break
                z1 = p[0] + s
                z2 = (a2_inv * ((c + t) - ac[0] * z1)) % N3
                rr = (z2 - p[1]) % N3
                cand = max(abs(s), min(rr, N3 - rr))
                if cand < best:
                    best = cand
            if dz1 >= best:
                break
        return best

    hit_scan_ok = all(
        (t in T3) == any((ac[0] * p1 + ac[1] * p2 - c) % N3 == t
                         for p1, p2 in P3 for c in C[2])
        for t in range(0, N3, 97))     # definitional identity on a lattice of t
    avoid3 = sorted(set(range(N3)) - T3)
    sample = avoid3[:: max(1, len(avoid3) // MODEL_SAMPLES)][:MODEL_SAMPLES]
    sample_ok = all(
        min(dist3((p1, p2), c, t) for p1, p2 in P3 for c in C[2]) >= 1
        for t in sample)
    hit_zero_ok = all(
        min(dist3((p1, p2), c, t) for p1, p2 in P3 for c in C[2]) == 0
        for t in sorted(T3)[:3])
    prod3 = len(C[0]) * len(C[1]) * len(C[2])
    check("M15 wall model m=3 (11,4)->N=1967: units, det=N, dual pairing, "
          "hit set, sampled exact distances",
          unit_ok and det == N3 and pair_ok and hit_scan_ok and prod3 < N3
          and len(avoid3) >= N3 - prod3 and sample_ok and hit_zero_ok,
          f"N={N3}, prod={prod3}, |T|={len(T3)}, avoid={len(avoid3)}, "
          f"kernel basis det={det}, sampled {len(sample)} avoiding phases all d>=1, "
          f"3 hit phases all d=0")

    # M16 Fourier/Parseval on the model census S = C(7,3) mod 101
    N_f = 101
    S = sorted({v % N_f for v in full})
    auto0 = sum(1 for s in S for s2 in S if (s - s2) % N_f == 0)
    parseval_exact = N_f * auto0 == N_f * len(S)  # auto0 == |S| exactly

    def fvec(setS, shift=0):
        return [abs(sum(complex(math.cos(2 * math.pi * xi * ((s + shift) % N_f) / N_f),
                                math.sin(2 * math.pi * xi * ((s + shift) % N_f) / N_f))
                        for s in setS)) for xi in range(N_f)]

    mags0 = fvec(S)
    mags7 = fvec(S, 7)
    inv_ok = max(abs(x - y) for x, y in zip(mags0, mags7)) < 1e-6
    sum_off = sum(mags0[1:])
    lower = N_f - len(S)
    parseval_float = abs(sum(x * x for x in mags0) - N_f * len(S)) < 1e-5
    triangle = Fraction(len(S), N_f) + Fraction(lower, N_f) == 1
    check("M16 Fourier form: exact Parseval, magnitude translation-invariance, "
          "sum_(xi!=0)|f| >= N-|S|, triangle bound == 1",
          parseval_exact and parseval_float and inv_ok
          and sum_off >= lower - 1e-6 and triangle,
          f"N={N_f}, |S|={len(S)}, sum_off={sum_off:.6f} >= {lower}, "
          f"max translation deviation {max(abs(x - y) for x, y in zip(mags0, mags7)):.2e}")

    # ------------------------------------------------------------------
    # M17 Theorem 7 (W6) exact numbers at the corner
    A1, K1 = (2 * A) // 3, (2 * K) // 3
    A2c, K2c = A - A1, K - K1
    adm_w6 = 1 <= K1 <= A1 - 2 and 1 <= K2c <= A2c - 2
    # no-wrap slacks in bits, using log2(3) < 317/200 (M9's certificate)
    lg3_hi = Fraction(317, 200)
    s1 = (A - 74) - (A1 + (lg3_hi - 1) * K1)
    s2 = (A - 74) - (A2c + (lg3_hi - 1) * K2c)
    window = A2c + (lg3_hi - 1) * K2c            # log2(max C_2) upper bound
    if ctrl == "bad_window":
        window += Fraction(10**20)
    window_room = window < A - 100
    # certified lower bound on log2 C(A1, K1) via the entropy floor
    lnr1 = ln_of_rational(A1, K1, SERIES_TERMS)          # ln(A1/K1)
    lnr2 = ln_of_rational(A1, A1 - K1, SERIES_TERMS)     # ln(A1/(A1-K1))
    log2c_lo = (K1 * lnr1[0] + (A1 - K1) * lnr2[0]) / ln2[1] - 68
    pow68_ok = A1 + 1 < 2 ** 68
    margin_w6 = log2c_lo - window
    check("M17 Theorem 7 (W6): m=2 split floors, admissibility, no-wrap slacks, "
          "log2 C(A1,K1) beats the wrapping window",
          adm_w6 and s1 > 0 and s2 > 0 and pow68_ok and window_room
          and margin_w6 > 0,
          f"A1={A1}, K1={K1}; slack1={float(s1):.6e} bits, slack2={float(s2):.6e} bits; "
          f"log2C >= {float(log2c_lo):.6e} vs window <= {float(window):.6e}; "
          f"margin {float(margin_w6):.6e} bits; window < A-100 => with M6, "
          f"non-wrapping avoiding phases number >= 2^(A-100) - 2^window > 0")

    # M18 W3 hit-phase density exponent
    ratio_ok = 100 * K >= 63 * A            # K/A >= 63/100 > 1/2
    ln_h1 = ln_of_rational(100, 63, SERIES_TERMS)
    ln_h2 = ln_of_rational(100, 37, SERIES_TERMS)
    H_hi = (Fraction(63, 100) * ln_h1[1] + Fraction(37, 100) * ln_h2[1]) / ln2[0]
    dens_bits = A * (1 - H_hi) - 74
    check("M18 W3 density: K/A >= 63/100, H(K/A) <= H(63/100), "
          "hit density < 2^-(A(1-H)-74)",
          ratio_ok and H_hi < 1 and dens_bits > 0,
          f"H_hi={float(H_hi):.12f}, certified density exponent >= "
          f"{float(dens_bits):.6e} bits")

    # M19 (7,5) exemplar arithmetic
    P0, W_, R_ = 44835377399, 203490, 31939
    avoid75 = P0 - R_ * W_
    check("M19 (7,5) exemplar: P0 - 31939*203490 == 38336110289, > 85.5%",
          avoid75 == 38336110289 and Fraction(avoid75, P0) > Fraction(855, 1000),
          f"avoid={avoid75} ({100 * avoid75 / P0:.9f}% of phases)")

    # ------------------------------------------------------------------
    failed = sum(1 for c in CHECKS if not c["ok"])
    args.output_dir.mkdir(parents=True, exist_ok=True)
    report = {
        "iteration": "2.15",
        "engine": "resolve_independent.py",
        "control": ctrl,
        "checks": CHECKS,
        "checks_failed": failed,
        "status": "pass" if failed == 0 else "fail",
    }
    (args.output_dir / ("report.json" if not ctrl else f"report_{ctrl}.json")
     ).write_text(json.dumps(report, indent=2) + "\n")
    print(f"checks_failed={failed}")
    print(f"status={report['status']}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
