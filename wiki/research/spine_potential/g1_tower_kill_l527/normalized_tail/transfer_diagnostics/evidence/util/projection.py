"""Exact complete-source projections; finite tests, no cofinality inference."""

from __future__ import annotations

from fractions import Fraction
from math import comb, gcd, lcm

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat
from util.adaptive import nullspace_rows
from util.common import verify


def val(n):
    n = abs(int(n))
    if not n:
        raise ArithmeticError('zero value')
    return (n & -n).bit_length() - 1


def depth(j, tape):
    if tape == 'cycle':
        return 1
    return 1 + (j + 2) // 3 + (j.bit_count() % 2 if tape == 'thue' else 0)


def bank(precision, tape, a, eta):
    modulus = 1 << precision
    rho, p, j = (0, 0, 0)
    while j + p < precision:
        rho -= eta * (1 << j + p) * pow(a, -p - 1, modulus)
        j += 1
        p += depth(j, tape)
    return rho % modulus


def evaluate(cs, x, modulus):
    out = 0
    for c in reversed(cs):
        out = (out * x + c) % modulus
    return out


def integer_basis(rows, dim):
    matrix = fmpz_mat(rows)
    hermite, change = matrix.hnf(transform=True)
    verify(change * matrix == hermite, 'projection: change * matrix == hermite')
    basis = [
        [int(hermite[i, j]) for j in range(dim)]
        for i in range(hermite.nrows())
        if any((hermite[i, j] for j in range(dim)))
    ]
    return basis


def rounded(target, basis):
    coordinates = fmpq_mat([target]) * fmpq_mat(basis).inv()
    z = [round(Fraction(int(c.p), int(c.q))) for c in coordinates.entries()]
    return [
        target[j] - sum((z[i] * basis[i][j] for i in range(len(basis))))
        for j in range(len(target))
    ]


def coset(records, rho, precision):
    dim = len(records[0][1])
    ambient = integer_basis([cs for _, cs in records], dim)
    if len(ambient) != dim:
        return dict(coefficient_rank=len(ambient), dimension=dim)
    sigma = val(fmpz_mat(ambient).det())
    jets = []
    for k in range(dim):
        values = [
            evaluate([comb(i, k) * p[i] for i in range(k, dim)], rho, 1 << precision)
            for _, p in records
        ]
        jets.append(min((val(x) for x in values if x)))
    defect = sigma - sum(jets)
    verify(defect >= 0, 'projection: defect >= 0')
    saturated = integer_basis(
        ambient
        + [[int(i == j) * (1 << sigma) for j in range(dim)] for i in range(dim)],
        dim,
    )
    verify(
        abs(fmpz_mat(saturated).det()) == 1 << sigma,
        'projection: abs(fmpz_mat(saturated).det()) == 1 << sigma',
    )
    original_inverse = fmpq_mat(ambient).inv()
    lift_coordinates = fmpq_mat(saturated) * original_inverse
    verify(
        all((int(c.q) % 2 for c in lift_coordinates.entries())),
        'projection: all((int(c.q) % 2 for c in lift_coordinates.entries()))',
    )
    exponent, target = min(records, key=lambda x: x[0])
    modulus = 1 << exponent + 1
    verify(
        evaluate(target, rho, modulus) == 1 << exponent,
        'projection: evaluate(target, rho, modulus) == 1 << exponent',
    )
    generators = [[2 * c for c in target]]
    for row in saturated:
        value = evaluate(row, rho, modulus)
        verify(value % (1 << exponent) == 0, 'projection: value % (1 << exponent) == 0')
        generators.append([x - (value >> exponent) * y for x, y in zip(row, target)])
    kernel = integer_basis(generators, dim)
    verify(
        abs(fmpz_mat(kernel).det()) == 1 << sigma + 1,
        'projection: abs(fmpz_mat(kernel).det()) == 1 << sigma + 1',
    )
    red, change = fmpz_mat(kernel).lll(transform=True)
    verify(
        change * fmpz_mat(kernel) == red and abs(change.det()) == 1,
        'projection: change * fmpz_mat(kernel) == red and abs(change.det()) == 1',
    )
    basis = [[int(red[i, j]) for j in range(dim)] for i in range(dim)]
    result = rounded(target, basis)
    radius2 = sum((sum(map(abs, row)) for row in basis))
    verify(
        2 * sum(map(abs, result)) <= radius2,
        'projection: 2 * sum(map(abs, result)) <= radius2',
    )
    verify(
        evaluate(result, rho, modulus) == 1 << exponent,
        'projection: evaluate(result, rho, modulus) == 1 << exponent',
    )
    coordinates = (
        fmpq_mat([[x - y for x, y in zip(result, target)]]) * fmpq_mat(kernel).inv()
    )
    verify(
        all((c.q == 1 for c in coordinates.entries())),
        'projection: all((c.q == 1 for c in coordinates.entries()))',
    )
    content = gcd(*result)
    primitive = [c // content for c in result]
    value = val(evaluate(primitive, rho, 1 << precision))
    verify(
        value == exponent - val(content), 'projection: value == exponent - val(content)'
    )
    height = sum(map(abs, primitive)).bit_length()
    return dict(
        coefficient_rank=dim,
        E=exponent,
        sigma=sigma,
        jets=jets,
        defect=defect,
        V=value,
        H=height,
        margin=value - height,
        cover_margin=exponent + 1 - radius2.bit_length(),
        original_bank_one_zero=sum(primitive) == 0,
    )


def primitive_pencil(slopes, constants, columns):
    h = slopes.nrows()
    A = fmpq_mat([[slopes[i, j] for j in columns] for i in range(h)])
    C = fmpq_mat([[constants[i, j] for j in columns] for i in range(h)])
    determinant = A.det()
    if determinant:
        polynomial = (-A.solve(C)).charpoly() * determinant
    else:
        values = [(A * k + C).det() for k in range(h + 1)]
        polynomial, basis, x = (fmpq_poly(0), fmpq_poly(1), fmpq_poly([0, 1]))
        for k in range(h + 1):
            polynomial += values[0] * basis
            values = [y - x for x, y in zip(values, values[1:])]
            basis = basis * (x - k) / (k + 1)
    verify(
        polynomial(h + 1) == (A * (h + 1) + C).det(),
        'projection: polynomial(h + 1) == (A * (h + 1) + C).det()',
    )
    if not polynomial:
        return None
    denominator = lcm(*(int(c.q) for c in polynomial))
    cs = [int(c * denominator) for c in polynomial]
    content = gcd(*cs)
    cs = [c // content for c in cs]
    return cs + [0] * (h + 1 - len(cs))


def run(n, tape='thue', a=3, eta=1, source_length=3, translation=0):
    h = (n + 2) // 3
    nr = n + h
    q = fmpq(a, 2)
    last = 3 * nr + n - 1
    slopes, constants = ([fmpq(-a)], [fmpq(-eta)])
    for j in range(1, last + 1):
        factor = q ** depth(j, tape) / 2
        slopes.append(factor * slopes[-1])
        constants.append(factor * constants[-1] - eta)
    source = []
    for i in range(1, nr + 1):
        row = []
        for c in range(n):
            j = 3 * i + c
            total, factor = (fmpq(0), fmpq(1))
            for k in range(source_length):
                total += eta * factor
                factor *= q ** depth(j - k, tape) / 2
            if source_length == 3:
                verify(
                    constants[j] == factor * constants[j - 3] - total,
                    'projection: constants[j] == factor * constants[j - 3] - total',
                )
                verify(
                    slopes[j] == factor * slopes[j - 3],
                    'projection: slopes[j] == factor * slopes[j - 3]',
                )
            row.append(total)
        source.append(row)
    rank, vectors = nullspace_rows(fmpq_mat(list(zip(*source))))
    verify(len(vectors) >= h, 'projection: len(vectors) >= h')
    U = fmpq_mat(vectors[-h:])
    verify(
        not any((U * fmpq_mat(source)).entries()),
        'projection: not any((U * fmpq_mat(source)).entries())',
    )
    A = U * fmpq_mat([[slopes[3 * i + c] for c in range(n)] for i in range(1, nr + 1)])
    C = U * fmpq_mat(
        [[constants[3 * i + c] for c in range(n)] for i in range(1, nr + 1)]
    )
    first = tuple(range(h))
    sets = [first] + [
        tuple(sorted(set(first) - {i} | {j})) for i in first for j in range(h, n)
    ]
    polynomials = [
        p for cols in sets if (p := primitive_pencil(A, C, cols)) is not None
    ]
    if not polynomials:
        return dict(
            n=n,
            h=h,
            tape=tape,
            a=a,
            eta=eta,
            source_rank=rank,
            source_kernel_dimension=len(vectors),
            polynomials=0,
            all_projected_minors_identically_zero=True,
        )
        return
    precision = max(
        8 * n**3 + 1024,
        2 * max((sum(map(abs, p)).bit_length() for p in polynomials)) + 512,
    )
    rho = bank(precision, tape, a, eta)
    values = [evaluate(p, rho, 1 << precision) for p in polynomials]
    if not all(values):
        verify(
            tape == 'cycle' and a == 3 and (rho == eta % (1 << precision)),
            "projection: tape == 'cycle' and a == 3 and (rho == eta % (1 << precision))",
        )
        verify(
            all((sum((c * eta**j for j, c in enumerate(p))) == 0 for p in polynomials)),
            'projection: all((sum((c * eta ** j for j, c in enumerate(p))) == 0 for p in polynomials))',
        )
        return dict(
            n=n,
            h=h,
            tape=tape,
            a=a,
            eta=eta,
            source_rank=rank,
            polynomials=len(polynomials),
            exact_cycle_bank=eta,
            all_polynomials_vanish_at_cycle_bank=True,
        )
        return
    records = [(val(v), p) for v, p in zip(values, polynomials)]
    best = max(
        (
            (v - sum(map(abs, p)).bit_length(), v, sum(map(abs, p)).bit_length())
            for v, p in records
        )
    )
    out = dict(
        n=n,
        h=h,
        tape=tape,
        a=a,
        eta=eta,
        source_length=source_length,
        source_rank=rank,
        source_kernel_dimension=len(vectors),
        polynomials=len(polynomials),
        individual_margin=best[0],
        individual_V=best[1],
        individual_H=best[2],
        coset=coset(records, rho, precision),
    )
    if translation:
        exponent = min((v for v, _ in records))
        shift = rho % (1 << exponent + 1) - 1
        translated = []
        for v, p in records:
            translated.append(
                (
                    v,
                    [
                        sum(
                            (
                                comb(j, k) * p[j] * shift ** (j - k)
                                for j in range(k, h + 1)
                            )
                        )
                        for k in range(h + 1)
                    ],
                )
            )
        verify(
            all((gcd(*p) == 1 for _, p in translated)),
            'projection: all((gcd(*p) == 1 for _, p in translated))',
        )
        new_bank = (rho - shift) % (1 << precision)
        verify(
            new_bank % (1 << exponent + 1) == 1,
            'projection: new_bank % (1 << exponent + 1) == 1',
        )
        verify(
            all(
                (
                    evaluate(p, new_bank, 1 << precision)
                    == evaluate(old, rho, 1 << precision)
                    for (_, p), (_, old) in zip(translated, records)
                )
            ),
            'projection: all((evaluate(p, new_bank, 1 << precision) == evaluate(old, rho, 1 << precision) for (_, p), (_, old) in zip(translated, records)))',
        )
        translated_result = coset(translated, new_bank, precision)
        verify(
            translated_result['E'] == out['coset']['E'],
            "projection: translated_result['E'] == out['coset']['E']",
        )
        verify(
            translated_result['sigma'] == out['coset']['sigma'],
            "projection: translated_result['sigma'] == out['coset']['sigma']",
        )
        verify(
            translated_result['jets'] == out['coset']['jets'],
            "projection: translated_result['jets'] == out['coset']['jets']",
        )
        verify(
            translated_result['margin'] <= 0,
            "projection: translated_result['margin'] <= 0",
        )
        c_shift = [b + shift * s for b, s in zip(constants, slopes)]
        verify(
            c_shift[0] == -eta - a * shift, 'projection: c_shift[0] == -eta - a * shift'
        )
        verify(
            all(
                (
                    c_shift[j] == q ** depth(j, tape) / 2 * c_shift[j - 1] - eta
                    for j in range(1, last + 1)
                )
            ),
            'projection: all((c_shift[j] == q ** depth(j, tape) / 2 * c_shift[j - 1] - eta for j in range(1, last + 1)))',
        )
        out['translated_source_control'] = dict(
            shift_bits=shift.bit_length(),
            initial_constant_changed=True,
            integer_test_bank=1,
            **translated_result,
        )
    return out
