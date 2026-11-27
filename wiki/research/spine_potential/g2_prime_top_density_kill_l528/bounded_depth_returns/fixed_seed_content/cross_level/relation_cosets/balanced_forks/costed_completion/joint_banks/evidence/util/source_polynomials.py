"""Exact source polynomials checks. Called by ../main.py; all failures survive python -O."""

from __future__ import annotations


def run():
    import sys
    from pathlib import Path

    util = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
    sys.path.insert(0, str(util))
    import sys
    from fractions import Fraction
    from functools import reduce
    from math import gcd, lcm
    from pathlib import Path

    import sympy as sp
    from completion import bank_data
    from forks import fork_data, xgcd
    from histories import history, odd, pd_times, v2

    X = sp.Symbol('X')
    cuts = [(1, (13, 22, 46)), (2, (12, 37, 41)), (2, (21, 37, 41))]
    source = 704
    H = history(source, 3, 10000)
    ds, pd = pd_times(H[0], len(H[0]) - 1)
    rs = [fork_data(H, 3, d, *abc) for d, abc in cuts]
    if not all((pd[t] and pd[t + 1] for r in rs for t in r['starts'])):
        raise AssertionError(
            "Exact obligation: all((pd[t] and pd[t + 1] for r in rs for t in r['starts']))"
        )
    rows = []
    polys = []
    kappas = []
    for r in rs:
        U, V = map(sp.Matrix, (r['U'], r['V']))
        M = max(r['starts']) + 1 + r['d']
        up, vp = (U[0] * X + U[1], V[0] * X + V[1])
        row = (3 * vp * U - up * V) / 2**M
        row = row.applyfunc(sp.expand)
        ev = sp.expand(row[0] * X + row[1])
        if not sp.expand(ev - 2 * up * vp / 2**M) == 0:
            raise AssertionError(
                'Exact obligation: sp.expand(ev - 2 * up * vp / 2 ** M) == 0'
            )
        if not all(
            (int(row[j].subs(X, source)) == r['g'] * r['F'][j] for j in range(2))
        ):
            raise AssertionError(
                "Exact obligation: all((int(row[j].subs(X, source)) == r['g'] * r['F'][j] for j in range(2)))"
            )
        kap = sp.det(sp.Matrix.hstack(U, V)) / 2**M
        if not kap.is_Integer:
            raise AssertionError('Exact obligation: kap.is_Integer')
        if not int(kap) == r['g'] * bank_data(H, r)['K'][0]:
            raise AssertionError(
                "Exact obligation: int(kap) == r['g'] * bank_data(H, r)['K'][0]"
            )
        rows.append(row)
        polys.append(ev)
        kappas.append(int(kap))
    T, ones, E = (53, 37, 314752798008263616)
    a, b = (3**ones, E - 2**T)
    if not gcd(a, b) == 1:
        raise AssertionError('Exact obligation: gcd(a, b) == 1')
    zeta = -sp.Rational(b, a)
    target = (a * X + b) ** 2
    mat = sp.Matrix(
        [[sp.Poly(p, X).coeff_monomial(X**j) for p in polys] for j in range(3)]
    )
    rhs = sp.Matrix([sp.Poly(target, X).coeff_monomial(X**j) for j in range(3)])
    if not mat.det() != 0:
        raise AssertionError('Exact obligation: mat.det() != 0')
    rat_weights = mat.inv() * rhs
    scale = lcm(*(int(w.q) for w in rat_weights))
    weights = [int(scale * w) for w in rat_weights]
    joint = sum((w * r for w, r in zip(weights, rows)), sp.zeros(2, 1))
    joint = joint.applyfunc(sp.expand)
    if not sp.expand(joint[0] * X + joint[1] - scale * target) == 0:
        raise AssertionError(
            'Exact obligation: sp.expand(joint[0] * X + joint[1] - scale * target) == 0'
        )
    coefmat = sp.Matrix(
        [
            [joint[0].coeff(X), joint[0].subs(X, 0)],
            [joint[1].coeff(X), joint[1].subs(X, 0)],
        ]
    )
    det = sp.factor(coefmat.det())
    if not all((c.is_Integer for c in coefmat)):
        raise AssertionError('Exact obligation: all((c.is_Integer for c in coefmat))')
    out = dict(
        cuts=cuts,
        bank_polynomials=[str(p) for p in polys],
        polynomial_matrix_rank=mat.rank(),
        polynomial_matrix_determinant=str(mat.det()),
        kappas=kappas,
        prefix=[a, b],
        target_root=str(zeta),
        weights=weights,
        target_multiplier=scale,
        joint_row=[str(x) for x in joint],
        coefficient_matrix=[[int(coefmat[i, j]) for j in range(2)] for i in range(2)],
        coefficient_determinant=str(det),
        evaluations=[],
    )
    for z in [source, source + 2 * 2**53]:
        Hz = history(z, 3, 10000)
        dz, pdz = pd_times(Hz[0], len(Hz[0]) - 1)
        rz = [fork_data(Hz, 3, d, *abc) for d, abc in cuts]
        if Hz[0][-1] not in (2, 3):
            raise AssertionError('Exact obligation: Hz[0][-1] in (2, 3)')
        if not all((pdz[t] and pdz[t + 1] for r in rz for t in r['starts'])):
            raise AssertionError(
                "Exact obligation: all((pdz[t] and pdz[t + 1] for r in rz for t in r['starts']))"
            )
        raw_weights = [w * r['g'] for w, r in zip(weights, rz)]
        raw = [sum((w * r['F'][j] for w, r in zip(raw_weights, rz))) for j in range(2)]
        if not raw == [int(c.subs(X, z)) for c in joint]:
            raise AssertionError(
                'Exact obligation: raw == [int(c.subs(X, z)) for c in joint]'
            )
        ev = raw[0] * z + raw[1]
        if not ev == scale * (a * z + b) ** 2:
            raise AssertionError('Exact obligation: ev == scale * (a * z + b) ** 2')
        g = gcd(*raw)
        prim = [c // g for c in raw]
        eprim = ev // g
        prefval = a * z + b
        Q = Fraction(2 ** v2(eprim), sum(map(abs, prim)))
        prefQ = Fraction(2 ** v2(prefval), a + b)
        out['evaluations'].append(
            dict(
                source=z,
                g=[r['g'] for r in rz],
                gw=[[r['gw1'], r['gw2']] for r in rz],
                raw_weights=raw_weights,
                raw_cost=sum(map(abs, raw_weights)),
                raw=raw,
                content=g,
                primitive=prim,
                primitive_value=eprim,
                precision=v2(eprim),
                odd_primitive_value=odd(eprim),
                Q=str(Q),
                prefix_Q=str(prefQ),
                comparison=str(Q / prefQ),
                content_divides_coefficient_determinant=int(det) % g == 0,
            )
        )
    global_content = reduce(gcd, (abs(int(c)) for c in coefmat))
    normalized = (joint / global_content).applyfunc(sp.expand)
    out['global_coefficient_content'] = global_content
    out['normalized_joint'] = [str(c) for c in normalized]
    out['normalized_evaluation_multiplier'] = str(sp.Rational(scale, global_content))
    out['normalized_determinant'] = str(det / global_content**2)
    out['formal_component_gcd'] = str(sp.gcd(normalized[0], normalized[1]))
    for r in rs:
        for t in r['starts']:
            for start in (t, t + 1):
                if not all(
                    (
                        3 * ds[j] - 2 * (j - start) <= 3 * ds[start]
                        for j in range(start, T)
                    )
                ):
                    raise AssertionError(
                        'Exact obligation: all((3 * ds[j] - 2 * (j - start) <= 3 * ds[start] for j in range(start, T)))'
                    )
                if not 3 - 2 * (T - start) <= 3 * ds[start]:
                    raise AssertionError(
                        'Exact obligation: 3 - 2 * (T - start) <= 3 * ds[start]'
                    )
    k0, period = (91889544775706953, 300189270593998242)
    if not pow(2, k0, a) == 35228:
        raise AssertionError('Exact obligation: pow(2, k0, a) == 35228')
    if not period == 2 * 3**36:
        raise AssertionError('Exact obligation: period == 2 * 3 ** 36')
    if not pow(2, period, a) == 1:
        raise AssertionError('Exact obligation: pow(2, period, a) == 1')
    c = int(sp.Rational(scale, global_content))
    kappa = int(normalized[0].subs(X, 0)) - c * a * b
    if not normalized == sp.Matrix(
        [c * a * (a * X + b) + kappa, c * b * (a * X + b) - kappa * X]
    ):
        raise AssertionError(
            'Exact obligation: normalized == sp.Matrix([c * a * (a * X + b) + kappa, c * b * (a * X + b) - kappa * X])'
        )
    if not sp.expand(normalized[0] * X + normalized[1] - c * (a * X + b) ** 2) == 0:
        raise AssertionError(
            'Exact obligation: sp.expand(normalized[0] * X + normalized[1] - c * (a * X + b) ** 2) == 0'
        )
    dodd = gcd(abs(kappa), odd(c))
    if not c % 2 == 1:
        raise AssertionError('Exact obligation: c % 2 == 1')
    if not T + k0 > v2(kappa):
        raise AssertionError('Exact obligation: T + k0 > v2(kappa)')
    lead_height = abs(c * a * a) + abs(c * a * b - kappa)
    ratio_limit = Fraction(dodd * a * (a + b), lead_height)
    source_limit = Fraction(dodd * a * a, lead_height)
    out['lift_family'] = dict(
        k0=k0,
        period=period,
        all_three_banks_global_pd=True,
        c=c,
        kappa=kappa,
        v2_kappa=v2(kappa),
        odd_content=dodd,
        normalized_full_content=2 ** v2(kappa) * dodd,
        primitive_precision='106 + 2*k - ' + str(v2(kappa)),
        primitive_odd_value=odd(c) // dodd,
        Q_over_prefix_Q_limit=str(ratio_limit),
        Q_over_source_limit=str(source_limit),
        raw_cost_uniform_upper=sum((abs(w) * abs(k) for w, k in zip(weights, kappas))),
    )
    raw_kappa = global_content * kappa
    kernel_gcd = reduce(gcd, (abs(k) for k in kappas))
    raw_c = scale
    out['square_completion'] = dict(
        raw_kappa=raw_kappa,
        kernel_gcd=kernel_gcd,
        odd_multiplier=odd(raw_c),
        necessary_congruence_gcd=gcd(kernel_gcd, odd(raw_c)),
        removable_at_constant_kernel_level=raw_kappa % gcd(kernel_gcd, odd(raw_c)) == 0,
    )
    g12, bx, by = xgcd(kappas[0], kappas[1])
    kg, bz, bw = xgcd(g12, kappas[2])
    if not kg == kernel_gcd:
        raise AssertionError('Exact obligation: kg == kernel_gcd')
    bez = [bx * bz, by * bz, bw]
    if not sum((t * k for t, k in zip(bez, kappas))) == kg:
        raise AssertionError(
            'Exact obligation: sum((t * k for t, k in zip(bez, kappas))) == kg'
        )
    dd = gcd(scale, kg)
    if not raw_kappa % dd == 0:
        raise AssertionError('Exact obligation: raw_kappa % dd == 0')
    modulus = kg // dd
    kres = raw_kappa // dd * pow(scale // dd, -1, modulus) % modulus
    dres = (a * b - kres) % modulus
    delta_near_zero = dres if dres <= modulus // 2 else dres - modulus

    def raw_completion(delta, z=None):
        kap = a * b - delta
        if not (scale * kap - raw_kappa) % kg == 0:
            raise AssertionError(
                'Exact obligation: (scale * kap - raw_kappa) % kg == 0'
            )
        h = (scale * kap - raw_kappa) // kg
        zero_weights = [h * t for t in bez]
        new = joint + sum(
            (t * k * sp.Matrix([1, -X]) for t, k in zip(zero_weights, kappas)),
            sp.zeros(2, 1),
        )
        targetrow = sp.Matrix([a * a * X + 2 * a * b - delta, b * b + delta * X])
        if not all((sp.expand(new[j] - scale * targetrow[j]) == 0 for j in range(2))):
            raise AssertionError(
                'Exact obligation: all((sp.expand(new[j] - scale * targetrow[j]) == 0 for j in range(2)))'
            )
        rec = dict(
            delta=delta,
            kappa=kap,
            denormalized_zero_weights=zero_weights,
            lift_Q_over_source_limit=str(Fraction(a * a, a * a + abs(delta))),
            lift_Q_over_prefix_limit=str(Fraction(a * (a + b), a * a + abs(delta))),
            uniform_raw_cost_upper=sum(
                (
                    (abs(w) + abs(t)) * abs(k)
                    for w, t, k in zip(weights, zero_weights, kappas)
                )
            ),
        )
        if z is not None:
            Hz = history(z, 3, 10000)
            rz = [fork_data(Hz, 3, d, *abc) for d, abc in cuts]
            raw_fw = [w * r['g'] for w, r in zip(weights, rz)]
            raw_kw = [w * r['g'] for w, r in zip(zero_weights, rz)]
            target_at_z = [int(x.subs(X, z)) for x in targetrow]
            raw_at_z = [
                sum(
                    (
                        w * r['F'][j] + t * bank_data(Hz, r)['K'][j]
                        for w, t, r in zip(raw_fw, raw_kw, rz)
                    )
                )
                for j in range(2)
            ]
            if not raw_at_z == [scale * x for x in target_at_z]:
                raise AssertionError(
                    'Exact obligation: raw_at_z == [scale * x for x in target_at_z]'
                )
            gg = gcd(*target_at_z)
            pe = (a * z + b) ** 2 // gg
            height = sum(map(abs, target_at_z)) // gg
            rec.update(
                source=z,
                raw_first_weights=raw_fw,
                raw_zero_weights=raw_kw,
                raw_cost=sum(map(abs, raw_fw)) + sum(map(abs, raw_kw)),
                normalized_row=target_at_z,
                normalized_content=gg,
                primitive=[x // gg for x in target_at_z],
                primitive_value=pe,
                primitive_precision=v2(pe),
                primitive_odd_value=odd(pe),
                Q=str(Fraction(2 ** v2(pe), height)),
            )
        return rec

    out['polynomial_completion'] = dict(
        kernel_bezout=bez,
        delta_residue=dres,
        delta_modulus=modulus,
        nearest_zero=raw_completion(delta_near_zero, source),
    )
    n = a * source + b
    q = odd(n)
    q2 = q * q
    if not gcd(modulus, q2) == 1:
        raise AssertionError('Exact obligation: gcd(modulus, q2) == 1')
    delta_target = (2 * a * n - a * a * source) % q2
    delta0 = dres + modulus * ((delta_target - dres) * pow(modulus, -1, q2) % q2)
    spacing = modulus * q2
    desired = Fraction(-b * b, source)
    j0 = (desired - delta0) // spacing
    choices = [delta0 + j * spacing for j in (j0, j0 + 1)]

    def target_height(delta):
        return abs(a * a * source + 2 * a * b - delta) + abs(b * b + delta * source)

    delta_best = min(choices, key=target_height)
    if not (a * a * source + 2 * a * b - delta_best) % q2 == 0:
        raise AssertionError(
            'Exact obligation: (a * a * source + 2 * a * b - delta_best) % q2 == 0'
        )
    pure = raw_completion(delta_best, source)
    if not pure['primitive_odd_value'] == 1:
        raise AssertionError("Exact obligation: pure['primitive_odd_value'] == 1")
    if not Fraction(pure['Q']) <= source:
        raise AssertionError("Exact obligation: Fraction(pure['Q']) <= source")
    pure.update(
        odd_prefix_value=q,
        delta_spacing=spacing,
        residual_to_source=str(Fraction(source) - Fraction(pure['Q'])),
    )
    out['actual_source_pure_completion'] = pure
    out['all_tests_passed'] = True
    return out
