#!/usr/bin/env python3
"""Keeper leg (adopted from the root countersign of relative_phase_wall).

The avoid-side epsilon certificate, re-derived by the disjoint route the
countersign states: the strengthened certificate on the card,

    Delta = 2^A - 3^K  >  2^(A-74) + 2^(A-100),

is equivalent (divide by 2^A, take logs) to

    g := A*ln2 - K*ln3  >  -ln(1 - eps)   with  eps := 2^-74 + 2^-100,

and since -ln(1-eps) < eps/(1-eps) it SUFFICES that g > eps/(1-eps).
This driver computes g with stdlib decimal at 120 digits (cross-checked
at 150 digits), compares against eps/(1-eps), and requires the ratio
g/threshold to sit in the countersign's stated bracket (~1.681). The
verifier harness's only negative control acts on the hit side; this leg
covers the avoid side. Discriminating control: --control eps73 replaces
eps by 2^-73, for which the test must FAIL (exit 1) -- g is about
0.84 * 2^-73, so a certificate one bit stronger is false.

Standard library only; deterministic; no file writes.
"""

import argparse
import sys
from decimal import Decimal, getcontext

A = 325919355854421968365
K = 205632218873398596256


def g_and_threshold(eps_exponents, prec):
    getcontext().prec = prec
    two, three = Decimal(2), Decimal(3)
    g = Decimal(A) * two.ln() - Decimal(K) * three.ln()
    eps = sum((Decimal(2) ** Decimal(-e) for e in eps_exponents), Decimal(0))
    thresh = eps / (1 - eps)
    return g, thresh


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--control", choices=["eps73"], default=None)
    args = ap.parse_args()

    eps_exponents = [73] if args.control == "eps73" else [74, 100]

    # the certificate computation at 120 digits, cross-checked at 150
    g120, t120 = g_and_threshold(eps_exponents, 120)
    g150, t150 = g_and_threshold(eps_exponents, 150)
    getcontext().prec = 150
    assert abs(g150 - g120) < Decimal("1e-60"), "precision drift on g"
    assert abs(t150 - t120) < Decimal("1e-60"), "precision drift on threshold"

    passes = g150 > t150
    ratio = g150 / t150
    print(f"g = A*ln2 - K*ln3 = {g150:.40e}")
    print(f"threshold eps/(1-eps) = {t150:.40e}  (eps exponents {eps_exponents})")
    print(f"ratio g/threshold = {ratio:.6f}")

    if args.control == "eps73":
        if passes:
            print("RPW_EPSILON_KEEPER_CONTROL_UNDETECTED: eps=2^-73 certificate passed")
            return 1
        print("RPW_EPSILON_KEEPER_CONTROL_DETECTED: eps=2^-73 certificate correctly fails")
        return 1

    assert passes, "avoid-side certificate failed: g <= eps/(1-eps)"
    assert Decimal("1.6") < ratio < Decimal("1.7"), "ratio outside the stated ~1.681 bracket"
    print("RPW_EPSILON_KEEPER_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
