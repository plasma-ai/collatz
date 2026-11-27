"""Degree-preserving origin recovery by truncated cofactors; exact tests."""

import importlib.util
import itertools
import sys
import time
from common import *
from boundary import determinant, germ_stats
from families import constant

BASE = (
    ROOT
    / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection'
)
sys.path.insert(0, str(BASE / 'polynomial_saturation/evidence/util'))
spec = importlib.util.spec_from_file_location(
    'origin_data', BASE / 'projected_charts/evidence/util/common.py'
)
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)


def trunc(p, h):
    return P([p[a] for a in range(min(h, p.degree()) + 1)])


def order(p):
    return next((a for a in range(p.degree() + 1) if p[a]), None)


def height(row):
    return max((abs(int(c)) for p in row for c in p.coeffs()))


def free_columns(n, ph):
    b = max((h for h in (0, 1) if ph[h] == 0))
    J = list(range(1 - b, n + 1 - b))
    Jc = [k for k in range(2 * n + 1) if k not in J]
    delta = helper.poly_det([[mono(ph[i - k]) for k in J] for i in range(1, n + 1)])
    require(delta[0] == 1, 'delta[0] == 1')
    return Jc


def recover(n, bits, rows):
    ph = phi_bits(n, bits)
    r = n + 1
    D = max((degree(row) for row in rows))
    require(
        len(rows) == r and all((poly_kernel_ok(n, ph, row) for row in rows)),
        'len(rows) == r and all((poly_kernel_ok(n, ph, row) for row in rows))',
    )
    Jc = free_columns(n, ph)
    B = [[row[k] for k in Jc] for row in rows]
    B0 = fmpz_mat([[int(v[0]) for v in row] for row in B])
    p0 = int(B0.det())
    if p0:
        p = P([p0])
        h = 0
        inv = fmpq_mat(B0).inv()
        A = [[P([int(p0 * inv[i, j])]) for j in range(r)] for i in range(r)]
    else:
        p = helper.poly_det(B)
        require(p, 'p')
        h = order(p)
        A = [
            [
                (-1) ** (i + j)
                * helper.poly_det(
                    [[B[a][b] for b in range(r) if b != i] for a in range(r) if a != j]
                )
                for j in range(r)
            ]
            for i in range(r)
        ]
    result = []
    for aa in A:
        vec = [
            sum((trunc(a, h) * row[k] for a, row in zip(aa, rows)), ZERO)
            for k in range(2 * n + 1)
        ]
        require(
            all((all((v[a] == 0 for a in range(h))) for v in vec)),
            'all((all((v[a] == 0 for a in range(h))) for v in vec))',
        )
        vv = [P([v[a] for a in range(h, v.degree() + 1)]) for v in vec]
        require(
            degree(vv) <= D and poly_kernel_ok(n, ph, vv),
            'degree(vv) <= D and poly_kernel_ok(n, ph, vv)',
        )
        result.append(vv)
    const = fmpz_mat([[row[k][0] for k in Jc] for row in result])
    require(
        const == fmpz_mat([[p[h] * int(i == j) for j in range(r)] for i in range(r)]),
        'const == fmpz_mat([[p[h] * int(i == j) for j in range(r)] for i in range(r)])',
    )
    bound = (
        math.factorial(r)
        * min(h + 1, D + 1)
        * (D + 1) ** (r - 2)
        * math.prod((height(row) for row in rows))
    )
    require(
        all((height(row) <= bound for row in result)),
        'all((height(row) <= bound for row in result))',
    )
    pairs = [full_pair(n, evaluate(row), bits) for row in result]
    vals = [evaluate(row) for row in result]
    h_eval = max((abs(c) for row in vals for c in row))
    exact_floor = None
    if h_eval:
        E, V = E_V(n)
        exact_floor = math.floor(
            V - E * math.log2(3) - math.log2(5) - math.log2(h_eval)
        )
        if exact_floor >= 0:
            require(
                (1 << exact_floor) * 5 * h_eval * 3**E < 1 << V,
                '(1 << exact_floor) * 5 * h_eval * 3 ** E < 1 << V',
            )
        else:
            require(
                5 * h_eval * 3**E < 1 << V - exact_floor,
                '5 * h_eval * 3 ** E < 1 << V - exact_floor',
            )
    out = dict(
        input_heights=[height(row) for row in rows],
        output_heights=[height(row) for row in result],
        n=n,
        degree=D,
        h=h,
        leading_minor=int(p[h]),
        input_height_bits=[math.log2(height(row)) for row in rows],
        output_height_bits=[math.log2(height(row)) for row in result],
        height_bound_bits=math.log2(bound),
        input_surplus=[
            surplus_of(n, evaluate(row)) if any(evaluate(row)) else None for row in rows
        ],
        origin_rank=rank([[v[0] for v in row] for row in result]),
        point_rank=rank([evaluate(row) for row in result]),
        pair_rank=rank(pairs),
        strict_surplus_floor=exact_floor,
        surplus=[
            surplus_of(n, evaluate(row)) if any(evaluate(row)) else None
            for row in result
        ],
        boundary_values=[
            germ_stats(determinant(n, ph, result[i], result[j]))['actual']
            for i, j in itertools.combinations(range(r), 2)
        ],
    )
    return (result, out)


def same_module(rows, obj):
    """All SIX retained rational quotient equations, not a containing kernel."""
    V = fmpq_mat(obj['V'])
    C = fmpq_mat(obj['C'])
    D = 33
    vectors = fmpq_mat([[p[a] for p in row for a in range(D + 1)] for row in rows])
    coords = vectors * V.transpose() * (V * V.transpose()).inv()
    require(coords * V == vectors, 'coords * V == vectors')
    image = coords * C.transpose()
    return [
        [str(image[i, j]) for j in range(image.ncols())] for i in range(image.nrows())
    ]


def run_checks():
    records = []
    for n in (3, 4, 6):
        bits = [0] * (9 * n + 2)
        ell = 8 * n + 3
        base = [constant(n, j) for j in range(n + 1)]
        rows = [base[0]] + [
            [a + mono(ell) * b for a, b in zip(base[0], row)] for row in base[1:]
        ]
        recovered, data = recover(n, bits, rows)
        data['name'] = 'concentration_zero'
        records.append(data)
        L = P([-8, 9])
        point_bad = [base[0]] + [
            [a + L * b for a, b in zip(base[0], row)] for row in base[1:]
        ]
        recovered, data = recover(n, bits, point_bad)
        require(
            data['origin_rank'] == n + 1
            and data['point_rank'] == 1
            and (data['pair_rank'] == 1),
            "data['origin_rank'] == n + 1 and data['point_rank'] == 1 and (data['pair_rank'] == 1)",
        )
        require(
            all((row[0] == ONE for row in point_bad)),
            'all((row[0] == ONE for row in point_bad))',
        )
        individually_repaired = []
        for i, row in enumerate(recovered):
            divided = []
            for p in row:
                if i:
                    p, rem = divmod(p, L)
                    require(not rem, 'not rem')
                divided.append(p)
            g = math.gcd(*(int(c) for p in divided for c in p.coeffs()))
            divided = [P([int(c) // g for c in p.coeffs()]) for p in divided]
            individually_repaired.append(divided)
        require(
            rank([evaluate(row) for row in individually_repaired]) == n + 1,
            'rank([evaluate(row) for row in individually_repaired]) == n + 1',
        )
        data['name'] = 'origin_independent_point_defect'
        records.append(data)
        masked = [base[0]] + [
            [mono(1) * a + L * b for a, b in zip(base[0], row)] for row in base[1:]
        ]
        recovered, data = recover(n, bits, masked)
        require(
            data['origin_rank'] == n + 1
            and data['point_rank'] == data['pair_rank'] == 1,
            "data['origin_rank'] == n + 1 and data['point_rank'] == data['pair_rank'] == 1",
        )
        for i, (before, after) in enumerate(zip(masked, recovered)):
            require(
                before[0] == (ONE if i == 0 else mono(1)),
                'before[0] == (ONE if i == 0 else mono(1))',
            )
            require(any((p[0] for p in before)), 'any((p[0] for p in before))')
            content = math.gcd(*(int(c) for p in after for c in p.coeffs()))
            reduced = [P([int(c) // content for c in p.coeffs()]) for p in after]
            if reduced[0] != before[0]:
                reduced = [-p for p in reduced]
            require(
                reduced == before and any(evaluate(after)),
                'reduced == before and any(evaluate(after))',
            )
        repaired = [masked[0]]
        for row in masked[1:]:
            vv = []
            for a, b in zip(row, masked[0]):
                v, rem = divmod(a - mono(1) * b, L)
                require(not rem, 'not rem')
                vv.append(v)
            repaired.append(vv)
        require(
            repaired == base
            and rank([full_pair(n, evaluate(row), bits) for row in repaired]) == 2,
            'repaired == base and rank([full_pair(n, evaluate(row), bits) for row in repaired]) == 2',
        )
        data['name'] = 'primitive_fixed_point_of_origin_recovery'
        data['explicit_polynomial_repair'] = True
        records.append(data)
    for filename, n, bits in [
        ('center_six.json', 6, center_bits(6)),
        ('thue_morse_six.json', 6, tm_bits(6)),
    ]:
        obj = load(filename)
        rows = [[P(p) for p in row] for row in obj['selected']]
        recovered, data = recover(n, bits, rows)
        data['name'] = filename
        if n == 6 and filename.startswith('center'):
            data['six_quotient_images'] = same_module(recovered, obj)
        data['rows'] = [
            [[int(c) for c in p.coeffs()] for p in row] for row in recovered
        ]
        records.append(data)
    family = json.loads(
        (BASE / 'integral_selection/evidence/assets/boundary_families.json').read_text()
    )
    fixture = next((x for x in family if x['n'] == 8 and x['cutoff'] == 57))
    rows = [[P(p) for p in row] for row in fixture['polynomials']]
    recovered, data = recover(8, tm_bits(8), rows)
    data['name'] = 'fixed_TM8_degree57'
    records.append(data)
    return records
