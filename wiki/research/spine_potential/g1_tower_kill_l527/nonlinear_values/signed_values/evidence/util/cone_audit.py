"""Audit the cone inverse estimate with its actual hypotheses and endpoints."""

from __future__ import annotations

import math
from fractions import Fraction

from .envelope import rootfree_min
from .shared import common as c


def run():
    checked = forced = integer_forced = 0
    for nu in range(1, 13):
        modulus = 1 << nu
        radius = math.isqrt(modulus)
        for residue in range(modulus):
            norm, _ = c.cone_min(residue, modulus)
            B0 = Fraction(modulus, norm)
            best = None
            for a in range(radius + 1):
                for b in {-residue * a % modulus, -residue * a % modulus - modulus}:
                    if (a or b) and abs(b) <= radius:
                        key = (max(a, abs(b)), a, b)
                        if best is None or key < best:
                            best = key
            if not best is not None:
                raise AssertionError('exact mathematical obligation failed')
            _, a, b = best
            if not max(a, abs(b)) ** 2 <= modulus:
                raise AssertionError('exact mathematical obligation failed')
            if 4 * B0 * B0 < modulus:
                forced += 1
                if not (a > 0 and b < 0):
                    raise AssertionError('exact mathematical obligation failed')
                b = -b
                if not (1 <= min(a, b) <= B0 and max(a, b) < 2 * B0 * B0):
                    raise AssertionError('exact mathematical obligation failed')
                if not (a * residue - b) % modulus == 0:
                    raise AssertionError('exact mathematical obligation failed')
            signed_norm, _ = rootfree_min(residue, nu)
            C0 = Fraction(modulus, signed_norm)
            if modulus > 4 * C0**3:
                integer_forced += 1
                if not a > 0:
                    raise AssertionError('exact mathematical obligation failed')
                neg_b = best[2]
                if not (neg_b < 0 and -neg_b % a == 0):
                    raise AssertionError('exact mathematical obligation failed')
                N = -neg_b // a
                if not a & a - 1 == 0:
                    raise AssertionError('exact mathematical obligation failed')
                if not (a <= C0 and 1 <= N < 2 * C0 * C0):
                    raise AssertionError('exact mathematical obligation failed')
                if not (residue - N) % (modulus // a) == 0:
                    raise AssertionError('exact mathematical obligation failed')
            checked += 1
    rational_checked = 0
    for p in range(1, 22):
        for q in range(1, 22, 2):
            if math.gcd(p, q) != 1:
                continue
            H = max(p, q)
            for nu in range(1, 17):
                modulus = 1 << nu
                r = p * pow(q, -1, modulus) % modulus
                norm, _ = c.cone_min(r, modulus)
                if not Fraction(modulus, norm) <= H:
                    raise AssertionError('exact mathematical obligation failed')
                if modulus >= p * q:
                    if not norm < Fraction(modulus, H) + H:
                        raise AssertionError('exact mathematical obligation failed')
                rational_checked += 1
    return {
        'residues': checked,
        'cone_inverse_hypotheses': forced,
        'integer_trap_hypotheses': integer_forced,
        'rational_bound_cases': rational_checked,
    }
