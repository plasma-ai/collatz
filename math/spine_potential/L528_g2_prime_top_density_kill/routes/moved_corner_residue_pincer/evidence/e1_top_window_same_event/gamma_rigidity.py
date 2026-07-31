#!/usr/bin/env python3
"""The top-window event is rigid on corner words.

Corollary: on a corner word (NT: rho_j -> inf; convergent ledger),
the top-window boundary R_j = 3^{D_j}-1 occurs at infinitely many j only if
Gamma_inf := lim Gamma_j is a positive integer -- because at such j the integer
g_j = Gamma_j + 2^{-rho_j} converges to Gamma_inf, and an integer sequence with
a limit is eventually constant.

Calibrated on the constructed separator enemy (CA/CB words) and on the
periodic CA word: no top-window event occurs, and Gamma_inf sits far from Z.
Exit 0 iff zero top-window events occur on all four calibration words and
every Gamma tail sits at distance > 0.1 from the nearest integer.
"""
import sys
from fractions import Fraction as F

LETTERS = {"A": (2, 1), "B": (3, 1), "C": (4, 2)}
MACRO = {"0": ("C", "A"), "1": ("C", "B")}


def walk(code, report=()):
    word = [LETTERS[ch] for b in code for ch in MACRO[b]]
    c, D, E = 0, 0, 0
    top_hits, rows = 0, []
    Gam = F(0)
    for j, (d, g) in enumerate(word, start=1):
        c = 3**d * c + 2 ** (D + E) * (3**d - 2**d)
        D += d
        E += g
        q, M = 3**D, 2 ** (D + E)
        Gam = F(c, q)
        eps = F(M, q)
        R = (c * pow(M, -1, q)) % q
        if R == q - 1:
            top_hits += 1
        g_tied = Gam + eps
        if j in report:
            rows.append((j, float(Gam), float(eps), float(g_tied),
                         g_tied.denominator == 1))
    return Gam, eps, top_hits, rows, len(word)


OK = True
for code, label in (("0" * 40, "CA-periodic (40 macros)"),
                    ("1" * 40, "CB-periodic (40 macros)"),
                    ("01" * 20, "CACB-periodic (40 macros)"),
                    ("001010010100111111" * 2, "the 152-bit minimizer code x2")):
    Gam, eps, hits, rows, L = walk(code, report=(1, 2, 4, 10, 40, 80))
    dist = min(abs(float(Gam) - round(float(Gam))), 1.0)
    print(f"{label}: letters={L}  Gamma_j -> {float(Gam):.12f}  "
          f"2^-rho_last={float(eps):.3e}")
    print(f"   distance of Gamma_last to nearest integer: {dist:.6f}; "
          f"top-window events among all prefixes: {hits}")
    for j, G, e, gt, isint in rows:
        print(f"     j={j:3d}  Gamma={G:.9f}  2^-rho={e:.3e}  "
              f"Gamma+2^-rho={gt:.9f}  integral={isint}")
    OK &= (hits == 0 and dist > 0.1)

print("PASS gamma rigidity calibration" if OK else "FAIL gamma rigidity")
sys.exit(0 if OK else 1)
