"""Normal-cut transport, positive-bank nonroot selection, and full-prefix tests.

Uses exact corpus helpers; writes diagnostics, not asymptotic claims.
"""

from support import check
import importlib.util
import json
import math
from fractions import Fraction as F

import sources as H
import packets as packet
from scope_tests import Q

c = packet.c
spec = importlib.util.spec_from_file_location(
    "source_charts",
    packet.ROOT / "wiki/theory/g1_tower/L3351_source_root_cofactors/evidence/main.py",
)
charts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(charts)


def report(name, f, clock, n, a=3, eta=1, Y=8, actual=False):
    if not c.hankel(f, n):
        print(json.dumps(dict(name=name, n=n, normal=False)), flush=True)
        return
    kernel, images, metric, (alpha, beta, gamma) = c.lattice(f, n, a)
    un = c.gauss([[alpha, beta], [0, gamma]], metric)
    guard = c.gauss([[a * alpha, a * beta], [0, gamma]], metric)
    wp = guard[0] if guard[0][1] % a else guard[1]
    w = un[0] if un[0][0] * Y + un[0][1] else un[1]
    mu2 = c.quadratic(w, w, metric)
    gp2 = c.quadratic(wp, wp, metric)
    check(mu2 <= gp2, "mu2 <= gp2")
    check(w[0] * Y + w[1], "w[0] * Y + w[1]")
    g = math.gcd(*w)
    check(c.odd(g) == 1, "c.odd(g) == 1")
    J = clock[n - 1]
    E = 2 * n + J
    Sn = sum(abs(F(x) * F(2, a) ** i) for i, x in enumerate(f[: n + 1]))
    modulus = 1 << E
    inverse = pow(a, -1, modulus)
    residue = (
        -sum(int(x) * pow(2 * inverse, i, modulus) for i, x in enumerate(f[: 2 * n]))
        % modulus
    )
    check(
        (w[0] * residue + w[1]) % modulus == 0, "(w[0] * residue + w[1]) % modulus == 0"
    )
    certificate = (1 << (2 * E)) > mu2 * (n + 1) * (abs(Y) + Sn) ** 2
    if certificate:
        check((w[0] * Y + w[1]) % modulus != 0, "(w[0] * Y + w[1]) % modulus != 0")
        check(residue != Y % modulus, "residue != Y % modulus")
    if actual:
        value = w[0] * Y + w[1]
        check(value % (1 << E) == 0, "value % (1 << E) == 0")
        check(
            1 << 2 * E <= mu2 * (n + 1) * (abs(Y) + Sn) ** 2,
            "1 << 2 * E <= mu2 * (n + 1) * (abs(Y) + Sn) ** 2",
        )
    print(
        json.dumps(
            dict(
                name=name,
                n=n,
                normal=True,
                a=a,
                eta=eta,
                Y=Y,
                J=J,
                E=E,
                first_image=un[0],
                nonroot_image=w,
                first_is_bank_root=un[0][0] * Y + un[0][1] == 0,
                first_same_sign=un[0][0] * un[0][1] >= 0,
                nonroot_bits=packet.bits(mu2) / 2,
                prime_guard_bits=packet.bits(gp2) / 2,
                nonroot_normalized_bits=packet.bits(mu2) / 2 - n * math.log2(a) - J,
                nonroot_full_margin=E
                - packet.bits(mu2) / 2
                - math.log2(n + 1) / 2
                - packet.bits(abs(Y) + Sn),
                exact_certificate=certificate,
                prefix_bank_agrees=residue == Y % modulus,
                actual=actual,
            )
        ),
        flush=True,
    )


def transport(n, g, e=1, Y=8, a=3, eta=1):
    A, B = (1 << e) - 1, 1 << e
    f = [0] * (4 * n + 4)
    f[1], f[n], f[n + 1] = eta * A, eta * B, eta * 2 * B * ((1 << g) - 1)
    actual = Y is None
    if actual:
        w = [1] + [0] * e + [1] * (n - 1) + [0] + [1] + [0] * g + [1] * (n + 3)
        modulus = 1 << len(w)
        Y = Q.bank_residue(w, len(w), a, eta)
        while Y < max(2, a - 1) or (Y - eta) % (a - 2):
            Y += modulus
        seed = (Y - eta) // (a - 2)
        check(
            Q.word_integer(seed, len(w), a, eta) == w,
            "Q.word_integer(seed, len(w), a, eta) == w",
        )
    atlas = charts.charts(f)
    roots = {}
    for k in (1, n - 1, n):
        p, mul, _, _ = c.root_polynomial(f, k, a, Y)
        roots[k] = (p, mul)
    charts.transport_checks(f, a, Y, roots)
    for k, m in ((1, n - 1), (n - 1, n)):
        check(atlas[k]["j"] == m - k, "atlas[k]['j'] == m - k")
        p, pm = roots[k]
        q, qm = roots[m]
        shifted = [F(0)] * (m - k) + [x / (1 << (m - k)) for x in p]
        correction = [x - y for x, y in zip(q, shifted)]
        old2 = c.norm2(p, k, a)
        new2 = c.norm2(q, m, a)
        h2 = c.norm2(correction, m, a)
        cross = 2 * c.dot(shifted, correction, m, a)
        check(new2 == old2 + h2 + cross, "new2 == old2 + h2 + cross")
        print(
            json.dumps(
                dict(
                    name="signed_packet_transfer",
                    n=n,
                    g=g,
                    e=e,
                    a=a,
                    eta=eta,
                    Y=Y,
                    actual_finite_prefix=actual,
                    from_cut=k,
                    to_cut=m,
                    old_root_bits=packet.bits(old2) / 2,
                    new_root_bits=packet.bits(new2) / 2,
                    correction_bits=packet.bits(h2) / 2,
                    twice_cross_sign=(cross > 0) - (cross < 0),
                    old_root_multiplier=pm,
                    new_root_multiplier=qm,
                    odd_h_next_bits=packet.bits(c.odd(c.hankel(f, m))),
                )
            ),
            flush=True,
        )


def word(blocks):
    w = []
    for d, g in blocks:
        w.extend([1] * d + [0] * g)
    return w


def extended_prefix(seed, r, n, g):
    f, clock, _ = c.orbit_source(seed, 2 * n + 2)
    f = [x if i <= r else 0 for i, x in enumerate(f)]
    J = clock[r]
    B = 1 << J
    f[n], f[n + 1] = B, 2 * B * ((1 << g) - 1)
    # Rebuild cumulative even counts directly from the exact source atoms.
    js = []
    s = 0
    for x in f:
        if x:
            check(x % (1 << s) == 0, "x % (1 << s) == 0")
            v = x // (1 << s) + 1
            check(v & v - 1 == 0, "v & v - 1 == 0")
            s += v.bit_length() - 1
        js.append(s)
    report(
        "extended_prefix_" + str(seed) + "_r" + str(r),
        f,
        js,
        n,
        Y=seed + 1,
        actual=False,
    )


def run_all():
    for n in (6, 12, 24, 48):
        transport(n, max(2, n // 2))
    for a, eta in ((3, 1), (3, -1), (5, 1)):
        for n in (6, 12, 24):
            transport(n, max(2, n // 2), Y=None, a=a, eta=eta)
    for seed, a, eta in ((27, 3, 1), (6171, 3, 1), (7, 5, 1), (17, 3, -1)):
        f, clock, _ = c.orbit_source(seed, 100, a, eta)
        for n in (8, 16, 24, 32, 48):
            report(
                "actual_" + str(a) + "_" + str(eta) + "_" + str(seed),
                f,
                clock,
                n,
                a,
                eta,
                (a - 2) * seed + eta,
                True,
            )
    for name, w, Y in (
        ("logdepth", word(H.random_blocks(7, 300, 3)), 28),
        ("balanced", word(H.balanced_blocks(3, 300)), 8),
        ("curve", Q.curve(2000), 8),
    ):
        f, clock = c.word_source(w, 100)
        for n in (16, 24, 32, 48):
            report(name, f, clock, n, Y=Y)
    for seed in (9, 27):
        for n in (16, 24, 32, 48):
            for r in (8, n // 2):
                if r < n:
                    extended_prefix(seed, r, n, max(2, n // 2))
