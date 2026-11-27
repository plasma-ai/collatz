"""Exact finite checks of monomials.

Uses the shared non-removable Checker. Finite tests do not prove cofinal price escape."""

from __future__ import annotations

from flint import fmpq_mat, fmpz_mat

from .checks import ck
from .lattice import basis, positive_price, thue_components, v2
from .projection import projection


def source_image(support, coeff, j, shift=6, multiplier=3, bank=None):
    ck(
        all(
            (
                support[i] < support[i + 1] and v2(coeff[i]) < v2(coeff[i + 1])
                for i in range(len(coeff) - 1)
            )
        ),
        "all((support[i] < support[i + 1] and v2(coeff[i]) < v2(coeff[i + 1]) for i in range(len(coeff) - 1)))",
    )
    previous, here, following = support[j - 1 : j + 2]
    t = following - here
    degree = max(here, previous + t, t)
    contact = following
    ck(0 <= t <= degree < contact, "0 <= t <= degree < contact")
    ck(previous + t <= degree < here + t, "previous + t <= degree < here + t")
    u0 = multiplier ** (degree + shift)
    v0 = 2**shift * sum(
        (
            coeff[i] * 2 ** support[i] * multiplier ** (degree - support[i])
            for i in range(j + 1)
        )
    )
    u1 = multiplier ** (degree + shift - t) * 2**t
    v1 = 2 ** (shift + t) * sum(
        (
            coeff[i] * 2 ** support[i] * multiplier ** (degree - t - support[i])
            for i in range(j)
        )
    )
    raw = fmpz_mat([[u0, v0], [u1, v1]])
    exact_det = (
        -coeff[j]
        * 2 ** (shift + t + here)
        * multiplier ** (2 * degree + shift - t - here)
    )
    ck(raw.det() == exact_det, "raw.det() == exact_det")
    w = shift + following + v2(coeff[j])
    ck(v2(raw.det()) == w, "v2(raw.det()) == w")
    modulus = 1 << w
    alpha = (
        2**shift
        * sum(
            (
                coeff[i]
                * 2 ** support[i]
                * pow(multiplier, -(shift + support[i]), modulus)
                for i in range(j + 1)
            )
        )
        % modulus
    )
    ck(
        all(
            ((int(raw[i, 1]) - alpha * int(raw[i, 0])) % modulus == 0 for i in range(2))
        ),
        "all(((int(raw[i, 1]) - alpha * int(raw[i, 0])) % modulus == 0 for i in range(2)))",
    )
    extra = v2(coeff[j + 1]) - v2(coeff[j])
    test_modulus = 1 << w + extra + 4
    full_alpha = (
        sum(
            (
                c * 2 ** (p + shift) * pow(multiplier, -(p + shift), test_modulus)
                for p, c in zip(support, coeff)
                if p + shift + v2(c) < w + extra + 4
            )
        )
        % test_modulus
    )
    ck(alpha == full_alpha % modulus, "alpha == full_alpha % modulus")
    ck(
        v2((v0 - full_alpha * u0) % test_modulus) == w + extra,
        "v2((v0 - full_alpha * u0) % test_modulus) == w + extra",
    )
    ck(
        v2((v1 - full_alpha * u1) % test_modulus) == w,
        "v2((v1 - full_alpha * u1) % test_modulus) == w",
    )
    h = basis(fmpz_mat(raw.tolist() + [[modulus, 0], [0, modulus]]))
    ck(
        h == fmpz_mat([[1, alpha], [0, modulus]]),
        "h == fmpz_mat([[1, alpha], [0, modulus]])",
    )
    ck(
        all((int(x.denominator) % 2 for x in fmpq_mat(h) * fmpq_mat(raw).inv())),
        "all((int(x.denominator) % 2 for x in fmpq_mat(h) * fmpq_mat(raw).inv()))",
    )
    price, point = positive_price(alpha, modulus)
    if bank is not None:
        ck(alpha == -bank % modulus, "alpha == -bank % modulus")
        ck(modulus <= bank * price, "modulus <= bank * price")
        if bank == 8:
            ck(price == 1 << (w - 3), "seed-seven price attains the bank-eight ceiling")
    return dict(
        D=degree,
        L=contact,
        W=w,
        t=t,
        excess=0,
        H=[[str(x) for x in row] for row in h.tolist()],
        support_index=j,
        multiplier=multiplier,
        source_coefficient_order=v2(coeff[j]),
        price=str(price),
        point=list(map(str, point)),
        bank_control=bank,
    )


def run():
    out = []
    parts, full = thue_components(20000, 2)
    for multiplier in (3, 5):
        for name, c in [
            ("thue_full", full),
            ("thue_even", parts[0]),
            ("thue_odd", parts[1]),
        ]:
            support = [p for p, value in enumerate(c) if value]
            coeff = [c[p] for p in support]
            for j in (1, 2, 3, 7, 15, 31):
                rec = dict(
                    kind=name, **source_image(support, coeff, j, multiplier=multiplier)
                )
                out.append(rec)
    for j in (3, 7, 15):
        images = []
        for part in parts:
            support = [p for p, value in enumerate(part) if value]
            coeff = [part[p] for p in support]
            rec = source_image(support, coeff, j)
            images.append(rec)
        hs = [fmpz_mat([[int(x) for x in row] for row in rec["H"]]) for rec in images]
        projected, _ = projection(*hs)
        w = min((rec["W"] for rec in images))
        ck(
            projected[0, 0] == 1 and projected[1, 1] == 1 << w,
            "projected[0, 0] == 1 and projected[1, 1] == 1 << w",
        )
        modulus = 1 << w
        alpha = (
            sum(
                (
                    value * 2 ** (p + 6) * pow(3, -(p + 6), modulus)
                    for p, value in enumerate(full)
                    if value and p + 6 < w
                )
            )
            % modulus
        )
        ck(projected[0, 1] == alpha, "projected[0, 1] == alpha")
        out.append(
            dict(
                kind="thue_joint_monomial",
                component_cuts=[(x["D"], x["L"]) for x in images],
                W=w,
                excess=0,
                independent_component_contacts=True,
            )
        )
    support = [0]
    coefficients = []
    total = 0
    for j in range(40):
        g = 1 + (j * j + 2 * j) % 5
        coefficients.append(((1 << g) - 1) * (1 << total))
        total += g
        ck(1 + sum(coefficients) == 1 << total, "1 + sum(coefficients) == 1 << total")
        support.append(support[-1] + 7 + j + j.bit_count() % 2)
    for j in (1, 2, 7, 15, 31):
        out.append(
            dict(kind="literal_unequal_g", **source_image(support, coefficients, j))
        )
    support = list(range(50))
    coefficients = [1, 6, 56] + [1 << j + 3 for j in range(3, 50)]
    ck(1 + sum(coefficients[:3]) == 64, "1 + sum(coefficients[:3]) == 64")
    for j in (1, 2, 3, 7, 15, 31):
        out.append(
            dict(
                kind="seed_seven",
                **source_image(support, coefficients, j, shift=3, bank=8),
            )
        )
    return out
