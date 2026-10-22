"""Exact finite arithmetic for original-coordinate remainder coupling.

The algorithms implement the formulas in the owning account. Integral
congruences are intersected one row at a time, with every lattice change
certified. No success record or private input is consumed.
"""

from __future__ import annotations

from fractions import Fraction
from math import gcd, lcm

from flint import ctx, fmpz_mat, fmpz_poly, nmod_poly

ctx.threads = 1


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def convolution(left, right, length=None):
    """Signed 2048-bit limbs bound workspace without repeated huge additions."""
    size = len(left) + len(right) - 1
    if length is not None:
        size = min(size, length)
    result = [0] * size
    absolute = [abs(int(x)) for x in left]
    polarity = [1 if x >= 0 else -1 for x in left]
    factor = fmpz_poly(right)
    mask = (1 << 2048) - 1
    shift = 0
    while any(absolute):
        limb = fmpz_poly([s * (a & mask) for s, a in zip(polarity, absolute)])
        product = limb * factor
        for i in range(min(size, len(product))):
            result[i] += int(product[i]) << shift
        absolute = [a >> 2048 for a in absolute]
        shift += 2048
    return result


def recurrence(values, p):
    """Discrepancy synthesis proposes a pair; certify_pair proves its order."""
    c, saved = [1], [1]
    order, previous_delta, distance = 0, 1, 1
    for n in range(len(values)):
        delta = sum(c[j] * values[n - j] for j in range(len(c))) % p
        if delta:
            before = c[:]
            scale = delta * pow(previous_delta, -1, p) % p
            c.extend([0] * max(0, len(saved) + distance - len(c)))
            for j, value in enumerate(saved):
                c[j + distance] = (c[j + distance] - scale * value) % p
            if 2 * order <= n:
                order, saved, previous_delta, distance = n + 1 - order, before, delta, 0
        distance += 1
    while len(c) > 1 and c[-1] == 0:
        c.pop()
    return order, [value if value <= p // 2 else value - p for value in c]


def certify_pair(values, p, order, c):
    connection = nmod_poly(c, p)
    numerator = (connection * nmod_poly(values, p)).truncate(len(values))
    need(connection[0] == 1 and connection.degree() <= order, 'normalized pair')
    need(numerator.degree() < order, 'all defining recurrence equations')
    need(len(values) >= 2 * order - 1, 'enough terms for the cross-polynomial proof')
    if order:
        need(connection.gcd(numerator).degree() == 0, 'coprime pair')
        need(max(connection.degree(), numerator.degree() + 1) == order, 'exact order')
    else:
        need(connection == nmod_poly([1], p) and numerator.is_zero(), 'zero pair')


def chart(signs, r, p, n, m):
    differences = [signs[j + 2] - signs[j + 1] for j in range(3 * r - 1)]
    order, c = recurrence(differences[:n], p)
    certify_pair(differences[:n], p, order, c)
    need(2 * order <= n and (n + 2) // 2 == r, 'pre-jump dimensions')
    need(sum(c[j] * differences[n - j] for j in range(len(c))) % p, 'actual jump')
    post, pc = recurrence(differences[: n + 1], p)
    pp = nmod_poly(pc, p)
    need(pp[0] == 1 and pp.degree() <= post, 'post normalization')
    need(
        (pp * nmod_poly(differences[: n + 1], p)).truncate(n + 1).degree() < post,
        'post recurrence equations',
    )
    need(post == n + 1 - order and post > order, 'cross-polynomial jump certificate')
    surplus, sc = recurrence(differences, p)
    certify_pair(differences, p, surplus, sc)
    need(5 * surplus >= 6 * r - 5, 'actual full-window complexity surplus')
    gpoly = fmpz_poly(c) * fmpz_poly([1, -1])
    g = [int(v) for v in gpoly.coeffs()]
    b = gpoly * fmpz_poly(signs[: 3 * r + 1])
    e, start = len(g) - 1, n + 2
    offset = 2 * r + 1 - start
    need(1 <= e <= order + 1 <= r and g[0] == 1 and sum(g) == 0, 'canonical G')
    need(all(int(b[j]) % p == 0 for j in range(order + 2, start)), 'prefix residues')
    need(int(b[start]) % p != 0 and start - r + 1 >= order + 2, 'triangular pivot')
    pivot = list(range(offset, offset + r))
    free = [j for j in range(2 * r - e + 1) if j not in set(pivot)]
    need(0 <= m < e and len(free) == r - e + 1, 'all nonpivot variables')
    moments = [int(b[start + j]) for j in range(1 - r, r)]
    rhs = [[signs[2 * r + 1 + i - j] for i in range(r)] for j in range(m + 1)]
    rhs += [[-int(b[2 * r + 1 + i - j]) for i in range(r)] for j in free]
    return dict(
        r=r,
        p=p,
        n=n,
        m=m,
        order=order,
        post=post,
        surplus=surplus,
        g=g,
        b=[int(v) for v in b.coeffs()],
        offset=offset,
        free=free,
        moments=moments,
        rhs=rhs,
    )


def dense_section(moments, rhs):
    r, k = len(rhs[0]), len(rhs)
    matrix = fmpz_mat(r, r)
    for i in range(r):
        for j in range(r):
            matrix[i, j] = moments[r - 1 + i - j]
    solution = matrix.solve(fmpz_mat(list(zip(*rhs))))
    denominator = lcm(*(int(solution[i, j].q) for i in range(r) for j in range(k)))
    numerators = [
        [
            int(solution[i, j].p) * (denominator // int(solution[i, j].q))
            for j in range(k)
        ]
        for i in range(r)
    ]
    return denominator, numerators


def toeplitz_section(moments, rhs):
    """Fraction-free bordered solve, independently checked against dense solves."""
    r = len(rhs[0])
    a, b, x = fmpz_poly([1]), fmpz_poly([1]), fmpz_poly([0, 1])
    previous, current = 1, moments[r - 1]
    y = [fmpz_poly() for _ in rhs]

    def exact_div(poly, scalar):
        out = poly // scalar
        need(out * scalar == poly, 'exact bordered polynomial division')
        return out

    for k in range(r):
        need(current != 0, 'nonzero leading pivot determinant')
        for j in range(len(rhs)):
            charge = previous * rhs[j][k] - sum(
                int(y[j][i]) * moments[r - 1 + k - i] for i in range(k)
            )
            y[j] = exact_div(current * y[j] + charge * b, previous)
        if k + 1 == r:
            break
        alpha = sum(int(a[i]) * moments[r + k - i] for i in range(k + 1))
        beta = sum(int(b[i]) * moments[r - 2 - i] for i in range(k + 1))
        a, b = (
            exact_div(current * a - alpha * x * b, previous),
            exact_div(current * x * b - beta * a, previous),
        )
        following = current * current - alpha * beta
        need(following % previous == 0, 'exact bordered determinant division')
        previous, current = current, following // previous
    common = gcd(abs(current), *(int(poly.content()) for poly in y))
    if current < 0:
        common = -common
    return current // common, [
        [int(y[j][i]) // common for j in range(len(rhs))] for i in range(r)
    ]


def bezout(a, b):
    old_r, new_r, old_s, new_s, old_t, new_t = a, b, 1, 0, 0, 1
    while new_r:
        q = old_r // new_r
        old_r, new_r = new_r, old_r - q * new_r
        old_s, new_s = new_s, old_s - q * new_s
        old_t, new_t = new_t, old_t - q * new_t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    need(old_s * a + old_t * b == old_r, 'Bezout certificate')
    return old_r, old_s, old_t


def congruences(rows, denominator):
    """Full column lattice, proved by exact single-row intersections."""
    size = len(rows[0])
    lattice = fmpz_mat([[int(i == j) for j in range(size)] for i in range(size)])
    for row in rows:
        residues = [
            sum(row[i] * int(lattice[i, j]) for i in range(size)) % denominator
            for j in range(size)
        ]
        if not any(residues):
            continue
        transform = fmpz_mat([[int(i == j) for j in range(size)] for i in range(size)])
        initial = residues[:]
        for j in range(1, size):
            if not residues[j]:
                continue
            a, b = residues[0], residues[j]
            g, u, v = bezout(a, b)
            for i in range(size):
                left, right = int(transform[i, 0]), int(transform[i, j])
                transform[i, 0] = u * left + v * right
                transform[i, j] = -(b // g) * left + (a // g) * right
            residues[0], residues[j] = g, 0
        need(abs(int(transform.det())) == 1, 'unimodular gcd transform')
        need(
            [
                sum(initial[i] * int(transform[i, j]) for i in range(size))
                for j in range(size)
            ]
            == residues,
            'residue row reduced exactly',
        )
        factor = denominator // gcd(denominator, residues[0])
        for i in range(size):
            transform[i, 0] *= factor
        raw = (lattice * transform).transpose()
        hermite, change = raw.hnf(transform=True)
        need(
            change * raw == hermite and abs(int(change.det())) == 1,
            'Hermite reduction preserves the complete intersection',
        )
        lattice = hermite.transpose()
    need(
        all(
            sum(row[i] * int(lattice[i, j]) for i in range(size)) % denominator == 0
            for row in rows
            for j in range(size)
        ),
        'final integral congruences',
    )
    return lattice


def gram(rows):
    matrix = fmpz_mat(rows)
    return matrix * matrix.transpose()


def reduce_original(rows, parameters):
    metric = gram(rows)
    if len(rows) == 2:
        change = [[1, 0], [0, 1]]
        aa, ab, bb = int(metric[0, 0]), int(metric[0, 1]), int(metric[1, 1])
        while True:
            if bb < aa:
                aa, bb = bb, aa
                change[0], change[1] = change[1], change[0]
            multiple = (2 * ab + aa) // (2 * aa)
            if multiple == 0:
                break
            change[1] = [v - multiple * u for u, v in zip(change[0], change[1])]
            bb, ab = (
                bb - 2 * multiple * ab + multiple * multiple * aa,
                ab - multiple * aa,
            )
        transform = fmpz_mat(change)
        need(aa <= bb and 2 * abs(ab) <= aa, 'complete Gauss lower bound')
    else:
        _, transform = metric.lll(transform=True, rep='gram')
    need(abs(int(transform.det())) == 1, 'original lattice preserved')
    new_rows = (transform * fmpz_mat(rows)).tolist()
    new_rows = [[int(v) for v in row] for row in new_rows]
    new_parameters = (transform * fmpz_mat(parameters)).tolist()
    new_parameters = [[int(v) for v in row] for row in new_parameters]
    need(
        gram(new_rows) == transform * metric * transform.transpose(),
        'original Gram identity',
    )
    return new_rows, new_parameters


def reconstruct(info, denominator, numerators, m, signs):
    r, offset, free, g = info['r'], info['offset'], info['free'], info['g']
    columns = list(range(m + 1)) + list(range(info['m'] + 1, len(numerators[0])))
    selected = [[row[j] for j in columns] for row in numerators]
    size = len(columns)
    for j in range(size):
        v = [0] * (2 * r - len(g) + 2)
        for i in range(r):
            v[offset + i] = selected[i][j]
        if j > m:
            v[free[j - m - 1]] = denominator
        product = convolution(v, info['b'], 3 * r + 1)
        need(
            all(
                product[t] == (denominator * signs[t - j] if j <= m else 0)
                for t in range(2 * r + 1, 3 * r + 1)
            ),
            'original rational section equations',
        )
    lattice = congruences(selected, denominator)
    parameters = [[int(lattice[i, j]) for i in range(size)] for j in range(size)]
    rows = []
    for z in parameters:
        v = [0] * (2 * r - len(g) + 2)
        for i in range(r):
            value = sum(selected[i][j] * z[j] for j in range(size))
            need(value % denominator == 0, 'integral pivot coefficient')
            v[offset + i] = value // denominator
        for j, k in enumerate(free):
            v[k] = z[m + 1 + j]
        q = [-v for v in convolution(v, g, 2 * r + 1)]
        for j in range(m + 1):
            q[j] += z[j]
        need(sum(q) == sum(z[: m + 1]), 'exact original character')
        rows.append(q)
    rows, parameters = reduce_original(rows, parameters)
    for q, z in zip(rows, parameters):
        product = convolution(q, signs, 3 * r + 1)
        need(
            all(product[j] == 0 for j in range(2 * r + 1, 3 * r + 1)), 'original kernel'
        )
        need(sum(q) == sum(z[: m + 1]), 'reduced character')
    return rows, parameters


def fixed_remainder_fiber(rows, parameters, remainder):
    """The entire affine fiber, including feasibility and a primitive line."""
    count = len(remainder)
    projection = fmpz_mat([row[:count] for row in parameters])
    hermite, transform = projection.hnf(transform=True)
    need(
        transform * projection == hermite and abs(int(transform.det())) == 1,
        'full projection HNF',
    )
    need(
        len(rows) == count + 1 and all(hermite[count, j] == 0 for j in range(count)),
        'rank-one fiber',
    )
    small = fmpz_mat([[hermite[i, j] for j in range(count)] for i in range(count)])
    coordinates = small.transpose().solve(fmpz_mat([[v] for v in remainder]))
    if any(coordinates[i, 0].q != 1 for i in range(count)):
        return None
    changed = (transform * fmpz_mat(rows)).tolist()
    base = [
        sum(int(coordinates[i, 0].p) * int(changed[i][j]) for i in range(count))
        for j in range(len(rows[0]))
    ]
    direction = [int(v) for v in changed[count]]
    norm = sum(v * v for v in direction)
    inner = sum(a * b for a, b in zip(base, direction))
    nearest = (-2 * inner + norm) // (2 * norm)
    minimum = [a + nearest * b for a, b in zip(base, direction)]
    residual_inner = sum(a * b for a, b in zip(minimum, direction))
    need(2 * abs(residual_inner) <= norm, 'global nearest-integer line minimum')
    return minimum, direction


def fixed_sum_fiber(rows, parameters):
    """Global closest vector in the whole least-positive-sum affine plane.

    The integer kernel of the sum row has rank two. After Gauss reduction,
    the two integers bracketing the continuous second coordinate contain
    every possible closest vector; the proof is in the owning account.
    """
    need(len(rows) == 3, 'rank-three fixed-sum domain')
    sums = fmpz_mat([[sum(row)] for row in rows])
    reduced, transform = sums.hnf(transform=True)
    need(
        transform * sums == reduced and abs(int(transform.det())) == 1,
        'complete integer character fiber',
    )
    step = int(reduced[0, 0])
    need(step > 0 and reduced[1, 0] == reduced[2, 0] == 0, 'primitive positive sum')
    changed = [[int(v) for v in row] for row in (transform * fmpz_mat(rows)).tolist()]
    changed_parameters = [
        [int(v) for v in row] for row in (transform * fmpz_mat(parameters)).tolist()
    ]
    plane, plane_parameters = reduce_original(changed[1:], changed_parameters[1:])
    base, first, second = changed[0], plane[0], plane[1]
    a = sum(v * v for v in first)
    b = sum(v * v for v in second)
    c = sum(u * v for u, v in zip(first, second))
    d = sum(u * v for u, v in zip(base, first))
    e = sum(u * v for u, v in zip(base, second))
    determinant = a * b - c * c
    need(determinant > 0 and a <= b and 2 * abs(c) <= a, 'Gauss plane metric')
    numerator = c * d - a * e
    floor_y = numerator // determinant
    candidates = []
    for y in (floor_y, floor_y + 1):
        x = (-2 * (d + c * y) + a) // (2 * a)
        q = [v + x * u + y * w for v, u, w in zip(base, first, second)]
        z = [
            v + x * u + y * w
            for v, u, w in zip(
                changed_parameters[0], plane_parameters[0], plane_parameters[1]
            )
        ]
        candidates.append((sum(v * v for v in q), q, z))
    norm, minimum, z = min(candidates, key=lambda value: value[0])
    need(
        sum(minimum) == step and all(sum(v) == 0 for v in plane),
        'literal character fiber',
    )
    # The nearest-plane point gives E <= J+(A+B_perp)/4 < J+B_perp.
    # Every integer y outside the two bracketing ones has |y-y*| >= 1.
    need(4 * determinant >= 3 * a * a, 'all other second coordinates excluded')
    return dict(
        step=step,
        minimum=minimum,
        parameters=z,
        directions=plane,
        norm=norm,
        gram=[[a, c], [c, b]],
    )


def character_frame(rows, parameters, p):
    """A complete original-coordinate basis of the index-p character kernel."""
    chars = [sum(row) % p for row in rows]
    need(any(chars), 'nontrivial prime character')
    coefficients = congruences([chars], p)
    need(abs(int(coefficients.det())) == p, 'entire index-p character kernel')
    trap = (coefficients.transpose() * fmpz_mat(rows)).tolist()
    trap_parameters = (coefficients.transpose() * fmpz_mat(parameters)).tolist()
    trap, trap_parameters = reduce_original(
        [[int(v) for v in row] for row in trap],
        [[int(v) for v in row] for row in trap_parameters],
    )
    return trap, trap_parameters


def orthogonal_data(rows):
    """Exact Gram-Schmidt coordinates and diagonal in the original metric."""
    k, metric = len(rows), gram(rows)
    # star[i] records b_i^* as rational coordinates in the original trap basis.
    star, diagonal = [], []
    for i in range(k):
        coordinate = [Fraction(int(j == i)) for j in range(k)]
        for j in range(i):
            product = sum(Fraction(int(metric[i, h])) * star[j][h] for h in range(k))
            mu = product / diagonal[j]
            coordinate = [u - mu * v for u, v in zip(coordinate, star[j])]
        norm = sum(
            coordinate[j] * int(metric[j, h]) * coordinate[h]
            for j in range(k)
            for h in range(k)
        )
        need(norm > 0, 'positive original Gram-Schmidt diagonal')
        star.append(coordinate)
        diagonal.append(norm)
    return star, diagonal


def nearest_character_coset(rows, parameters, original, original_parameters, p):
    """An integral simultaneous reduction with exactly preserved F_p character.

    Round backwards in an exact Gram-Schmidt basis of the full character
    kernel, not the literal sum-zero hyperplane. Its trace pays the entire
    original Euclidean norm. No parameter norm substitutes for that norm.
    """
    k = len(rows)
    trap, trap_parameters = character_frame(rows, parameters, p)
    star, diagonal = orthogonal_data(trap)
    residual = list(original)
    multipliers = [0] * k
    fractional = [Fraction(0)] * k
    for i in range(k - 1, -1, -1):
        products = [sum(x * y for x, y in zip(residual, row)) for row in trap]
        coordinate = sum(star[i][j] * products[j] for j in range(k)) / diagonal[i]
        rounded = (2 * coordinate.numerator + coordinate.denominator) // (
            2 * coordinate.denominator
        )
        fractional[i] = coordinate - rounded
        multipliers[i] = rounded
        residual = [a - rounded * b for a, b in zip(residual, trap[i])]
    norm = sum(v * v for v in residual)
    energy = sum(f * f * d for f, d in zip(fractional, diagonal))
    trace = sum(diagonal)
    need(
        energy == norm and 4 * norm <= trace, 'complete original-norm rounding identity'
    )
    need(sum(residual) % p == sum(original) % p != 0, 'same-prime character preserved')
    need(all(2 * abs(f) <= 1 for f in fractional), 'all rounding cells paid')
    residual_parameters = [
        v - sum(multipliers[i] * trap_parameters[i][j] for i in range(k))
        for j, v in enumerate(original_parameters)
    ]
    return dict(
        vector=residual,
        norm=norm,
        trace=trace,
        parameters=residual_parameters,
        basis=trap,
        basis_parameters=trap_parameters,
        multipliers=multipliers,
        fractions=fractional,
        diagonal=diagonal,
    )


def extension_certificate(old_rows, old_parameters, seed_parameters, simultaneous, p):
    """Certify the complete rank-two to rank-three extension and its orbit cost.

    The new remainder coefficient is the quotient coordinate. The HNF proves
    its entire image and kernel, so no parameter residue or old direction is
    omitted. The returned orthogonal identity measures original Q exactly.
    """
    old, old_z = character_frame(old_rows, old_parameters, p)
    new, new_z = simultaneous['basis'], simultaneous['basis_parameters']
    need(len(old) == 2 and len(new) == 3, 'linear-remainder extension domain')
    projection = fmpz_mat([[row[1]] for row in new_z])
    hermite, change = projection.hnf(transform=True)
    need(
        change * projection == hermite and abs(int(change.det())) == 1,
        'complete new remainder image',
    )
    h = int(hermite[0, 0])
    need(
        h > 0 and hermite[1, 0] == hermite[2, 0] == 0, 'primitive extension coordinate'
    )
    changed = [[int(v) for v in row] for row in (change * fmpz_mat(new)).tolist()]
    changed_z = [[int(v) for v in row] for row in (change * fmpz_mat(new_z)).tolist()]
    old_matrix = fmpz_mat(old_z).transpose()

    def coordinates(values):
        solution = old_matrix.solve(fmpz_mat([[v] for v in values]))
        return [
            Fraction(int(solution[i, 0].p), int(solution[i, 0].q)) for i in range(2)
        ]

    kernel_change = [coordinates([row[0], row[2]]) for row in changed_z[1:]]
    need(
        all(v.denominator == 1 for row in kernel_change for v in row),
        'old kernel inclusion',
    )
    integer_change = fmpz_mat([[int(v) for v in row] for row in kernel_change])
    need(
        abs(int(integer_change.det())) == 1
        and integer_change * fmpz_mat(old) == fmpz_mat(changed[1:]),
        'entire old character kernel',
    )
    w, wz = changed[0], changed_z[0]
    metric = gram(old)
    products = [sum(a * b for a, b in zip(w, row)) for row in old]
    projection_coordinates = metric.solve(fmpz_mat([[v] for v in products]))
    alpha = [
        Fraction(
            int(projection_coordinates[i, 0].p), int(projection_coordinates[i, 0].q)
        )
        for i in range(2)
    ]
    eta_squared = sum(v * v for v in w) - sum(a * b for a, b in zip(alpha, products))
    need(eta_squared > 0, 'positive primitive orthogonal spacing')
    beta = coordinates(seed_parameters)
    need(
        all((p * b).denominator == 1 for b in beta)
        and any(b.denominator != 1 for b in beta),
        'nonzero p-torsion target',
    )
    qz = simultaneous['parameters']
    need(qz[1] % h == 0, 'whole new remainder quotient')
    t = -qz[1] // h
    delta = [
        seed_parameters[0] - qz[0] - t * wz[0],
        seed_parameters[1] - qz[2] - t * wz[2],
    ]
    z = coordinates(delta)
    need(all(v.denominator == 1 for v in z), 'integral old correction')
    residual = [b - v - t * a for b, v, a in zip(beta, z, alpha)]
    tangential = sum(
        residual[i] * int(metric[i, j]) * residual[j]
        for i in range(2)
        for j in range(2)
    )
    normal = t * t * eta_squared
    need(
        tangential >= 0 and normal >= 0 and tangential + normal == simultaneous['norm'],
        'entire original orbit cost',
    )
    _, old_diagonal = orthogonal_data(old)
    return dict(
        quotient_step=h,
        alpha=alpha,
        beta=beta,
        t=t,
        z=z,
        eta_squared=eta_squared,
        tangential=tangential,
        normal=normal,
        old_trace=sum(old_diagonal),
        old_gram=metric.tolist(),
    )


def score(signs, r):
    end, best, count, witness = 3 * r, None, 0, None
    for lag in range(1, end):
        i = 1
        while i + lag <= end:
            start, sign = i, signs[i] * signs[i + lag]
            i += 1
            while i + lag <= end and signs[i] * signs[i + lag] == sign:
                i += 1
            numerator = 1750 * (i - start) - 231 * (start + lag)
            if best is None or numerator > best:
                best, witness = numerator, [start, lag, i - start, sign]
            count += 1
    return dict(maximum=best, maximal_runs=count, witness=witness)
