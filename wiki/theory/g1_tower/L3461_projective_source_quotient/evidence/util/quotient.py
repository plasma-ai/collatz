"""Exact rational quotient lifts with independent source precision warrants."""

import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpz_mat

AREA = Path(__file__).resolve().parents[3]
ROOT = AREA.parents[2]
CHECKER = None
CHECKS = 0
sys.set_int_max_str_digits(0)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    out = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


ex = module(
    'contact_exact', AREA / 'L3453_contact_defect_image_update/evidence/util/exact.py'
)


def check(test, name):
    global CHECKS
    CHECKS += 1
    if CHECKER is not None:
        CHECKER.check(name, bool(test))
    if not test:
        raise ArithmeticError(name)


def frac(z):
    return F(int(z.numerator), int(z.denominator))


def qmat(m):
    return [[frac(z) for z in row] for row in m.tolist()]


def matrix(rows):
    return fmpq_mat(
        [[fmpq(F(z).numerator, F(z).denominator) for z in row] for row in rows]
    )


def source_precision(phi, images, a=3):
    modulus = 2 ** len(phi)
    residue = (
        sum((c * pow(2, j, modulus) * pow(a, -j, modulus) for j, c in enumerate(phi)))
        % modulus
    )
    valuations = [ex.v2((A - residue * B) % modulus) for A, B in images]
    finite = [v for v in valuations if v is not None]
    check(
        bool(finite), 'actual image precision resolved below omitted-source threshold'
    )
    return min(finite)


class Quotient:
    def __init__(self, phi, D, L, a=1, b=27, xden=3, bank_map=None, clock=0):
        self.phi, self.D, self.L = (phi, D, L)
        self.xden = xden
        self.bank_map = bank_map or (1, 0, 27)
        self.clock = clock
        self.rows = ex.kernel(phi, D, L)
        ex.full_check(self.rows, phi, D, L)
        base_weights = [2**j * xden ** (D - j) for j in range(D + 1)]
        self.weights = [a * w for w in base_weights] + [b * w for w in base_weights]
        self.a, self.b = (a, b)
        self.V = [self.evaluate(u) for u in self.rows]
        check(fmpq_mat(self.V).rank() == 2, 'full rational evaluation rank')
        self.image = [
            [int(z) for z in row] for row in fmpz_mat(self.V).hnf().tolist() if any(row)
        ]
        self.common_precision = source_precision(phi, self.image, a=xden)
        BW = fmpq_mat([[z * w for z, w in zip(u, self.weights)] for u in self.rows])
        H = BW * BW.transpose()
        self.source_gram = H
        V = fmpq_mat(self.V)
        Z = H.solve(V)
        self.metric_matrix = (V.transpose() * Z).inv()
        self.metric_entries = qmat(self.metric_matrix)
        self.T = qmat(Z * self.metric_matrix)
        check(
            self.metric_entries[0][0] > 0 and self.metric_matrix.det() > 0,
            'positive definite quotient metric',
        )

    def evaluate(self, u):
        return ex.evaluate(u, self.D, xden=self.xden)

    def geometry(self, e):
        h = self.metric_entries
        det = frac(self.metric_matrix.det())
        a, b, c = self.bank_map
        beta = F(b + c, a)
        guard = self.metric([-beta, 1], [-beta, 1])
        log = lambda z: math.log2(z.numerator) - math.log2(z.denominator)
        bound = (
            e / 2
            - log(det) / 4
            - math.log2(2 * self.D + 2) / 2
            - math.log2(F(4, 3)) / 4
        )
        floor = math.floor(bound)
        check(
            3 * F(2) ** (2 * e - 4 * floor) > 4 * (2 * self.D + 2) ** 2 * det,
            'exact Gauss first-row size bound',
        )
        guarded = h[0][1] <= 0 and 3 * guard**2 > 4 * 2 ** (2 * e) * det
        return dict(
            common_precision=e,
            determinant=det,
            unguarded_size_gain_floor=floor,
            uniform_root_guard=guarded,
            guard_log_slack=log(guard) - e - log(det) / 2 - math.log2(F(4, 3)) / 2,
            off_diagonal_negative=h[0][1] <= 0,
        )

    def metric(self, v, w):
        return sum(
            (
                v[i] * self.metric_entries[i][j] * w[j]
                for i in range(2)
                for j in range(2)
            )
        )

    def lift(self, v):
        coeff = [sum((t[i] * v[i] for i in range(2))) for t in self.T]
        u = [
            sum((z * r[j] for z, r in zip(coeff, self.rows)))
            for j in range(2 * self.D + 2)
        ]
        ex.pair_check(u, self.phi, self.D, self.L)
        check(self.evaluate(u) == v, 'exact rational lift evaluation')
        cost = ex.dot(self.weights, list(map(abs, u)))
        square = sum(((w * z) ** 2 for w, z in zip(self.weights, u)))
        check(square == self.metric(v, v), 'exact least squared quotient norm')
        check(cost * cost <= (2 * self.D + 2) * square, 'l1 to Euclidean comparison')
        for r, image in zip(self.rows, self.V):
            ci = [sum((t[i] * image[i] for i in range(2))) for t in self.T]
            projection = [
                sum((z * s[j] for z, s in zip(ci, self.rows))) for j in range(len(u))
            ]
            check(
                sum(
                    (
                        w * w * z * (s - p)
                        for w, z, s, p in zip(self.weights, u, r, projection)
                    )
                )
                == 0,
                'weighted orthogonality to evaluation kernel',
            )
        mu = math.lcm(*(z.denominator for z in u))
        row = [int(mu * z) for z in u]
        ex.pair_check(row, self.phi, self.D, self.L)
        check(self.evaluate(row) == [mu * z for z in v], 'cleared integral source row')
        check(
            ex.dot(self.weights, list(map(abs, row))) == mu * cost,
            'cleared full coefficient cost',
        )
        return (u, cost, mu, row, square)


def bank_certificate(q, v, label, M=None, precision=None):
    u, C, mu, row, square = q.lift(v)
    A, B = v
    t = source_precision(q.phi, [v], a=q.xden) if precision is None else precision
    aa, bb, cc = q.bank_map
    const, linear = (aa * A + bb * B, cc * B)
    g = math.gcd(const, linear)
    cg = math.gcd(mu * const, mu * linear)
    check(cg == mu * g, 'full content scales exactly')
    row_e = t + ex.v2(mu) + q.clock
    residue_modulus = 2**t
    residue = (
        sum(
            (
                c * pow(2, j, residue_modulus) * pow(q.xden, -j, residue_modulus)
                for j, c in enumerate(q.phi)
            )
        )
        % residue_modulus
    )
    check(
        (A - residue * B) % residue_modulus == 0, 'independently known image congruence'
    )
    det = ex.determinant(*q.image)
    coordinates = [
        F(ex.determinant(v, q.image[1]), det),
        F(ex.determinant(q.image[0], v), det),
    ]
    least_image_multiplier = math.lcm(*(c.denominator for c in coordinates))
    check(
        mu % least_image_multiplier == 0,
        'cleared row retains actual image lattice membership',
    )
    check(
        t + ex.v2(mu) >= q.common_precision,
        'cleared actual precision meets ordinary image cutoff',
    )
    gain_ratio = F(2 ** (t + q.clock) * ex.oddpart(g), 1) / C
    cleared_ratio = F(2**row_e * ex.oddpart(cg), 1) / (mu * C)
    check(gain_ratio == cleared_ratio, 'all multiplier cost cancels after full content')
    gain = math.log2(gain_ratio.numerator) - math.log2(gain_ratio.denominator)
    floor = math.floor(gain)
    check(gain_ratio >= F(2) ** floor, 'exact rounded-down paid gain')
    root_free = not (linear and -const % linear == 0 and (-const // linear >= 1))
    if M is not None:
        val = mu * (const + linear * M)
        check(
            val % 2**row_e == 0, 'same original integer supplies full cleared valuation'
        )
        if root_free:
            check(val != 0, 'same original integer is not a root')
        check(abs(val) <= M * mu * C, 'same original integer full weighted norm')
        check(
            val // cg == (const + linear * M) // g,
            'identical primitive bank polynomial',
        )
    rec = dict(
        label=label,
        D=q.D,
        L=q.L,
        v=v,
        exact_row_precision_before_clearing=t,
        multiplier=mu,
        multiplier_v2=ex.v2(mu),
        multiplier_bits=mu.bit_length(),
        rational_cost=C,
        rational_square=square,
        content_before_clearing=g,
        gain=gain,
        gain_ratio=gain_ratio,
        exact_gain_floor=floor,
        root_free=root_free,
        integral_row=row,
        primitive_bank=[const // g, linear // g],
        bank_map=q.bank_map,
        clock=q.clock,
        common_contact_precision=q.common_precision,
        actual_image_basis=q.image,
        least_image_multiplier=least_image_multiplier,
        image_was_integral=least_image_multiplier == 1,
        guaranteed_primitive_precision=t + q.clock - ex.v2(g),
        row_precision_is_exact=precision is None,
    )
    print(
        label,
        'D,L',
        q.D,
        q.L,
        't',
        t,
        'gain',
        round(gain, 6),
        'mu bits/v2',
        mu.bit_length(),
        ex.v2(mu),
        'guard',
        root_free,
        flush=True,
    )
    return rec


def controls():
    records = []
    for name, a, depth, gap, toll, D, L in [
        ('plus', 3, 1, 1, 1, 12, 13),
        ('minus', 3, 2, 1, -1, 12, 13),
        ('five', 5, 2, 3, 7, 12, 13),
    ]:
        phi = [0] * 201
        for j in range(201 // depth):
            phi[j * depth] = toll * 2 ** (gap * j)
        beta = a**depth
        f = F(toll, 1) / (1 - 2**gap * F(2, a) ** depth)
        check(f == -beta, 'exact constant-bank control source')
        q = Quotient(phi, D, L, 1, beta, a, (1, 0, beta))
        e = source_precision(phi, q.V, a=a)
        for i, v in enumerate(ex.gauss([[2**e, 0], [-beta, 1]], q.metric)):
            err = F(v[0]) - f * v[1]
            t = e if not err else ex.v2(err.numerator) - ex.v2(err.denominator)
            rec = bank_certificate(q, v, f'control_{name}_{i}', 1, precision=t)
            rec['geometry'] = q.geometry(e)
            rec['exact_capture'] = not err
            check(
                not rec['root_free'] or rec['gain_ratio'] <= 1,
                'cyclic consumer never gives false exclusion',
            )
            records.append(rec)
    phi = ex.digits(200, bank=243)
    q = Quotient(phi, 40, 73, 1, 243, 3, (1, 0, 243))
    e = source_precision(phi, q.V)
    for i, v in enumerate(ex.gauss([[2**e, 0], [-243, 1]], q.metric)):
        val = v[0] + 243 * v[1]
        rec = bank_certificate(
            q,
            v,
            f'control_bounded_digits_{i}',
            1,
            precision=e if not val else ex.v2(val),
        )
        rec['geometry'] = q.geometry(e)
        rec['exact_capture'] = not val
        check(
            not rec['root_free'] or rec['gain_ratio'] <= 1,
            'bounded-digit control not falsely excluded',
        )
        records.append(rec)
    return records


def contact_updates():
    phi = ex.burst(306)
    records = []
    before = Quotient(phi, 80, 145)
    for L in range(145, 160):
        after = Quotient(phi, 80, L + 1)
        delta = [ex.defect(row, phi, 80, L) for row in before.rows]
        d = fmpq_mat([[z] for z in delta])
        total = frac((d.transpose() * before.source_gram.solve(d))[0, 0])
        rr = [sum((z * t[i] for z, t in zip(delta, before.T))) for i in (0, 1)]
        r = matrix([rr])
        image_part = frac((r * before.metric_matrix.inv() * r.transpose())[0, 0])
        s = total - image_part
        check(s >= 0, 'nonnegative remaining defect variance')
        if s:
            update = matrix([[rr[i] * rr[j] / s for j in (0, 1)] for i in (0, 1)])
            check(
                before.metric_matrix + update == after.metric_matrix,
                'exact rank-one quotient contact update',
            )
            ratio = frac(after.metric_matrix.det() / before.metric_matrix.det())
            check(ratio == 1 + image_part / s, 'exact quotient determinant ratio')
        else:
            check(
                not any(rr) and before.metric_matrix == after.metric_matrix,
                'redundant contact leaves quotient unchanged',
            )
            ratio = F(1)
        generalized = before.metric_matrix.inv() * after.metric_matrix
        check(
            frac(generalized[0, 0] + generalized[1, 1]) == 1 + ratio,
            'full-direction metric comparison, not a selected row',
        )
        bits = (math.log2(ratio.numerator) - math.log2(ratio.denominator)) / 2
        record = dict(
            L=L,
            next_L=L + 1,
            source_rank_before=len(before.rows),
            source_rank_after=len(after.rows),
            remaining_defect_variance=s,
            evaluation_defect=rr,
            squared_cost_ratio=ratio,
            all_direction_euclidean_cost_bits=bits,
        )
        records.append(record)
        print(
            'contact',
            L,
            L + 1,
            'ranks',
            len(before.rows),
            len(after.rows),
            'all-direction cost bits',
            round(bits, 6),
            flush=True,
        )
        before = after
    check(
        math.prod((r['squared_cost_ratio'] for r in records)) < 2**36,
        'whole tested contact interval costs less than eighteen bits',
    )
    check(
        all((r['squared_cost_ratio'] < 16 for r in records[:-1])),
        'first fourteen contact prices are each less than two bits',
    )
    return records


def precision_control():
    phi = ex.burst(306)
    q = Quotient(phi, 80, 153)
    M = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']['M']
    records = []
    for label, v in [
        ('constant_one', [1, 0]),
        ('value_one_at_original_M', [1 - 27 * M, 1]),
    ]:
        rec = bank_certificate(q, v, label, M)
        check(
            rec['exact_row_precision_before_clearing'] == 0,
            'unit value has no dyadic image precision',
        )
        check(
            rec['least_image_multiplier'] > 1,
            'unit direction is not in ordinary contact image',
        )
        check(
            rec['gain_ratio'] <= 1,
            'constant-one source control cannot give a false gain',
        )
        check(
            v[0] + 27 * M * v[1] == 1, 'specified image gives exactly one at actual M'
        )
        rec['false_claimed_precision_if_cutoff_were_added'] = (
            q.common_precision + rec['multiplier_v2']
        )
        records.append(rec)
    return records
