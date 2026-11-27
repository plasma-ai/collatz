"""Exact finite checks of equal values.

Uses the shared non-removable Checker. Finite tests do not prove cofinal price escape."""

from __future__ import annotations

from flint import fmpq_mat, fmpq_poly, fmpz_mat

from .checks import ck
from .lattice import basis, joint_kernel


def lift_component(part, degree, contact, point):
    """Reconstruct a legal coefficient source from its two evaluations."""
    k = joint_kernel([part], degree, contact)
    evals = fmpz_mat(
        [
            [
                3**6 * 2**t * 3 ** (degree - t),
                2**6
                * sum(
                    (
                        part[p] * 2 ** (p + t) * 3 ** (degree - p - t)
                        for p in range(degree - t + 1)
                    )
                ),
            ]
            for t in range(degree + 1)
        ]
    )
    raw, tr = basis(k * evals, transform=True)
    coeff = fmpq_mat([list(point)]) * fmpq_mat(raw).inv() * fmpq_mat(tr)
    row = coeff * fmpq_mat(k)
    ck(
        all((int(x.denominator) % 2 for x in row)),
        "all((int(x.denominator) % 2 for x in row))",
    )
    b = fmpq_poly(list(row))
    product = b * fmpq_poly(part)
    a = fmpq_poly([product[t] for t in range(degree + 1)])
    ck(
        all((product[t] == 0 for t in range(degree + 1, contact))),
        "all((product[t] == 0 for t in range(degree + 1, contact)))",
    )
    ck(
        row * fmpq_mat(evals) == fmpq_mat([list(point)]),
        "row * fmpq_mat(evals) == fmpq_mat([list(point)])",
    )
    return (a, b)


def direct_lift_check(parts, degree, contact, record):
    u, v0, v1 = map(int, record["triple"])
    a0, b0 = lift_component(parts[0], degree, contact, (u, v0))
    a1, b1 = lift_component(parts[1], degree, contact, (u, v1))
    q, r = divmod(b0 - b1, fmpq_poly([-2, 3]))
    ck(not r, "not r")
    ck(
        all((int(x.denominator) % 2 for x in q.coeffs())),
        "all((int(x.denominator) % 2 for x in q.coeffs()))",
    )
    odd = int(record["value_odd_content"])
    a, b = ((a0 + a1) / odd, b0 / odd)
    ck(
        all((int(x.denominator) % 2 for p in (a, b) for x in p.coeffs())),
        "all((int(x.denominator) % 2 for p in (a, b) for x in p.coeffs()))",
    )
    uu = 3**6 * sum((b[t] * 2**t * 3 ** (degree - t) for t in range(degree + 1)))
    vv = 2**6 * sum((a[t] * 2**t * 3 ** (degree - t) for t in range(degree + 1)))
    ck(
        uu == u // odd and vv == (v0 + v1) // odd,
        "uu == u // odd and vv == (v0 + v1) // odd",
    )
    total = fmpq_poly([sum((part[t] for part in parts)) for t in range(len(parts[0]))])
    residual = b * total - a
    nonzero = [t for t in range(contact) if residual[t]]
    record.update(
        direct_odd_lift=True,
        direct_legal_point=[str(uu), str(vv)],
        direct_precision=record["normalised_W"],
        common_value_kernel_factor=True,
        single_source_formal_contact=nonzero[0] if nonzero else contact,
        direct_degree=degree,
    )
