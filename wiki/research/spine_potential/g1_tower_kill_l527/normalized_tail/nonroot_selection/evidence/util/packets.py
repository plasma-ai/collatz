"""Exact prefix-deposit repair of the two-deposit area counterfamily.

The explicit kernel and lift are independent of a lattice reduction. Logs are
diagnostics. Every source is realized by a finite word, not asserted to be an
actual orbit of one fixed positive bank.
"""

from support import check
import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path

from support import ROOT

spec = importlib.util.spec_from_file_location(
    "root_core",
    ROOT / "wiki/theory/g1_tower/L3350_root_pinned_quotient/evidence/util/core.py",
)
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)


def bits(x):
    x = F(x)
    return math.log2(abs(x.numerator)) - math.log2(x.denominator)


def empty_prefix(n, g, a=3, eta=1):
    b = 2 * ((1 << g) - 1)
    f = [0] * (2 * n + 2)
    f[n], f[n + 1] = eta, eta * b
    _, _, metric, (alpha, beta, gamma) = c.lattice(f, n, a)
    reduced = c.gauss([[a * alpha, a * beta], [0, gamma]], metric)
    chosen = reduced[0] if reduced[0][1] % a else reduced[1]
    mu2 = c.quadratic(chosen, chosen, metric)
    expected = sum(b ** (2 * j) * 4**j * a ** (2 * (n - j)) for j in range(n))
    check(mu2 == expected, "mu2 == expected")
    check(alpha * gamma == 1 << 2 * n, "alpha * gamma == 1 << 2 * n")
    print(
        json.dumps(
            dict(
                name="empty_prefix",
                n=n,
                g=g,
                a=a,
                eta=eta,
                exact_mu_bits=bits(mu2) / 2,
                normalized_mu_bits=bits(mu2) / 2 - n * math.log2(a),
            )
        ),
        flush=True,
    )


def run(n, g, a=3, eta=1, initial_gap=1):
    h = (1 << g) - 1
    A = (1 << initial_gap) - 1
    B = 1 << initial_gap
    b = 2 * B * h
    f = [0] * (2 * n + 2)
    f[1], f[n], f[n + 1] = eta * A, eta * B, eta * b
    if n >= initial_gap + 2:
        z = -b // B
        k = 1 + A * z ** (n - 1) // B
        p0 = [z**j for j in range(n)] + [0]
        p1 = [0] + [A * z**j for j in range(n - 1)] + [-B]
        p = [F(2 * A * x - a * y, k) for x, y in zip(p0, p1)]
        product = c.convolution(p, f, 2 * n)
        check(
            all((x == 0 for x in product[n + 1 :])),
            "all((x == 0 for x in product[n + 1:]))",
        )
        check(
            c.image(p, product[: n + 1], n, a)
            == (a * B * (1 << n), eta * 2 * A * B * (1 << n)),
            "c.image(p, product[:n + 1], n, a) == (a * B * (1 << n), eta * 2 * A * B * (1 << n))",
        )
        check(k % 2, "k % 2")
        norm = sum(abs(x) * 2**ell * a ** (n - ell) for ell, x in enumerate(p))
        R = -2 * z
        formula = F(
            2 * A * a**n
            + 2 * A * a * (a + R) * F(R ** (n - 1) - a ** (n - 1), R - a)
            + a * B * (1 << n),
            abs(k),
        )
        check(norm == formula, "norm == formula")
        if a == 3:
            check(norm <= 51 * B * (1 << n), "norm <= 51 * B * (1 << n)")
        norm2 = c.norm2(p, n, a)
        integer_p = [k * x for x in p]
        integer_c = c.convolution(integer_p, f, n + 1)
        endpoint = c.image(integer_p, integer_c, n, a)
        check(all(x.denominator == 1 for x in endpoint), "integer numerator image")
        endpoint_gcd = math.gcd(*(int(x) for x in endpoint))
        d = math.gcd(a, A)
        check(
            endpoint_gcd == abs(k) * (1 << (n + initial_gap)) * d,
            "full endpoint gcd independently evaluated",
        )
        modulus = 1 << (n + initial_gap + 2)
        qmod = 2 * pow(a, -1, modulus)
        bank = -sum(int(x) * pow(qmod, j, modulus) for j, x in enumerate(f)) % modulus
        primitive_value = ((a // d) * bank + 2 * eta * A // d) % modulus
        check(
            primitive_value != 0 and c.v2(primitive_value) == n + initial_gap,
            "exact selected primitive value valuation",
        )
    else:
        p = norm = norm2 = k = None
    kernel, images, metric, sat = c.lattice(f, n, a)
    alpha, beta, gamma = sat
    reduced = c.gauss([[a * alpha, a * beta], [0, gamma]], metric)
    chosen = reduced[0] if reduced[0][1] % a else reduced[1]
    mu2 = c.quadratic(chosen, chosen, metric)
    first2 = c.quadratic(reduced[0], reduced[0], metric)
    area2 = (a * alpha * gamma) ** 2 * c.fq(metric.det())
    if p is not None:
        x, y = a * B * (1 << n), eta * 2 * A * B * (1 << n)
        check(
            x % alpha == 0 and (y - x // alpha * beta) % gamma == 0,
            "x % alpha == 0 and (y - x // alpha * beta) % gamma == 0",
        )
        check(
            c.quadratic([x, y], [x, y], metric) == norm2,
            "c.quadratic([x, y], [x, y], metric) == norm2",
        )
        if y % a:
            check(mu2 <= norm2, "mu2 <= norm2")
        polys = [[int(kernel[i, j]) for j in range(n + 1)] for i in range(2)]
        cs = [c.convolution(p0, f, n + 1) for p0 in polys]
        kappa = polys[0][n] * cs[1][n] - polys[1][n] * cs[0][n]
        check(abs(c.odd(kappa)) == abs(k), "abs(c.odd(kappa)) == abs(k)")
        check(abs(kappa) == B * B * abs(k), "abs(kappa) == B * B * abs(k)")
        check(
            abs(c.hankel(f, n)) == B**n * abs(k),
            "abs(c.hankel(f, n)) == B ** n * abs(k)",
        )
        check(
            c.hankel(f, n) == (-1) ** (n * (n - 1) // 2) * eta**n * B**n * k,
            "signed full Hankel formula",
        )
        check(
            alpha * gamma == 1 << 2 * n + 2 * initial_gap,
            "alpha * gamma == 1 << 2 * n + 2 * initial_gap",
        )
        for j in range(2, n - 1):
            check(not c.hankel(f, j), "not c.hankel(f, j)")
        check(
            abs(c.hankel(f, n - 1)) == A * B ** (n - 2),
            "abs(c.hankel(f, n - 1)) == A * B ** (n - 2)",
        )
    unrestricted = c.gauss([[alpha, beta], [0, gamma]], metric)
    ufirst = unrestricted[0]
    unorm2 = c.quadratic(ufirst, ufirst, metric)
    if a == 3 and initial_gap == 2 and g == 1 and n >= 6:
        check(mu2 >= F(9, 50) * 9**n, "mu2 >= F(9, 50) * 9 ** n")
        check(norm2 / 9 <= 68**2 * 4**n, "norm2 / 9 <= 68 ** 2 * 4 ** n")
        # The divided explicit direction is (1,2) in the positive control;
        # it has no positive bank root. For eta=-1 its root is bank 2.
        check(
            c.image(
                [x / 3 for x in p], c.convolution([x / 3 for x in p], f, n + 1), n, a
            )
            == (B * (1 << n), eta * 2 * B * (1 << n)),
            "c.image([x / 3 for x in p], c.convolution([x / 3 for x in p], f, n + 1), n, a) == (B * (1 << n), eta * 2 * B * (1 << n))",
        )
    row = dict(
        n=n,
        g=g,
        a=a,
        eta=eta,
        initial_gap=initial_gap,
        image_index=alpha * gamma,
        first_image=reduced[0],
        chosen_image=chosen,
        mu_bits=bits(mu2) / 2,
        first_bits=bits(first2) / 2,
        area_bits=bits(area2) / 2,
        explicit_cost_bits=bits(norm) if norm else None,
        odd_contact_bits=bits(k) if k else None,
        raw_packet_b=b,
        unrestricted_first=ufirst,
        unrestricted_bits=bits(unorm2) / 2,
        unrestricted_same_sign=ufirst[0] * ufirst[1] >= 0,
        explicit_primitive_image=[a // math.gcd(a, A), eta * 2 * A // math.gcd(a, A)],
        explicit_even_content=n + initial_gap,
    )
    print(json.dumps(row), flush=True)


def run_all():
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        for n in (6, 12, 24, 48):
            empty_prefix(n, (3**n).bit_length() - n - 3, a, eta)
    for n in (3, 4, 6, 12, 24, 48):
        for g in (1, max(2, n // 2)):
            run(n, g)
    for a, eta in ((3, -1), (5, 1)):
        for n in (6, 12, 24):
            run(n, max(2, n // 2), a, eta)
    for initial_gap in (2, 3, 4):
        for n in (6, 12, 24):
            run(n, max(2, n // 2), initial_gap=initial_gap)
    for n in (6, 12, 24, 48, 72):
        run(n, 1, initial_gap=2)
