#!/usr/bin/env python3
"""RESOLVE 126.2 — independent verification of CONVERGE's (N7) two-completion
reformulation, PLUS the eventually-periodic weld to banked ground.

All arithmetic exact (Fraction / int).  No floats.

Per periodic word v (list of block depths in {1,2}, blocks = d odds + 1 even):
  P1  composed one-period affine map x -> (3^{D_P} x + K)/2^{N_P}, K > 0;
  P2  closed form Gamma_{kP} = x* (A^{-k} - 1), x* = K/(2^{N_P}-3^{D_P}),
      A^{-k} = 2^{kN_P}/3^{kD_P}, checked against direct deposit sums k<=6;
  P3  2-adic limit: v2(Gamma_{kP} + x*) = k N_P + v2(x*) exactly (S2/base);
  P4  real side: supercritical (3^{D_P} > 2^{N_P}) => Gamma increasing,
      bounded by -x*, gaps shrinking (S3 one way); subcritical => Gamma
      exceeds any bound (S3 other way);
  P5  sign dichotomy: x* < 0 iff supercritical (plus lane, S1+S4 base case);
      twin (c = -1): x*_twin = -x* > 0 iff supercritical; the [2] word gives
      the realized twin cycle value 5;
  P6  D_P = P + k2 and N_P = 2P + k2 (k2 = #depth-2 blocks), and
      3^{D_P} != 2^{N_P} (parity): periodic words are never critical.

Per eventually-periodic word w = u . v^inf:
  E1  Gamma*(w) := Gamma_u + (2^{N_u}/3^{D_u}) * (-x*(v)) — the finite-shift
      decomposition — is the 2-adic limit: v2(Gamma_m(w) - Gamma*) -> inf;
  E2  on supercritical v the SAME rational is the real limit (monotone
      increasing, gap shrinking): (CC) holds on w unconditionally;
  E3  nu(w) = -Gamma*(w) < 0 on the plus lane for EVERY supercritical tail
      tested (the kill face — matches banked L260 T2 "even eventually");
  E4  ORBIT REPLAY: nu(w), an exact rational with odd denominator, replays
      the word u . v^k letter by letter under the shortcut map on rationals
      (parity of p/q, q odd = parity of p) — the realization is literal;
  E5  exactness anchor: nu(u=[1], v=[2]) == -7, whose orbit is
      -7 -> -10 -> -5 -> -7 (word [1][2]^inf); and nu([], [1]) == 1 (the
      trivial cycle: subcritical tails CAN carry positive realizers).
"""

import argparse
import json
import sys
from fractions import Fraction


def v2_int(x):
    assert x != 0
    return (x & -x).bit_length() - 1


def v2_frac(f):
    assert f != 0
    return v2_int(f.numerator) - v2_int(f.denominator)


def block_affine(d):
    # x -> (3^d x + (3^d - 2^d)) / 2^{d+1}
    return (3 ** d, 3 ** d - 2 ** d, 2 ** (d + 1))


def compose(word):
    """Affine map of the whole word: x -> (M x + K)/E, exact integers."""
    M, K, E = 1, 0, 1
    for d in word:
        m, k, e = block_affine(d)
        # apply after: x -> (m*(M x + K)/E + k)/e = (mM x + mK + kE)/(Ee)
        M, K, E = m * M, m * K + k * E, E * e
    return M, K, E


def NDPQ(word):
    N = sum(d + 1 for d in word)
    D = sum(word)
    return N, D


def gamma_partial(word_prefix, c=1):
    """Direct deposit sum: Gamma_m = sum 2^{N_j} c (3^d - 2^d) / 3^{D_{j+1}}."""
    g = Fraction(0)
    N = 0
    D = 0
    for d in word_prefix:
        D += d
        g += Fraction(2 ** N * c * (3 ** d - 2 ** d), 3 ** D)
        N += d + 1
    return g


def rational_orbit_replay(nu, letters):
    """Replay the shortcut map on the rational nu; return True iff the
    parity word matches `letters` (1 = odd, 0 = even)."""
    x = Fraction(nu)
    for want in letters:
        assert x.denominator % 2 == 1, ("even denominator", x)
        par = x.numerator % 2
        if par != want:
            return False
        x = (3 * x + 1) / 2 if par == 1 else x / 2
    return True


def word_letters(blocks):
    out = []
    for d in blocks:
        out.extend([1] * d + [0])
    return out


def check_periodic(v, results):
    P = len(v)
    M, K, E = compose(v)
    N_P, D_P = NDPQ(v)
    assert M == 3 ** D_P and E == 2 ** N_P, ("compose consistency", v)
    assert K > 0, ("K positive", v)
    k2 = sum(1 for d in v if d == 2)
    # P6: exact coordinates and never-critical
    assert D_P == P + k2 and N_P == 2 * P + k2, ("P6 coords", v)
    assert 3 ** D_P != 2 ** N_P, ("P6 parity", v)
    supercrit = 3 ** D_P > 2 ** N_P
    xstar = Fraction(K, 2 ** N_P - 3 ** D_P)
    # P2: closed form vs direct sums
    for k in range(1, 7):
        direct = gamma_partial(v * k)
        Ainvk = Fraction(2 ** (k * N_P), 3 ** (k * D_P))
        assert direct == xstar * (Ainvk - 1), ("P2 closed form", v, k)
        # P3: exact valuation of the distance to the 2-adic limit -x*
        assert v2_frac(direct + xstar) == k * N_P + v2_frac(xstar), ("P3", v, k)
    # P4: real side
    gams = [gamma_partial(v * k) for k in range(1, 8)]
    assert all(b > a for a, b in zip(gams, gams[1:])), ("P4 increasing", v)
    if supercrit:
        assert all(g < -xstar for g in gams), ("P4 bounded", v)
        gaps = [-xstar - g for g in gams]
        assert all(b < a for a, b in zip(gaps, gaps[1:])), ("P4 gaps", v)
        # P5: sign dichotomy (plus lane)
        assert xstar < 0, ("P5 supercrit sign", v)
    else:
        # divergence past a proportional bound (near-critical words grow at
        # rate A^{-1} barely above 1, so iterate the closed form multiplicatively)
        big = 2 * abs(xstar) + 100
        Ainv = Fraction(2 ** N_P, 3 ** D_P)
        Ainvk = Ainv ** 7
        k = 7
        g = xstar * (Ainvk - 1)
        while g <= big and k < 2000:
            k += 1
            Ainvk *= Ainv
            g = xstar * (Ainvk - 1)
        assert g > big, ("P4 subcritical divergence", v, k)
        assert xstar > 0, ("P5 subcrit sign", v)
    # P5 twin: deposits scale by c=-1
    g_twin = gamma_partial(v * 3, c=-1)
    assert g_twin == -gamma_partial(v * 3), ("twin scaling", v)
    xstar_twin = -xstar
    if supercrit:
        assert xstar_twin > 0, ("P5 twin sign", v)
    if v == [2]:
        assert xstar_twin == 5, ("twin cycle value", xstar_twin)
    results["periodic"].append({
        "v": v, "supercritical": supercrit,
        "x*": [xstar.numerator, xstar.denominator], "K": K,
    })
    return xstar, supercrit


def check_eventually_periodic(u, v, xstar, supercrit, results):
    N_u, D_u = NDPQ(u)
    gamma_u = gamma_partial(u)
    gamma_star = gamma_u + Fraction(2 ** N_u, 3 ** D_u) * (-xstar)
    # E1: 2-adic convergence of the FULL word's partial sums to gamma_star
    last_v2 = -10 ** 9
    for k in range(1, 7):
        gm = gamma_partial(u + v * k)
        diff = gm - gamma_star
        assert diff != 0, ("E1 nonzero", u, v, k)
        val = v2_frac(diff)
        assert val == N_u + k * sum(d + 1 for d in v) + v2_frac(xstar), (
            "E1 valuation", u, v, k, val)
        assert val > last_v2, ("E1 growth", u, v, k)
        last_v2 = val
    nu = -gamma_star
    if supercrit:
        # E2: same rational is the real limit
        gams = [gamma_partial(u + v * k) for k in range(1, 8)]
        assert all(b > a for a, b in zip(gams, gams[1:])), ("E2 mono", u, v)
        assert all(g < gamma_star for g in gams), ("E2 bounded", u, v)
        # E3: the kill face
        assert nu < 0, ("E3 nu sign", u, v, nu)
    # E4: orbit replay of nu along u + v*4
    letters = word_letters(u + v * 4)
    assert rational_orbit_replay(nu, letters), ("E4 replay", u, v, nu)
    results["eventually_periodic"].append({
        "u": u, "v": v, "supercritical_tail": supercrit,
        "nu": [nu.numerator, nu.denominator],
        "nu_negative": nu < 0,
    })
    return nu


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    results = {"stamp": "126.2", "seat": "RESOLVE", "periodic": [],
               "eventually_periodic": []}

    # CONVERGE's nine words + two of mine
    words = [[1], [2], [1, 2], [2, 2, 1], [2, 2, 2, 1], [2, 2, 2, 2, 1],
             [2, 2, 2, 1, 1], [2] * 7 + [1] * 3, [2] * 39 + [1] * 16,
             [2, 2, 2, 2, 2, 1], [2, 1, 2, 2, 1]]
    xstars = {}
    for v in words:
        xstars[tuple(v)] = check_periodic(v, results)

    # eventually-periodic battery
    prefixes = [[], [1], [2], [1, 1], [2, 1], [1, 2, 2]]
    n_super_kills = 0
    for v in words:
        xstar, sc = xstars[tuple(v)]
        for u in prefixes:
            nu = check_eventually_periodic(u, v, xstar, sc, results)
            if sc:
                n_super_kills += 1
                assert nu < 0
    # E5 exactness anchors
    nu_17 = -(gamma_partial([1]) + Fraction(4, 3) * 5)
    assert nu_17 == -7, ("E5 nu(-7)", nu_17)
    assert rational_orbit_replay(-7, word_letters([1] + [2] * 5)), "E5 replay -7"
    x1 = xstars[(1,)][0]
    assert x1 == 1 and rational_orbit_replay(1, word_letters([1] * 6)), "E5 nu=1"

    with open(args.output, "w") as fh:
        json.dump(results, fh, indent=1)
    n_sc = sum(1 for r in results["periodic"] if r["supercritical"])
    print(f"TWO-COMPLETION RESOLVE PASS: periodic={len(results['periodic'])} "
          f"(supercritical={n_sc}) eventually_periodic="
          f"{len(results['eventually_periodic'])} supercritical_tail_kills="
          f"{n_super_kills} all_nu_negative_on_supercritical=True "
          f"anchors: nu([1],[2]^inf)=-7 nu([1]^inf)=1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
