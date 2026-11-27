"""Exact test of the critical square identity and exponent Hensel lifts.

This is a first test of a specified lift, not a new orbit census or a claim
that all growing carry selectors fail.
"""

from __future__ import annotations

import json
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'


def val(x, p=3):
    check(x, 'x')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def a_mod(e, n, s=1):
    M = 3**n
    return s * (pow(2, e, M) + (-1) ** e) * pow(pow(2, 2 * e + 1, M), -1, M) % M


def b_mod(e, n):
    return (-1) ** e * a_mod(e, n) % 3**n


def main():
    identities = 0
    lift_checks = 0
    critical_checks = 0
    image_rows = []
    for e in range(1, 401):
        for n in range(1, 25):
            M = 3**n
            a = a_mod(e, n)
            z = pow(pow(-2, e, M), -1, M)
            check(
                (1 + 8 * (-1) ** e * a - (1 + 2 * z) ** 2) % M == 0,
                '(1 + 8 * (-1) ** e * a - (1 + 2 * z) ** 2) % M == 0',
            )
            identities += 1
        if e > 1:
            r = val(e - 1)
            n = 2 + 2 * r + 1
            M = 3**n
            disc = (1 + 8 * (-1) ** e * a_mod(e, n)) % M
            check(val(disc) == 2 + 2 * r, 'val(disc) == 2 + 2 * r')
            critical_checks += 1
            for j in range(r + 1, 10):
                f = e + 2 * 3**j
                expected = 2 + j + r
                diff = (a_mod(f, expected + 1) - a_mod(e, expected + 1)) % 3 ** (
                    expected + 1
                )
                check(val(diff) == expected, 'val(diff) == expected')
                lift_checks += 1
    for j in range(10):
        f = 1 + 2 * 3**j
        expected = 2 + 2 * j
        diff = (a_mod(f, expected + 1) - a_mod(1, expected + 1)) % 3 ** (expected + 1)
        check(val(diff) == expected, 'val(diff) == expected')
        lift_checks += 1
    for n in range(2, 10):
        M = 3**n
        P = 3 ** (n - 1)
        residues = {b_mod(2 * i, n) for i in range(P)}
        square_image = {
            (9 * x * x - 1) * pow(8, -1, M) % M for x in range(3 ** (n - 2))
        }
        check(residues == square_image, 'residues == square_image')
        image_rows.append(
            dict(
                n=n,
                period_in_fixed_parity=P,
                image_size=len(residues),
                residue_density=len(residues) / M,
            )
        )
    five_checks = 0
    five_images = []

    def five(r, n):
        M = 5**n
        return (pow(4, r, M) + (-1) ** r) * pow(2 * pow(16, r, M), -1, M) % M

    for r in range(1, 201):
        for j in range(6):
            n = j + 2
            M = 5**n
            diff = (five(r + 2 * 5**j, n) - five(r, n)) % M
            check(val(diff, 5) == j + 1, 'val(diff, 5) == j + 1')
            five_checks += 1
        for n in range(1, 10):
            M = 5**n
            check(
                (64 * five(r + 2, n) - 12 * five(r + 1, n) - five(r, n)) % M == 0,
                '(64 * five(r + 2, n) - 12 * five(r + 1, n) - five(r, n)) % M == 0',
            )
            five_checks += 1
    for n in range(1, 7):
        M = 5**n
        residues = {five(2 * i, n) for i in range(5 ** (n - 1))}
        check(residues == set(range(1, M, 5)), 'residues == set(range(1, M, 5))')
        five_images.append(dict(n=n, image_size=len(residues)))
    check(five(1, 2) == 4, 'five(1, 2) == 4')
    out = dict(
        square_identities=identities,
        critical_valuation_checks=critical_checks,
        exact_lift_checks=lift_checks,
        images=image_rows,
        five_checks=five_checks,
        five_images=five_images,
        five_control_coefficient=4,
        example=dict(
            e=2,
            shift=2 * 3**3,
            f=56,
            preserved_digits=5,
            common_residue=a_mod(2, 5),
            next_digits_differ=a_mod(2, 6) != a_mod(56, 6),
        ),
    )
    (OUT / 'recurrence_lift.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out), flush=True)


if __name__ == '__main__':
    main()
