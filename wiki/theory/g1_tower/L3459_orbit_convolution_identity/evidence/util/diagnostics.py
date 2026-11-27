"""Orbit identities, source controls, and exact finite contact diagnostics."""

import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat

AREA = Path(__file__).resolve().parents[3]
ROOT = AREA.parents[2]
OUT = Path(__file__).resolve().parents[1] / 'assets'
CHECKER = None
CHECKS = 0
sys.set_int_max_str_digits(0)


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


ex = module(
    'contact_exact', AREA / 'L3453_contact_defect_image_update/evidence/util/exact.py'
)
rel = module('odd_step_words', Path(__file__).with_name('words.py'))


def check(test, label):
    global CHECKS
    CHECKS += 1
    if CHECKER is not None:
        CHECKER.check(label, bool(test))
    if not test:
        raise ArithmeticError(label)


def vp_free(n, p):
    n = abs(n)
    if not n:
        return 0
    while n % p == 0:
        n //= p
    return n


def data(phi, D, L, a, beta, ys):
    rows = ex.kernel(phi, D, L)
    if not rows:
        return dict(D=D, L=L, rank=0, source_rank=0, image=[])
    ex.full_check(rows, phi, D, L)
    vals = [ex.evaluate(row, D, xden=a) for row in rows]
    image = [[int(z) for z in r] for r in fmpz_mat(vals).hnf().tolist() if any(r)]
    ells = [A + beta * B for A, B in vals]
    for row, ell in zip(rows, ells):
        q = row[D + 1 :]
        check(
            ell == 2 ** (D + 1) * sum((q[k] * ys[D - k] for k in range(D + 1))),
            'O1 for exact source row',
        )
    rec = dict(D=D, L=L, rank=len(image), source_rank=len(rows), image=image)
    if len(image) == 2:
        det = abs(ex.determinant(*image))
        scalar_gcd = math.gcd(*ells)
        check(
            scalar_gcd > 0 and det % scalar_gcd == 0,
            'primitive kernel times scalar image equals determinant',
        )
        k = det // scalar_gcd
        u, v = image
        t = F(ex.determinant([-beta * k, k], v), ex.determinant(u, v))
        s = F(ex.determinant(u, [-beta * k, k]), ex.determinant(u, v))
        check(
            t.denominator == s.denominator == 1, 'minimal bank multiple lies in image'
        )
        check(
            math.gcd(abs(int(t)), abs(int(s))) == 1, 'bank-line preimage is primitive'
        )
        e = ex.v2(scalar_gcd)
        m = ex.oddpart(det)
        check(
            m // ex.oddpart(k) == ex.oddpart(scalar_gcd),
            'odd-index quotient is scalar gcd',
        )
        check(k and det // 2**e % k == 0, 'k divides full congruence index')
        rec.update(
            index=det,
            e=e,
            odd_index=m,
            k=k,
            quotient=ex.oddpart(scalar_gcd),
            quotient_away_from_a=vp_free(ex.oddpart(scalar_gcd), a),
        )
    return rec


def gap_tests(name, x0, a, c, Dmax=9, N=120):
    word, _ = rel.orbit_word(x0, a, c, 12 * N + 100)
    phi, n = rel.series_from_word(word, a, c, N)
    ys = rel.y_from_orbit(x0, a, c, word, N)
    check(n >= N and len(ys) == N + 1, 'enough actual odd-step source')
    beta = 2 * ys[0]
    result = []
    for D in range(2, Dmax + 1):
        for n in range(D + 1, min(2 * D + 3, N)):
            if any(phi[n - D + 1 : n + 1]):
                continue
            if n > D + 1 and (not phi[n - D]):
                continue
            short = None
            for L in range(n, D, -1):
                cand = data(phi, D, L, a, beta, ys)
                if cand['rank'] == 2:
                    short = cand
                    break
            if short is None:
                continue
            gap = data(phi, D, n + 1, a, beta, ys)
            check(gap['rank'] <= 1, 'gap image has rank at most one')
            rec = dict(
                name=name,
                beta=beta,
                D=D,
                n=n,
                short=short,
                gap=gap,
                anchor_y_odd=ex.oddpart(ys[n - D]),
            )
            if gap['rank']:
                A, B = gap['image'][0]
                check(B != 0, 'nonzero gap image B')
                ell = A + beta * B
                formula = F(2 ** (n - D + 1) * ys[n - D] * B, a ** (n - D))
                check(
                    formula.denominator == 1 and ell == formula,
                    'gap identity including denominator',
                )
                check(
                    ell % (short['quotient'] * 2 ** short['e']) == 0,
                    'short scalar image divides gap value',
                )
                r = short['quotient_away_from_a']
                forced = r // math.gcd(r, B)
                check(
                    ys[n - D] % forced == 0,
                    'forced divisor after B and multiplier payment',
                )
                rec.update(B_odd=ex.oddpart(B), forced_anchor_divisor=forced)
            result.append(rec)
    return result


def normalization_test():
    record = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    phi = ex.burst(306)
    beta = 27 * record['M']
    ys = []
    previous = 0
    for n, coefficient in enumerate(phi):
        numerator = coefficient + (beta if n == 0 else 3 * previous)
        check(numerator % 2 == 0, 'reset orbit series integral')
        previous = numerator // 2
        check(previous > 0, 'reset orbit series positive')
        ys.append(previous)
    res = []
    for D, L in [
        (9, 17),
        (17, 33),
        (24, 46),
        (32, 58),
        (40, 73),
        (60, 113),
        (80, 145),
        (80, 153),
    ]:
        rec = data(phi, D, L, 3, beta, ys)
        rec['name'] = 'burst_original_bank'
        res.append(rec)
    return res


def c1_counterexamples():
    out = []
    for e in [4, 8, 16]:
        basis = [[2**e, 0], [0, 2**e]]
        residues = [A + F(B, 3) for A, B in basis]
        check(
            all((r.numerator % 2**e == 0 for r in residues)),
            'nonintegral source containment',
        )
        check(
            min((ex.v2(r.numerator) for r in residues)) == e, 'exact common precision'
        )
        out.append(dict(e=e, f=[-1, 3], basis=basis, iota=2**e, l1_min=2**e))
    return out


def sign_control():
    word, _ = rel.orbit_word(5, 3, -1, 40)
    phi, _ = rel.series_from_word(word, 3, -1, 12)
    ys = rel.y_from_orbit(5, 3, -1, word, 12)
    Q = [3, -4, 0]
    A, B, _ = rel.evaluate(Q, phi, 2, 3, 12)
    beta = 2 * ys[0]
    check(Q[0] > F(2, 3) * abs(Q[1]), 'strict proposed cone guard')
    check(A + beta * B == 0, 'signed control is captured despite proposed cone guard')
    return dict(phi=phi, ys=ys, Q=Q, A=A, B=B, beta=beta)


def precision_of_image(phi, image, a=3):
    N = len(phi)
    modulus = 2**N
    f = (
        sum((c * pow(2, j, modulus) * pow(a, -j, modulus) for j, c in enumerate(phi)))
        % modulus
    )
    ps = [ex.v2((A - f * B) % modulus) for A, B in image]
    finite = [p for p in ps if p is not None]
    check(bool(finite), 'source precision below truncation threshold')
    return min(finite)


def retained_ray():
    D = 80
    phi = ex.burst(450)
    asset = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/burst_dual.json'
        ).read_text()
    )
    old = asset['source_choice']
    v = ex.evaluate(old, D)
    t = precision_of_image(phi, [v])
    g = math.gcd(v[0], 27 * v[1])
    check(v[0] * v[1] > 0, 'root-free retained ray')
    records = []
    for L in [
        145,
        149,
        153,
        154,
        155,
        156,
        157,
        158,
        159,
        160,
        161,
        162,
        164,
        166,
        170,
    ]:
        rows = ex.kernel(phi, D, L)
        if not rows:
            records.append(dict(L=L, rank=0))
            continue
        ex.full_check(rows, phi, D, L)
        vals = [ex.evaluate(row, D) for row in rows]
        H, U = fmpz_mat(vals).hnf(transform=True)
        Hrows = [[int(z) for z in r] for r in H.tolist()]
        ix = [i for i, r in enumerate(Hrows) if any(r)]
        images = [Hrows[i] for i in ix]
        rec = dict(L=L, rank=len(images))
        if len(images) != 2:
            records.append(rec)
            continue
        det = ex.determinant(*images)
        coordinates = [
            F(ex.determinant(v, images[1]), det),
            F(ex.determinant(images[0], v), det),
        ]
        mu = math.lcm(*(z.denominator for z in coordinates))
        cs = [int(mu * z) for z in coordinates]
        lifted = U * fmpz_mat(rows)
        lift = [
            sum((cs[i] * int(lifted[ix[i], j]) for i in range(2)))
            for j in range(2 * D + 2)
        ]
        check(
            ex.evaluate(lift, D) == [mu * z for z in v],
            'exact integral lift of least retained-ray multiple',
        )
        ex.pair_check(lift, phi, D, L)
        check(math.gcd(mu, *cs) == 1, 'minimal ray multiplier')
        e = precision_of_image(phi, images)
        true_e = precision_of_image(phi, [[mu * z for z in v]])
        check(true_e == t + ex.v2(mu), 'row precision follows ray scaling exactly')
        check(
            e - ex.v2(mu) <= t,
            'common precision cannot create primitive gain on same ray',
        )
        cost = ex.dot(ex.weights(D, 1, 27), list(map(abs, lift)))
        output = sum([abs(v[0]), 27 * abs(v[1])])
        rec.update(
            mu=mu,
            mu_v2=ex.v2(mu),
            e=e,
            guaranteed_primitive_precision=e - ex.v2(mu) - ex.v2(g),
            actual_primitive_precision=t - ex.v2(g),
            output_gain=e - ex.v2(mu) - math.log2(output) + math.log2(ex.oddpart(g)),
            coefficient_upper_gain=e - math.log2(cost) + math.log2(ex.oddpart(mu * g)),
            lift_max_bits=max(map(abs, lift)).bit_length(),
        )
        records.append(rec)
        print('ray', rec, flush=True)
    return dict(
        D=D, v=v, source_choice=old, exact_precision=t, content=g, records=records
    )


def binary_odd_control():
    phi = ex.binary(260)
    support = [i for i, c in enumerate(phi) if c]
    depths = [5] + [support[i + 1] - support[i] for i in range(len(support) - 1)]
    gaps = [1] * (len(depths) - 1)
    base = ex.realize(depths, gaps)
    period = 2 ** (base['T'] + 1)
    rows = ex.kernel(phi, 37, 74)
    vals = [ex.evaluate(r, 37) for r in rows]
    out = []
    for j in range(5):
        M = base['M'] + j * period
        beta = 243 * M
        ys = []
        for n, coeff in enumerate(phi[:75]):
            z = coeff + (beta if n == 0 else 3 * ys[-1])
            check(z % 2 == 0, 'binary finite source integral')
            ys.append(z // 2)
        rec = data(phi, 37, 74, 3, beta, ys)
        rec.update(M=M, period_multiple=j)
        out.append(rec)
    check(
        {r['quotient'] for r in out} == {1, 5},
        'odd transport is not universally vacuous',
    )
    return dict(depths=depths, gaps=gaps, base=base, period=period, rows=out)


def zero_gap_control():
    realizer = ex.realize([3, 1, 2, 2], [1, 1, 1])
    phi = [1, 2, 0, 4, 0]
    beta = 27 * realizer['M']
    ys = []
    for n, c in enumerate(phi[:5]):
        z = c + (beta if n == 0 else 3 * ys[-1])
        check(z % 2 == 0, 'zero-gap example integral orbit series')
        ys.append(z // 2)
    short = data(phi, 1, 2, 3, beta, ys)
    gap = data(phi, 1, 5, 3, beta, ys)
    check(
        short['rank'] == 2 and gap['rank'] == 0,
        'a later genuine gap can have zero image',
    )
    return dict(realizer=realizer, phi=phi, short=short, gap=gap, n=4, D=1)


def complete_release():
    records = []
    for kind, a, c, depth, gap in [
        ('binary', 3, 1, None, None),
        ('burst', 3, 1, None, None),
        ('plus_cycle', 3, 1, 1, 1),
        ('minus_cycle', 3, -1, 2, 1),
        ('five_cycle', 5, 1, 2, 3),
        ('rational_bank', 3, 1, 1, 2),
    ]:
        if kind in ('binary', 'burst'):
            phi = ex.source(kind, 300)
        else:
            phi = [0] * 300
            for j in range(300 // depth):
                phi[j * depth] = c * (2**gap - 1) * 2 ** (j * gap)
        nonconstant = [(j, z) for j, z in enumerate(phi) if j and z]
        first = nonconstant[0][0]
        gamma = ex.v2(nonconstant[0][1])
        check(
            all((ex.v2(z) >= gamma for j, z in nonconstant)),
            'global nonconstant minimum valuation',
        )
        for D in sorted(set([max(first, 4), max(first, 8), max(first, 16), 37, 80])):
            vs = []
            for j in range(D + 1):
                A = 2 ** (D - j) * sum(
                    (phi[i] * 2**i * a ** (j - i) for i in range(j + 1))
                )
                B = 2 ** (D - j) * a**j
                vs.append([A, B])
                if j:
                    check(
                        [2 * vs[j][k] - a * vs[j - 1][k] for k in (0, 1)]
                        == [2 ** (D + 1) * phi[j], 0],
                        'adjacent monomial vertical generator',
                    )
            image = [[int(z) for z in r] for r in fmpz_mat(vs).hnf().tolist() if any(r)]
            check(len(image) == 2, 'fully released image full rank')
            idx = abs(ex.determinant(*image))
            odd = ex.oddpart(math.gcd(*phi[1 : D + 1]))
            e = precision_of_image(phi, image, a=a)
            check(e == D + 1 + gamma, 'complete-release exact precision')
            check(idx == 2**e * odd, 'complete-release full exact index')
            check(odd <= ex.oddpart(nonconstant[0][1]), 'uniform bounded odd index')
            records.append(
                dict(
                    kind=kind,
                    a=a,
                    D=D,
                    L=D + 1,
                    gamma=gamma,
                    e=e,
                    odd_index=odd,
                    index=idx,
                )
            )
    return records


def emulated_exact_audit():
    phi, _ = rel.series_from_word(rel.random_word(0, 1000), 3, 1, 80)
    D, e = (8, 14)
    L = e
    basis = rel.build_lattice(
        phi, D, {n: max(e - n, 0) + (700 if n < L else 0) for n in range(D + 1, e)}, 3
    )
    exact = 0
    examples = []
    for Q in basis:
        residual = [
            sum((Q[k] * phi[n - k] for k in range(D + 1) if 0 < n - k))
            for n in range(D + 1, L)
        ]
        if not any(residual):
            exact += 1
        elif not examples:
            examples.append(dict(Q=Q, residual=residual))
    true = ex.kernel(phi, D, L)
    check(
        len(basis) == D + 1 and exact < len(basis),
        '700-bit congruence basis is not exact kernel',
    )
    check(len(true) < len(basis), 'exact source rank differs from congruence rank')
    return dict(
        D=D,
        L=L,
        congruence_rank=len(basis),
        exact_rank=len(true),
        zero_residual_rows=exact,
        counterexamples=examples,
    )


def hankel_test():
    records = []
    for name, x, a, c in [
        ('five7', 7, 5, 1),
        ('three_deep', 2**30 - 1, 3, 1),
        ('minus_cycle', 5, 3, -1),
    ]:
        word, _ = rel.orbit_word(x, a, c, 2000)
        phi, _ = rel.series_from_word(word, a, c, 100)
        ys = rel.y_from_orbit(x, a, c, word, 100)
        beta = 2 * ys[0]
        for D in [2, 3, 4, 8, 16, 32]:
            H = int(
                fmpz_mat(
                    [[ys[i + j] for j in range(D + 1)] for i in range(D + 1)]
                ).det()
            )
            if D <= 4:
                C = []
                for j in range(D + 1):
                    mat = [
                        [phi[i + k] for k in range(D + 1) if k != j]
                        for i in range(1, D + 1)
                    ]
                    C.append((-1) ** j * int(fmpz_mat(mat).det()))
                Q = list(reversed(C))
                P = ex.conv(Q, phi)[: D + 1]
                ex.pair_check(P + Q, phi, D, 2 * D + 1)
                A, B = ex.evaluate(P + Q, D, xden=a)
                check(
                    A + beta * B == 2 ** (2 * D + 1) * H,
                    'exact Hankel/cofactor bank identity',
                )
            record = dict(name=name, D=D, nonzero=bool(H))
            if H:
                record.update(
                    v2=ex.v2(H),
                    oddpart_bits=ex.oddpart(H).bit_length(),
                    oddpart_log=math.log2(ex.oddpart(H)),
                )
            records.append(record)
            print('hankel', record, flush=True)
    return records


def check_renewal_same_bank():
    payload = json.loads((OUT / 'direction_renewal.json').read_text())
    realizer = json.loads(
        (
            ROOT
            / 'wiki/theory/g1_tower/L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']
    M = realizer['M']
    phi = ex.prefix_series(realizer['depths'], realizer['gaps'], 306)
    roots = []
    directions = []
    for rec in payload['records']:
        b = rec['best']
        if b is None:
            continue
        D, L = (rec['D'], rec['L'])
        check(b['e'] < len(phi), 'precision paid by the one retained finite prefix')
        ex.pair_check(b['row'], phi, D, L)
        A, B = ex.evaluate(b['row'], D)
        check([A, B] == [b['A'], b['B']], 'renewal evaluations replay')
        check(
            precision_of_image(phi, [[A, B]]) == b['e'],
            'retained witness exact source precision',
        )
        check(
            not (B and -A % (27 * B) == 0 and -A // (27 * B) >= 1),
            'retained witness positive-integer root guard',
        )
        check(
            ex.dot(ex.weights(D, 1, 27), list(map(abs, b['row'])))
            == b['coefficient_cost'],
            'retained witness coefficient cost',
        )
        value = A + 27 * B * M
        check(
            value != 0 and value % 2 ** b['e'] == 0,
            'renewal form is nonzero at one original integer',
        )
        check(
            abs(value) <= M * b['coefficient_cost'],
            'complete coefficient price at original bank',
        )
        g = math.gcd(A, 27 * B)
        check(
            F(2) ** math.floor(b['gain']) * b['coefficient_cost']
            < 2 ** b['e'] * ex.oddpart(g),
            'retained witness exact paid margin',
        )
        primitive = [A // g, 27 * B // g]
        if next((z for z in primitive if z)) < 0:
            primitive = [-z for z in primitive]
        directions.append(primitive)
        roots.append(
            dict(
                D=D,
                L=L,
                same_sign=A * B > 0,
                primitive=primitive,
                exact_gain_floor=math.floor(b['gain']),
            )
        )
    check(
        len({tuple(r) for r in directions}) >= 3,
        'successful rows renew the primitive bank direction',
    )
    return dict(M=M, rows=roots)
