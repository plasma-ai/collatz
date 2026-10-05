#!/usr/bin/env python3
"""Exact sign-site and twin-inhabitation preflight for P2."""
import json
import math
from pathlib import Path

CF = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55]


def convergents():
    out = []
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    for a in CF:
        p, q = a * pm1 + pm2, a * qm1 + qm2
        out.append((p, q))
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    return out


conv = convergents()
cells = []
for j in (5, 8, 10):
    p, q = conv[j]
    two = 1 << p
    three = 3**q
    delta = two - three
    cells.append(
        {
            "j": j,
            "p": p,
            "q": q,
            "Delta_sign": (delta > 0) - (delta < 0),
            "power_comparison": "2^p>3^q" if delta > 0 else "2^p<3^q",
            "Delta_bit_length": abs(delta).bit_length(),
            "positive_rho_implies_quotient_sign": (delta > 0) - (delta < 0),
        }
    )

# The proposed shallow conductors.
D4 = abs((1 << conv[4][0]) - 3 ** conv[4][1])
D5 = abs((1 << conv[5][0]) - 3 ** conv[5][1])
assert D4 == 7153
assert D5 == 420_491_770_248_316_829
for j in (8, 10):
    p, q = conv[j]
    Dj = (1 << p) - 3**q
    assert Dj < 0
    assert math.gcd(Dj, D4) == 1
    assert math.gcd(Dj, D5) == 1

# Pre-named 3x-1 twin control, using its positive denominator |Delta|.
twin_rho, twin_D, twin_x = 2363, 139, 17
assert twin_rho == twin_x * twin_D
twin_checks = []
for modulus in (13, D4):
    pin = twin_rho * pow(twin_D, -1, modulus) % modulus
    twin_checks.append(
        {
            "modulus": modulus,
            "pin_class": pin,
            "x0_mod_modulus": twin_x % modulus,
            "inhabited": pin == twin_x % modulus,
        }
    )
assert [x["pin_class"] for x in twin_checks] == [4, 17]
assert all(x["inhabited"] for x in twin_checks)

result = {
    "arithmetic": "Python exact integers; signs decided by explicit power comparison",
    "cells": cells,
    "shallow_conductors": {"D4_abs": D4, "D5_abs": D5},
    "twin": {
        "rho": twin_rho,
        "D_abs": twin_D,
        "x0": twin_x,
        "checks": twin_checks,
    },
    "decisive_obstruction": (
        "Both census cells j=8 and j=10 have D_j=2^p-3^q<0. "
        "For every positive carry rho(w'), rho(w')/D_j is negative, "
        "so membership of its residue class in the positive window "
        "1<=x0<=q_j q_{j+1} cannot evidence a plus-side realized-cycle exclusion."
    ),
}
out = Path(__file__).with_name("sign_preflight.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, sort_keys=True))
