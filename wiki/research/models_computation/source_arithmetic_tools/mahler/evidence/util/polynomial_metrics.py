"""Complete coefficient lattices, actual half-characters, and source images."""

from __future__ import annotations

import json
import math
from fractions import Fraction as F

from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mat

from . import polynomial_images as pi
from .checks import require
from .newton_polynomials import (
    check_polynomial,
    count,
    fraction,
    load_modules,
    primitive_pair,
    raw_pair,
)


def certify_basis(
    rows: list[list[int]], n: int, d: int, J: int, D: int
) -> tuple[fmpz_mat, fmpz_mat]:
    """Check equations, full rational dimension and integral saturation."""
    A = pi.equations(n, d, J, D)
    B = fmpz_mat(rows)
    require(
        A * B.transpose() == fmpz_mat(A.nrows(), B.nrows()),
        'every retained basis equation',
    )
    require(A.rank() + B.nrows() == B.ncols(), 'complete rational coefficient kernel')
    smith = B.snf()
    require(
        all(smith[i, i] == 1 for i in range(B.nrows())), 'saturated coefficient lattice'
    )
    return A, B


def pivot_filtration(
    rows: list[list[int]], n: int, d: int, J: int, D: int
) -> tuple[int, int]:
    """Intersect the whole coefficient lattice with the binary pivot flag."""
    Y = []
    for row in rows:
        values = pi.evaluated(row, d, D)
        transformed = [
            6561**D * values[m] * pi.Z**m * 2 ** (count(J + m) - count(J + n))
            for m in range(n, d + 1)
        ]
        require(
            all(x.denominator == 1 for x in transformed), 'integral Newton flag map'
        )
        Y.append(list(map(int, transformed)))
    s = min(pi.v2(x) for row in Y for x in row if x)
    Y = [[x // 2**s for x in row] for row in Y]
    index = 0
    while not any(sum(row) % 2 for row in Y):
        require(s < 1000, 'finite pivot filtration terminates within its domain')
        for j in range(d + 1 - n):
            p = next((i for i, row in enumerate(Y) if row[j] % 2), None)
            if p is None:
                continue
            for i in range(len(rows)):
                if i != p and Y[i][j] % 2:
                    Y[i] = [x - y for x, y in zip(Y[i], Y[p])]
            Y[p] = [2 * x for x in Y[p]]
            index += 1
        require(
            all(x % 2 == 0 for row in Y for x in row),
            'complete binary-coordinate intersection',
        )
        Y = [[x // 2 for x in row] for row in Y]
        s += 1
    return s, index


def image_lifts(
    item: dict[str, object], rows: list[list[int]], A: fmpz_mat
) -> list[dict[str, object]]:
    """Reconstruct the entire rank-two image and lift retained primitive directions."""
    n, d, J, D = item['parameters']
    raw = [raw_pair(pi.evaluated(row, d, D), J) for row in rows]
    den = math.lcm(*(x.denominator for pair in raw for x in pair))
    whole = [[int(x * den) for x in pair] for pair in raw]
    content = math.gcd(*(x for pair in whole for x in pair))
    normalized = fmpz_mat([[x // content for x in pair] for pair in whole])
    H, T = normalized.hnf(transform=True)
    nonzero = [i for i in range(H.nrows()) if any(H[i, j] for j in range(2))]
    require(len(nonzero) == 2, 'entire polynomial image has rank two')
    H0 = fmpz_mat([[H[i, j] for j in range(2)] for i in nonzero])
    require(H0[1, 0] == 0 and H0[0, 0] % 2 == 1, 'odd first image pivot')
    kappa = pi.v2(int(H0.det()))
    require(kappa == item['image_precision'], 'exact complete image binary index')
    modulus = 1 << kappa
    rho = int(H0[0, 1]) * pow(int(H0[0, 0]), -1, modulus) % modulus
    require(
        (pi.original(kappa) + rho) % modulus == 0,
        'whole image centered on the original source',
    )
    out = []
    for saved in item['image_pairs']:
        primitive = list(map(int, saved['pair']))
        v = [2 ** max(0, kappa - saved['K']) * x for x in primitive]
        coordinates = fmpq_mat([v]) * H0.inv()
        odd = math.lcm(*(int(x.denominator) for x in coordinates.entries()))
        require(odd % 2 == 1, 'odd saturation has an actual odd lift')
        small = [int(coordinates[0, i] * odd) for i in range(2)]
        coeffs = [
            sum(small[k] * int(T[nonzero[k], j]) for k in range(2))
            for j in range(len(rows))
        ]
        row = [
            sum(coeffs[i] * rows[i][j] for i in range(len(rows)))
            for j in range(A.ncols())
        ]
        require(
            fmpz_mat([coeffs]) * normalized == fmpz_mat([[odd * x for x in v]]),
            'complete rational image preimage',
        )
        check_polynomial(row, n, d, J, D, A)
        rec = primitive_pair(pi.evaluated(row, d, D), J, saved)
        require(
            abs(int(rec['pair'][0])) > 1, 'primitive integer-original nonzero guard'
        )
        out.append(rec)
    return out


def modules_replay() -> list[dict[str, object]]:
    """Certify five modules, their broader pivot classes and ten source pairs."""
    out = []
    for item, rows in load_modules():
        n, d, J, D = item['parameters']
        A, B = certify_basis(rows, n, d, J, D)
        require(B.nrows() == item['rank'], 'retained coefficient rank')
        gcd = math.gcd(*(row[n * (D + 1)] for row in rows))
        require(gcd == int(item['constant_gcd']), 'entire integral constant-term ideal')
        grade, index = pivot_filtration(rows, n, d, J, D)
        require(
            (grade, index) == (item['pivot_grade'], item['pivot_index']),
            'least detected odd-pivot flag and index',
        )
        selected = json.loads((pi.BASE / item['selected']).read_text())
        for saved in selected:
            row = list(map(int, saved['coefficients']))
            check_polynomial(row, n, d, J, D, A)
            values = pi.evaluated(row, d, D)
            keys = {
                m: pi.v2(values[m] * pi.Z**m) + count(J + m) - count(J + n)
                for m in range(n, d + 1)
                if values[m]
            }
            minimum = min(keys.values())
            arg = [m for m in keys if keys[m] == minimum]
            require(
                arg == saved['argmin'] and len(arg) % 2 == 1,
                'actual odd Newton pivot certificate',
            )
            require(
                minimum == saved['pivot_grade'] and minimum >= grade,
                'selected vector has its recorded grade inside the useful flag',
            )
            require(
                max(abs(x).bit_length() for x in row) == saved['bits'],
                'selected coefficient height',
            )
            primitive_pair(values, J, saved)
        images = image_lifts(item, rows, A)
        out.append(
            {
                'parameters': item['parameters'],
                'constant_gcd': gcd,
                'grade': grade,
                'index': index,
                'images': images,
            }
        )
    return out


def pow2(exponent: int) -> F:
    """Exact signed power of two."""
    return F(2**exponent) if exponent >= 0 else F(1, 2 ** (-exponent))


def dual_replay() -> list[dict[str, object]]:
    """Bracket six actual half-character distances in coefficient Euclidean norm."""
    manifest = json.loads((pi.BASE / 'newton_duals.json').read_text())
    original_manifest = json.loads((pi.BASE / 'polynomial_manifest.json').read_text())
    old = {tuple(x[k] for k in ('n', 'd', 'J', 'D')): x for x in original_manifest}
    require(
        len(manifest) == 6 and {tuple(x['parameters']) for x in manifest} == set(old),
        'six original coefficient characters',
    )
    output = []
    for entry in manifest:
        data = json.loads((pi.BASE / entry['input']).read_text())
        key = tuple(data['parameters'])
        require(key == tuple(entry['parameters']), 'metric input parameters')
        n, d, J, D = key
        module = json.loads((pi.BASE / old[key]['module']).read_text())
        original_rows = [pi.flatten(p, d, D) for p in module['polynomials']]
        A, B0 = certify_basis(original_rows, n, d, J, D)
        rows = [list(map(int, row)) for row in data['lattice_basis']]
        L = fmpz_mat(rows)
        require(L.nrows() == B0.nrows(), 'full coefficient metric dimension')
        coordinates = fmpq_mat(L * B0.transpose()) * (B0 * B0.transpose()).inv()
        require(
            all(x.denominator == 1 for x in coordinates.entries()),
            'graded lattice lies in the actual coefficient module',
        )
        require(
            coordinates * fmpq_mat(B0) == fmpq_mat(L),
            'complete coefficient coordinates',
        )
        require(
            abs(fraction(coordinates.det())) == 2 ** data['index_bits'],
            'exact graded coefficient index',
        )
        multiplier = 2 ** (38 * d) * 6561**D
        s = data['grade']
        original_image = [
            [int(multiplier * x) for x in pi.evaluated(row, d, D)[n:]]
            for row in original_rows
        ]
        det = abs(int(pi.image_basis(original_image, s).det()))
        expected_index = s * (d + 1 - n) - pi.v2(det)
        require(
            det == 2 ** pi.v2(det) and expected_index == data['index_bits'],
            'independent complete binary preimage index',
        )
        image, eta = [], []
        for row in rows:
            check_polynomial(row, n, d, J, D, A)
            values = [multiplier * x for x in pi.evaluated(row, d, D)]
            require(
                all(x.denominator == 1 and int(x) % 2**s == 0 for x in values),
                'all evaluated coordinates satisfy the actual grade',
            )
            image.append([int(x) // 2**s for x in values[n:]])
            eta.append(int(values[n]) // 2**s)
        h = [x % 2 for x in eta]
        require(any(h), 'actual useful character is nonzero')
        ambient = [
            F(multiplier, 2**s) * pi.Z ** (-n) * pi.Q**ell for ell in range(D + 1)
        ]
        require(
            all(6561 * ambient[j + 1] == 1024 * ambient[j] for j in range(D)),
            'specialization adjoint recurrence',
        )
        require(
            all(
                sum(ambient[j] * row[n * (D + 1) + j] for j in range(D + 1)) == eta[i]
                for i, row in enumerate(rows)
            ),
            'adjoint is the original specialized character',
        )
        H, T = fmpz_mat(image).hnf(transform=True)
        zeros = [
            i for i in range(L.nrows()) if not any(H[i, j] for j in range(H.ncols()))
        ]
        require(
            len(zeros) == L.nrows() - (d + 1 - n),
            'full specialization-zero submodule rank',
        )
        lower = pi.equations(n, d, J, D - 1)
        for i in zeros:
            vector = [
                sum(int(T[i, k]) * rows[k][j] for k in range(L.nrows()))
                for j in range(L.ncols())
            ]
            require(
                sum(int(T[i, k]) * eta[k] for k in range(L.nrows())) == 0,
                'actual character annihilates every zero direction',
            )
            quotient = []
            for j in range(d + 1):
                p = fmpq_poly(vector[j * (D + 1) : (j + 1) * (D + 1)])
                q, rem = divmod(p, fmpq_poly([-1024, 6561]))
                require(
                    not rem and q.denom() == 1,
                    'entire integral specialization-factor submodule',
                )
                quotient.extend(
                    [int(x) for x in q.coeffs()] + [0] * (D - len(q.coeffs()))
                )
            require(
                lower * fmpz_mat([quotient]).transpose() == fmpz_mat(lower.nrows(), 1),
                'zero-factor quotient is still a relation',
            )
        G = L * L.transpose()
        Gi = G.inv()
        half = fmpq_mat([[fmpq(x, 2) for x in h]])
        dual = half * Gi * fmpq_mat(L)
        require(
            dual * fmpq_mat(L.transpose()) == half, 'projected actual half-character'
        )
        t = fmpq_mat([[fmpq(x, 2) - int(z) for x, z in zip(h, data['rounded'])]])
        upper2 = fraction((t * Gi * t.transpose())[0, 0])
        chosen = data['chosen_row']
        require(h[chosen] == 1, 'retained odd primal witness')
        lower2 = F(1, 4 * int(G[chosen, chosen]))
        lower_cost, upper_cost = data['bounds']
        require(
            0 < lower2 <= upper2, 'Cauchy and explicit coset representative bracket'
        )
        require(
            lower2 >= pow2(-2 * lower_cost) and upper2 <= pow2(-2 * upper_cost),
            'exact rational power-of-two distance bounds',
        )
        rec = primitive_pair(pi.evaluated(rows[chosen], d, D), J, data['chosen_pair'])
        output.append(
            {
                'parameters': key,
                'grade': s,
                'bounds': data['bounds'],
                'pair': rec,
                'zero_rank': len(zeros),
            }
        )
    return output
