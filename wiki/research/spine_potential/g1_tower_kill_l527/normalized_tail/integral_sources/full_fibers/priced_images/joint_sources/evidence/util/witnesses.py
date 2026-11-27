"""Reconstruct retained equal-value and product sources without search."""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from .checks import ck
from .equal_values import direct_lift_check, lift_component
from .lattice import thue_components, v2


def alpha_mod(coefficients: list[int], bits: int, shift: int = 6) -> int:
    """Evaluate a certified complete source prefix modulo a power of two."""
    ck(len(coefficients) >= bits, "source cutoff covers the requested precision")
    modulus = 1 << bits
    return (
        sum(
            c * 2 ** (p + shift) * pow(3, -(p + shift), modulus)
            for p, c in enumerate(coefficients)
            if c
        )
        % modulus
    )


def member(point: tuple[int, int], image: fmpz_mat) -> None:
    """Check actual membership, rather than only the scalar congruence."""
    coefficients = fmpq_mat([list(point)]) * fmpq_mat(image).inv()
    ck(all(int(x.denominator) == 1 for x in coefficients), "component image membership")


def run(records: list[dict]) -> None:
    """Replay every retained point and its exact price and source lift."""
    path = Path(__file__).resolve().parents[1] / "assets/joint_points.json"
    data = json.loads(path.read_text())
    source_records = {
        (rec["D"], rec["L"]): rec for rec in records if rec["kind"] == "product_repair"
    }
    ck(set(source_records) == {(64, 112), (187, 264)}, "declared component source cuts")
    ck(
        len(data["equal_values"]) == 2
        and len(data["products"]) == 2
        and len(data["bank_controls"]) == 3,
        "complete finite witness domain",
    )
    for rec in data["equal_values"]:
        degree, contact = rec["D"], rec["L"]
        parts, full = thue_components(max(1024, 4 * contact), 2)
        modulus = 1 << len(full)
        alpha = alpha_mod(full, len(full))
        u, v0, v1 = map(int, rec["triple"])
        ck(u > 0 and min(v0, v1) >= 0, "positive equal-value witness")
        source = source_records[degree, contact]
        for pair, component in zip(((u, v0), (u, v1)), source["components"]):
            h = fmpz_mat([[int(x) for x in row] for row in component["H"]])
            member(pair, h)
        common = gcd(u, v0 + v1)
        odd = common >> v2(common)
        order = v2((v0 + v1 - alpha * u) % modulus)
        ck(order == rec["normalised_W"] < len(full), "exact equal-value residual order")
        ck(odd == int(rec["value_odd_content"]), "entire evaluated odd content")
        price = (u + v0 + v1) // odd
        ck(price == int(rec["normalised_price"]), "equal-value full paid price")
        ck(
            (1 << order) > (1 << {64: 48, 187: 100}[degree]) * price,
            "declared equal-value saving",
        )
        direct_lift_check(parts, degree, contact, rec)
        ck(
            rec["single_source_formal_contact"] == 8,
            "joint lift does not retain old contact",
        )

    for rec in data["products"]:
        degree, contact = rec["D"], rec["L"]
        parts, full = thue_components(max(1024, 4 * contact), 2)
        alpha = alpha_mod(full, len(full))
        modulus = 1 << len(full)
        pairs = [tuple(map(int, point[:2])) for point in rec["component_points"]]
        lifts = []
        for part, pair, component in zip(
            parts, pairs, source_records[degree, contact]["components"]
        ):
            ck(pair[0] > 0 and pair[1] >= 0, "positive product component")
            member(pair, fmpz_mat([[int(x) for x in row] for row in component["H"]]))
            lifts.append(lift_component(part, degree, contact, pair))
        (u0, v0), (u1, v1) = pairs
        u, v = u0 * u1, v0 * u1 + v1 * u0
        common = gcd(u, v)
        odd = common >> v2(common)
        order = v2((v - alpha * u) % modulus)
        price = (u + v) // odd
        ck(order == rec["W"] < len(full), "actual product order includes cancellation")
        ck(
            odd == int(rec["odd_content"]) and price == int(rec["price"]),
            "complete product content and price",
        )
        ck(
            (1 << order) > (1 << {64: 12, 187: 16}[degree]) * price,
            "declared coordinated product saving",
        )
        (a0, b0), (a1, b1) = lifts
        a = 3**6 * (a0 * b1 + a1 * b0) / odd
        b = 3**6 * b0 * b1 / odd
        ck(
            all(
                int(x.denominator) % 2
                for polynomial in (a, b)
                for x in polynomial.coeffs()
            ),
            "product coefficient lift has only odd denominators",
        )
        uu = 3**6 * sum(
            b[t] * 2**t * 3 ** (2 * degree - t) for t in range(2 * degree + 1)
        )
        vv = 2**6 * sum(
            a[t] * 2**t * 3 ** (2 * degree - t) for t in range(2 * degree + 1)
        )
        ck((uu, vv) == (u // odd, v // odd), "full original-prefix product evaluations")

    for rec in data["bank_controls"]:
        w = rec["W"]
        modulus = 1 << w
        beta = sum(1 << (1 << j) for j in range(10) if (1 << j) < w)
        u, v0, v1 = map(int, rec["triple"])
        ck(u > 0 and min(v0, v1) >= 0, "positive coherent-bank triple")
        ck(
            (v0 - beta * u) % modulus == 0 and (v1 - (-8 - beta) * u) % modulus == 0,
            "coherent negative-sum component residues",
        )
        value = 8 * u + v0 + v1
        ck(
            value > 0 and v2(value) == rec["normalised_W"],
            "original bank-eight divisor",
        )
        ck((1 << v2(value)) <= 8 * (u + v0 + v1), "compatible cyclic ceiling retained")
