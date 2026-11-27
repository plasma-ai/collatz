"""Exact finite checks of projection.

Uses the shared non-removable Checker. Finite tests do not prove cofinal price escape."""

from __future__ import annotations

from math import gcd, lcm, log2

from flint import fmpq_mat, fmpz_mat, fmpz_poly

from .checks import ck
from .equal_values import lift_component
from .lattice import positive_price, thue_components, v2


def egcd(a, b):
    if not b:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - a // b * y)


def projection(h0, h1):
    p0, p1 = (int(h0[0, 0]), int(h1[0, 0]))
    r0, r1 = (int(h0[0, 1]), int(h1[0, 1]))
    m0, m1 = (int(h0[1, 1]), int(h1[1, 1]))
    p = lcm(p0, p1)
    m, x, y = egcd(m0, m1)
    r = r0 * (p // p0) + r1 * (p // p1)
    return (fmpz_mat([[p, r % m], [0, m]]), (p, r, m, x, y))


def split_point(point, h0, h1, data):
    u, v = point
    p, r, m, x, y = data
    ck(
        u % p == 0 and (v - u // p * r) % m == 0,
        "u % p == 0 and (v - u // p * r) % m == 0",
    )
    t = (v - u // p * r) // m
    v0 = u // int(h0[0, 0]) * int(h0[0, 1]) + t * x * int(h0[1, 1])
    v1 = u // int(h1[0, 0]) * int(h1[0, 1]) + t * y * int(h1[1, 1])
    ck(v0 + v1 == v, "v0 + v1 == v")
    for vv, h in ((v0, h0), (v1, h1)):
        ck(
            all(
                (
                    int(z.denominator) == 1
                    for z in fmpq_mat([[u, vv]]) * fmpq_mat(h).inv()
                )
            ),
            "all((int(z.denominator) == 1 for z in fmpq_mat([[u, vv]]) * fmpq_mat(h).inv()))",
        )
    return (u, v0, v1)


def projection_cases(records):
    for record in records:
        if record["kind"] != "product_repair":
            continue
        degree, contact = (record["D"], record["L"])
        h0, h1 = [
            fmpz_mat([[int(x) for x in row] for row in c["H"]])
            for c in record["components"]
        ]
        h, data = projection(h0, h1)
        parts, full = thue_components(max(1024, 4 * contact), 2)
        bits = len(full)
        modulus = 1 << bits
        alpha = (
            sum(
                (
                    c * 2 ** (p + 6) * pow(3, -(p + 6), modulus)
                    for p, c in enumerate(full)
                    if c
                )
            )
            % modulus
        )
        w = min((v2((int(h[i, 1]) - alpha * int(h[i, 0])) % modulus) for i in range(2)))
        price, point = positive_price(int(h[0, 1]), int(h[1, 1]), int(h[0, 0]))
        triple = split_point(point, h0, h1, data)
        a0, b0 = lift_component(parts[0], degree, contact, triple[:2])
        a1, b1 = lift_component(parts[1], degree, contact, (triple[0], triple[2]))
        a, b = (a0 + a1, b0)
        u = 3**6 * sum((b[t] * 2**t * 3 ** (degree - t) for t in range(degree + 1)))
        v = 2**6 * sum((a[t] * 2**t * 3 ** (degree - t) for t in range(degree + 1)))
        ck((u, v) == point, "(u, v) == point")
        intrinsic, intrinsic_point = positive_price(alpha % (1 << w), 1 << w)
        actual_w = v2((int(v) - alpha * int(u)) % modulus)
        ck(actual_w < bits, "actual_w < bits")
        yield dict(
            kind="signed_component_projection",
            D=degree,
            L=contact,
            component_W=[c["W"] for c in record["components"]],
            component_excess=[c["excess"] for c in record["components"]],
            H=[[str(x) for x in row] for row in h.tolist()],
            W=w,
            actual_W=actual_w,
            index_bits=v2(h.det()),
            excess=v2(h.det()) - w,
            price=str(price),
            saving=w - log2(price),
            actual_saving=actual_w - log2(price),
            intrinsic_price=str(intrinsic),
            intrinsic_point=list(map(str, intrinsic_point)),
            point=list(map(str, point)),
            signed_triple=list(map(str, triple)),
            direct_odd_coefficient_lift=True,
        )


def gaussian(r):
    row = [fmpz_poly([1])]
    for n in range(1, r + 1):
        row = [
            (row[h] if h < n else fmpz_poly([]))
            + (
                fmpz_poly([0] * (2 * (n - h)) + [1]) * row[h - 1]
                if h
                else fmpz_poly([])
            )
            for h in range(n + 1)
        ]
    return row


def homogeneous_value(p, degree):
    value, power2 = (0, 1)
    for t in range(degree + 1):
        value = 3 * value + int(p[t]) * power2
        power2 *= 2
    return value


def gaussian_content(j, r):
    ck(1 <= r and 2 * r < j, "1 <= r and 2 * r < j")

    def paired_p(ell):
        return (ell * ell + 14 * ell + 1) // 2

    b = fmpz_poly([])
    for h, coefficient in enumerate(gaussian(r)):
        b += fmpz_poly([0] * (h * (2 * j + 13 - h)) + [(-4) ** h]) * coefficient
    degree = paired_p(j - 1) + r * (r + 1)
    contact = paired_p(j + r) - r * (r + 1)
    expected_w = contact + j + r + 6
    cutoff = expected_w + 100
    parts, thue = thue_components(cutoff, 2)
    paired = [0] * cutoff
    ell = 0
    while paired_p(ell) < cutoff:
        paired[paired_p(ell)] = 1 << ell
        ell += 1
    for label, c in [("paired", paired), ("odd_quadratic", parts[1]), ("thue", thue)]:
        product = b * fmpz_poly(c)
        a = fmpz_poly([product[t] for t in range(degree + 1)])
        u = 3**6 * homogeneous_value(b, degree)
        v = 2**6 * homogeneous_value(a, degree)
        ck(u > 0 and v > 0 and (u % 2 == 1), "u > 0 and v > 0 and (u % 2 == 1)")
        bits = cutoff
        modulus = 1 << bits
        alpha = (
            sum(
                (
                    value * 2 ** (p + 6) * pow(3, -(p + 6), modulus)
                    for p, value in enumerate(c)
                    if value
                )
            )
            % modulus
        )
        w = v2((v - alpha * u) % modulus)
        ck(w < bits, "w < bits")
        if label == "paired":
            ck(
                all((product[t] == 0 for t in range(degree + 1, contact))),
                "all((product[t] == 0 for t in range(degree + 1, contact)))",
            )
            ck(w == expected_w, "w == expected_w")
        common = gcd(u, v)
        ck(common % 2, "common % 2")
        price = (u + v) // common
        ck(price > 1 << w, "price > 1 << w")
        yield dict(
            kind="gaussian_value_content",
            source=label,
            j=j,
            r=r,
            D=degree,
            W=w,
            formal_contact=next((t for t in range(degree + 1, cutoff) if product[t])),
            common_odd_bits=log2(common),
            common_odd=str(common),
            raw_price_bits=log2(u + v),
            paid_price_bits=log2(price),
            saving=w - log2(price),
        )


def run(records):
    out = []
    for rec in projection_cases(records):
        out.append(rec)
    for j, r in [(16, 4), (32, 9), (64, 18)]:
        for rec in gaussian_content(j, r):
            out.append(rec)
    return out
