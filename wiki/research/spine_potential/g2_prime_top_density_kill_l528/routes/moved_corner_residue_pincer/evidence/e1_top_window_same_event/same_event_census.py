#!/usr/bin/env python3
"""The exact repaired same-event statement, and its witnesses.

Claim under test (derived from A1 alone):

  R_j = q_j - 1  (A1's top-window boundary)
    <=>  3^{D_j} | c_j + 2^{N_j}
    <=>  g := Gamma_j + 2^{-rho_j} is a positive integer
    <=>  |Gamma_j - g| = 2^{-rho_j} exactly, with g = 2^{N_j} - n_min(j)
    <=>  n_min(j) = 2^{N_j} - g,

and the strict event |Gamma_j - g| < 2^{-rho_j} for the cylinder-tied g is
IMPOSSIBLE at every prefix.  Exact integer / Fraction arithmetic.
Exit 0 iff the equivalence holds and the strict tied event fails on every
census prefix, witnesses exist, and the untied-g mutation control fires.
"""
import sys
from fractions import Fraction as F
from itertools import product


def ledger(word):
    c, D, E = 0, 0, 0
    for d, g in word:
        c = 3**d * c + 2 ** (D + E) * (3**d - 2**d)
        D += d
        E += g
    return D, D + E, c


def n_min(q, c, M):
    n = (-c * pow(q, -1, M)) % M
    return n if n else M


def census(dmax, gmax, maxlen):
    tested = 0
    equiv_ok = strict_impossible = 0
    witnesses = []
    for L in range(1, maxlen + 1):
        for ds in product(range(1, dmax + 1), repeat=L):
            for gs in product(range(1, gmax + 1), repeat=L):
                word = list(zip(ds, gs))
                D, N, c = ledger(word)
                q, M = 3**D, 2**N
                R = (c * pow(M, -1, q)) % q
                nm = n_min(q, c, M)
                assert R * M == q * nm + c                      # A1
                Gam, eps = F(c, q), F(M, q)
                g_tied = Gam + eps                              # (c+M)/3^D
                top = (R == q - 1)
                div = (c + M) % q == 0
                integral = g_tied.denominator == 1
                dist_is_eps = abs(Gam - g_tied) == eps
                nmin_form = (nm == M - g_tied) if integral else True
                gtop_tie = (g_tied == M - nm) if integral else True
                # the four readings must agree, and the strict event must fail
                if top == div == integral and dist_is_eps and nmin_form \
                        and gtop_tie:
                    equiv_ok += 1
                else:
                    print(f"  MISMATCH word={word} R={R} q={q} top={top} "
                          f"div={div} integral={integral}")
                # strict inequality for the cylinder-tied integer g_top
                g_top = M - nm
                if abs(F(g_top) - Gam) >= eps:
                    strict_impossible += 1
                else:
                    print(f"  STRICT EVENT FIRED word={word}")
                tested += 1
                if top:
                    witnesses.append((word, q, M, c, R, nm, Gam, eps, g_tied))
    return tested, equiv_ok, strict_impossible, witnesses


OK = True
ALL_WITNESSES = []
for dmax, gmax, maxlen in ((3, 3, 4), (4, 4, 3), (6, 2, 3)):
    t, e, s, w = census(dmax, gmax, maxlen)
    OK &= (e == t and s == t)
    ALL_WITNESSES.extend(w)
    print(f"census d<={dmax} g<={gmax} len<={maxlen}: {t} prefixes; "
          f"four-way equivalence held on {e}/{t}; "
          f"strict tied event impossible on {s}/{t}; top-window hits {len(w)}")
    for word, q, M, c, R, nm, Gam, eps, gt in w[:3]:
        print(f"    WITNESS word={word}: q=3^D={q} M=2^N={M} c={c} R={R}=q-1 "
              f"n_min={nm}")
        print(f"      Gamma={Gam}  2^-rho={eps}  g=Gamma+2^-rho={gt} "
              f"(integer: {gt.denominator == 1})")
        print(f"      |Gamma-g|={abs(Gam-gt)} == 2^-rho: {abs(Gam-gt)==eps}; "
              f"2^N-n_min={M-nm} == g: {M-nm==gt}")

# MUTATION CONTROL (untie g): replacing the tied g = Gamma + 2^-rho by the
# bare Gamma must break the equivalence on the first witness -- Gamma_j is
# never an integer (3 does not divide c_j), while the witness has top=True.
OK &= bool(ALL_WITNESSES)
if ALL_WITNESSES:
    word, q, M, c, R, nm, Gam, eps, gt = ALL_WITNESSES[0]
    mut_integral = Gam.denominator == 1
    fired = (R == q - 1) and not mut_integral
    print(f"mutation control (untied g) on witness {word}: top={R == q - 1}, "
          f"mutant integral={mut_integral} -> {'FIRES' if fired else 'SILENT'}")
    OK &= fired

print("PASS same-event census" if OK else "FAIL same-event census")
sys.exit(0 if OK else 1)
