"""Exact tests of common raw exit squares, before content division.

All costs below are exhibited original-prefix costs, not all-scalar minima.
Finite positive-source data do not supply a divergent H2 occurrence theorem.
"""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


from collections import defaultdict
from fractions import Fraction
from math import gcd
from completion import best_progression, height, history, v2


def gcd_all(xs):
    g = 0
    for x in xs:
        g = gcd(g, x)
    return g


def row_add(x, y, m=1):
    return (x[0] + m * y[0], x[1] + m * y[1])


def row_scale(x, m):
    return (m * x[0], m * x[1])


def row_sum(rows, ws):
    return tuple((sum((w * r[j] for w, r in zip(ws, rows))) for j in (0, 1)))


def q_info(row, z):
    a, b = row
    e = a * z + b
    if not e:
        return dict(row=list(row), evaluation=0, excluded_before_valuation=True)
    g = gcd(a, b)
    return dict(
        row=list(row),
        content=g,
        primitive=[a // g, b // g],
        precision=v2(e // g),
        Q=str(Fraction(2 ** v2(e // g), height(a, b) // g)),
    )


def det3(rows):
    a, b, c = rows
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def kernel_coeff(z, p, sigma):
    d = v2(z)
    w = z // 2**d
    return {0: sigma * p**d * w + 1, d + 1: -sigma * w}


def evaluated_prefix_row(weights, H):
    return tuple((sum((w * H[t][j] for t, w in weights.items())) for j in (1, 2)))


def raw_square_coeff(exit_data, z, sigma):
    t, y, a, b, n = (exit_data[k] for k in ('t', 'y', 'a', 'b', 'n'))
    j = a * z + 2 * b
    second = sigma * (n * n // 2**t - j * y)
    return {t: j - second, t + 1: second}


def prefix_mix(exits, weights, z, sigma, H, kernel_shear=0, p=3):
    out = defaultdict(int)
    for ex, w in zip(exits, weights):
        for t, coef in raw_square_coeff(ex, z, sigma).items():
            out[t] += w * coef
    for t, coef in kernel_coeff(z, p, sigma).items():
        out[t] -= kernel_shear * coef
    out = {t: w for t, w in out.items() if w}
    rows = [ex['square'] for ex in exits]
    target = row_add(row_sum(rows, weights), (1, -z), -kernel_shear)
    require(
        evaluated_prefix_row(out, H) == target, 'evaluated_prefix_row(out, H) == target'
    )
    return dict(
        weights=out,
        exhibited_cost=sum(map(abs, out.values())),
        support=len(out),
        **q_info(target, z),
    )


def exact_joint_completion(exits, weights, z, p, sigma, H):
    raw = row_sum([ex['square'] for ex in exits], weights)
    e = raw[0] * z + raw[1]
    require(e, 'e')
    if e < 0:
        weights = [-w for w in weights]
        raw = row_scale(raw, -1)
        e = -e
    power = 2 ** v2(e)
    odd = e // power
    best_a = best_progression(z, power, 0, 1)
    delta = raw[0] - odd * best_a
    got = prefix_mix(exits, weights, z, sigma, H, delta, p)
    require(
        got['row'] == [odd * best_a, odd * (power - z * best_a)],
        "got['row'] == [odd * best_a, odd * (power - z * best_a)]",
    )
    got.update(kernel_shear=delta, removed_odd=odd, raw_precision=v2(e))
    return got


def extended_gcd(a, b):
    old_r, r, old_s, s, old_t, t = (abs(a), abs(b), 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_s, s = (s, old_s - q * s)
        old_t, t = (t, old_t - q * t)
    return (old_r, old_s * (1 if a >= 0 else -1), old_t * (1 if b >= 0 else -1))


def minimum_affine_l1(part, direction, prices):
    candidates = {0}
    for a, b in zip(part, direction):
        if b:
            floor = -a // b
            candidates.update((floor, floor + 1))

    def value(t):
        return sum(
            (price * abs(a + t * b) for a, b, price in zip(part, direction, prices))
        )

    t = min(candidates, key=lambda x: (value(x), x))
    return (t, [a + t * b for a, b in zip(part, direction)], value(t))


def smallest_residual(bank, z, p, sigma, H):
    """Fix A=0 and the least positive residual; minimize its prefix cost.

    The minimum ranges over the complete one-parameter raw representation
    family for this exact target. It is not an all-scalar direction minimum.
    """
    x = bank[0]
    a, b, u = (x[k] for k in ('a', 'b', 'u'))
    d = v2(z)
    v, M, s = (2**u, 2 ** (u - d), b // 2**d)
    Cs = [ex['a'] // a for ex in bank]
    Ds = [(ex['b'] - c * b) // v for ex, c in zip(bank, Cs)]
    Js = [2 * s * c * D + M * D * D for c, D in zip(Cs, Ds)]
    g, w1, w2 = extended_gcd(Js[1], Js[2])
    require(
        g > 0 and g % 2 == 0 and (w1 * Js[1] + w2 * Js[2] == g),
        'g > 0 and g % 2 == 0 and (w1 * Js[1] + w2 * Js[2] == g)',
    )
    require(gcd(g, p) == 1, 'gcd(g, p) == 1')
    determinant = Ds[1] * Ds[2] * (Cs[1] * Ds[2] - Cs[2] * Ds[1])
    require(
        determinant and 2 * determinant % g == 0,
        'determinant and 2 * determinant % g == 0',
    )
    part = [-w1 * Cs[1] ** 2 - w2 * Cs[2] ** 2, w1, w2]
    step = [-Js[2] // g * Cs[1] ** 2 + Js[1] // g * Cs[2] ** 2, Js[2] // g, -Js[1] // g]
    require(
        all((y['t'] >= x['t'] + 2 for x, y in zip(bank, bank[1:]))),
        "all((y['t'] >= x['t'] + 2 for x, y in zip(bank, bank[1:])))",
    )
    prices = [sum(map(abs, raw_square_coeff(ex, z, sigma).values())) for ex in bank]
    chosen_t, ws, cost = minimum_affine_l1(part, step, prices)
    _, coefficient_min_ws, coefficient_min_cost = minimum_affine_l1(part, step, [1] * 3)
    A = sum((w * c * c for w, c in zip(ws, Cs)))
    B = sum((w * c * D for w, c, D in zip(ws, Cs, Ds)))
    C = sum((w * D * D for w, D in zip(ws, Ds)))
    require(A == 0 and 2 * s * B + M * C == g, 'A == 0 and 2 * s * B + M * C == g')
    require(
        sum((w * ex['a'] ** 2 for w, ex in zip(ws, bank))) == 0,
        "sum((w * ex['a'] ** 2 for w, ex in zip(ws, bank))) == 0",
    )
    require(
        2 * sum((w * ex['a'] * ex['b'] for w, ex in zip(ws, bank))) == 2 * a * v * B,
        "2 * sum((w * ex['a'] * ex['b'] for w, ex in zip(ws, bank))) == 2 * a * v * B",
    )
    raw = prefix_mix(bank, ws, z, sigma, H, p=p)
    require(raw['exhibited_cost'] == cost, "raw['exhibited_cost'] == cost")
    require(
        tuple(raw['row']) == (2 * a * v * B, v * 2**d * g),
        "tuple(raw['row']) == (2 * a * v * B, v * 2 ** d * g)",
    )
    require(
        (raw['row'][0] * z + raw['row'][1]) % p != 0,
        "(raw['row'][0] * z + raw['row'][1]) % p != 0",
    )
    reduced = (a * B, 2**d * (g // 2))
    require(
        row_scale(reduced, 2 * v) == tuple(raw['row']),
        "row_scale(reduced, 2 * v) == tuple(raw['row'])",
    )
    require(
        (a * (z // 2**d) * B + g // 2) % (M // 2) == 0,
        '(a * (z // 2 ** d) * B + g // 2) % (M // 2) == 0',
    )
    B_step = sum((w * c * D for w, c, D in zip(step, Cs, Ds)))
    require(B_step % (M // 2) == 0, 'B_step % (M // 2) == 0')
    require(B_step, 'B_step')
    joint = exact_joint_completion(bank, ws, z, p, sigma, H)
    scan = []
    for t in range(chosen_t - 16, chosen_t + 17):
        ww = [j + t * k for j, k in zip(part, step)]
        row = row_sum([ex['square'] for ex in bank], ww)
        require(row[1] == v * 2**d * g, 'row[1] == v * 2 ** d * g')
        if row[0] * z + row[1] == 0:
            continue
        comp = exact_joint_completion(bank, ww, z, p, sigma, H)
        scan.append((Fraction(comp['Q']), -comp['exhibited_cost'], t, ww, comp))
    best = max(scan, key=lambda item: (item[0], item[1]))
    lifts = []
    gate = None
    if u - d >= 2:
        require(v2(g) == 1 and B % 2 and C % 2, 'v2(g) == 1 and B % 2 and C % 2')
        base_value = (raw['row'][0] * z + raw['row'][1]) // (v * v)
        require(base_value % 2, 'base_value % 2')
        require(base_value % p, 'base_value % p')
        tau = B_step // (M // 2)
        gap = bank[1]['u'] - u
        require(v2(tau) == gap, 'v2(tau) == gap')
        homogeneous_value = a * (z // 2**d) * tau
        require(v2(homogeneous_value) == gap, 'v2(homogeneous_value) == gap')
        require(homogeneous_value % p == 0, 'homogeneous_value % p == 0')
        for j in range(gap):
            for test_t in (-3, -1, 0, 1, 3):
                require(
                    v2(2**j * base_value + homogeneous_value * test_t) == j,
                    'v2(2 ** j * base_value + homogeneous_value * test_t) == j',
                )
                test_row = (
                    a * (B * 2**j + M // 2 * tau * test_t),
                    2**d * (g // 2) * 2**j,
                )
                require(
                    v2((test_row[0] * z + test_row[1]) // gcd(*test_row)) == u - 1,
                    'v2((test_row[0] * z + test_row[1]) // gcd(*test_row)) == u - 1',
                )
        gate = dict(
            gap=gap,
            normalized_base_value=base_value,
            normalized_homogeneous_value=homogeneous_value,
            tau=tau,
        )
        mult = 2**gap
        odd_homogeneous = homogeneous_value // mult
        for precision in (1, 4, 8, 16, 32, 64):
            modulus = 2**precision
            residue = -base_value * pow(odd_homogeneous, -1, modulus) % modulus
            affine_part = [mult * w + residue * k for w, k in zip(ws, step)]
            affine_direction = [modulus * k for k in step]
            j, lift_ws, lift_cost = minimum_affine_l1(
                affine_part, affine_direction, prices
            )
            test_row = row_sum([ex['square'] for ex in bank], lift_ws)
            require(
                (test_row[0] * z + test_row[1]) % p != 0,
                '(test_row[0] * z + test_row[1]) % p != 0',
            )
            t = residue + modulus * j
            out = prefix_mix(bank, lift_ws, z, sigma, H, p=p)
            require(
                out['exhibited_cost'] == lift_cost, "out['exhibited_cost'] == lift_cost"
            )
            bb = B + M // 2 * (tau // mult) * t
            reduced_lift = (a * bb, 2**d * (g // 2))
            require(
                row_scale(reduced_lift, 2 * v * mult) == tuple(out['row']),
                "row_scale(reduced_lift, 2 * v * mult) == tuple(out['row'])",
            )
            require(
                (reduced_lift[0] * z + reduced_lift[1]) % p != 0,
                '(reduced_lift[0] * z + reduced_lift[1]) % p != 0',
            )
            require(bb % 2, 'bb % 2')
            odd_content = gcd(*reduced_lift)
            require(g // 2 % odd_content == 0, 'g // 2 % odd_content == 0')
            require(odd_content == gcd(bb, g // 2), 'odd_content == gcd(bb, g // 2)')
            achieved = v2(base_value + odd_homogeneous * t)
            require(achieved >= precision, 'achieved >= precision')
            require(
                out['precision'] == u - 1 + achieved,
                "out['precision'] == u - 1 + achieved",
            )
            require(
                Fraction(out['Q'])
                == Fraction(
                    odd_content * 2 ** (u - 1 + achieved), height(*reduced_lift)
                ),
                "Fraction(out['Q']) == Fraction(odd_content * 2 ** (u - 1 + achieved), height(*reduced_lift))",
            )
            lifts.append(
                dict(
                    requested_extra_precision=precision,
                    achieved_extra_precision=achieved,
                    residual_multiplier=mult,
                    parameter=t,
                    weights=lift_ws,
                    reduced_leading_parameter=bb,
                    bounded_odd_content=odd_content,
                    original_prefix=out,
                )
            )
    return dict(
        z=z,
        p=p,
        sigma=sigma,
        times=[ex['t'] for ex in bank],
        Cs=Cs,
        Ds=Ds,
        normalized_residual=g,
        determinant=determinant,
        part=part,
        step=step,
        selected_parameter=chosen_t,
        prefix_min_weights=ws,
        coefficient_min_weights=coefficient_min_ws,
        coefficient_min_cost=coefficient_min_cost,
        prefix_prices=prices,
        B=B,
        C=C,
        reduced_row=reduced,
        raw=raw,
        joint_completion=joint,
        adaptive_scan_radius=16,
        adaptive_best_parameter=best[2],
        adaptive_best_weights=best[3],
        adaptive_best_completion=best[4],
        valuation_gate=gate,
        dyadic_lifts=lifts,
    )


def run():
    cases = [
        (704, 3, 1, 600),
        (28, 3, 1, 400),
        (77032, 3, 1, 700),
        (837800, 3, 1, 800),
        (63728128, 3, 1, 1200),
        (22, 5, 1, 1500),
        (4, 3, -1, 50),
    ]
    counts = dict(
        exits=0,
        pairs=0,
        triples=0,
        formal_quadruples=0,
        pure_coordinate_completions=0,
        nontrivial_transport=0,
        late_valuation_gates=0,
        priced_dyadic_lifts=0,
        sparse_residual_banks=0,
        genuine_pd_residual_banks=0,
        positive_cycle_controls=0,
        pd_local_inequalities=0,
    )
    pair_examples, triple_examples, formal_examples, residual_examples = (
        [],
        [],
        [],
        [],
    )
    for z, p, sigma, length in cases:
        H = history(z, p, sigma, length)
        d = v2(z)
        kap = (2 * p) ** d
        require(
            evaluated_prefix_row(kernel_coeff(z, p, sigma), H) == (1, -z),
            'evaluated_prefix_row(kernel_coeff(z, p, sigma), H) == (1, -z)',
        )
        if p == 5:
            require(
                all((y % 3 == 1 for y, _, _ in H)), 'all((y % 3 == 1 for y, _, _ in H))'
            )
        if sigma == -1:
            require(
                [x[0] for x in H[:4]] == [4, 6, 9, 4],
                '[x[0] for x in H[:4]] == [4, 6, 9, 4]',
            )
            require(
                (1, -4)[0] * z + (1, -4)[1] == 0, '(1, -4)[0] * z + (1, -4)[1] == 0'
            )
        exits = []
        for t in range(1, length - 100 if length > 100 else length - 1):
            y, a, e = H[t]
            if p == 3 and sigma == 1 and (y <= 3):
                break
            if y % 2 == 0 or H[t - 1][0] % 2:
                continue
            b = e - sigma * 2**t
            n = a * z + b
            k = v2(y - sigma)
            u = t + k
            q = n // 2**u
            require(v2(b) == d and gcd(a, b) == 1, 'v2(b) == d and gcd(a, b) == 1')
            require(
                q > 0 and q % 2 and (gcd(q, p) == 1),
                'q > 0 and q % 2 and (gcd(q, p) == 1)',
            )
            S = (a * a * z + 2 * a * b, b * b)
            power = 2 ** (2 * u)
            opta = best_progression(z, power, 0, kap)
            optb = power - z * opta
            delta = S[0] - q * q * opta
            require(delta % kap == 0, 'delta % kap == 0')
            require(
                b * b + delta * z == q * q * optb, 'b * b + delta * z == q * q * optb'
            )
            ex = dict(
                t=t,
                y=y,
                a=a,
                b=b,
                n=n,
                k=k,
                u=u,
                q=q,
                square=S,
                m=delta // kap,
                optb=optb,
            )
            require(
                evaluated_prefix_row(raw_square_coeff(ex, z, sigma), H) == S,
                'evaluated_prefix_row(raw_square_coeff(ex, z, sigma), H) == S',
            )
            exits.append(ex)
            counts['exits'] += 1
        for i, (x, y) in enumerate(zip(exits, exits[1:])):
            t, u, a, b, q = (x[k] for k in ('t', 'u', 'a', 'b', 'q'))
            h = y['t'] - u
            c = p**h
            K = sigma * (p**h - 2**h)
            v = 2**u
            D = v * K
            require(
                y['a'] == c * a and y['b'] == c * b + D,
                "y['a'] == c * a and y['b'] == c * b + D",
            )
            raw = row_add(y['square'], x['square'], -c * c)
            first = (2 * c * a, 2 * c * b + D)
            require(raw == row_scale(first, D), 'raw == row_scale(first, D)')
            require(gcd(*first) == 2, 'gcd(*first) == 2')
            require(gcd(*raw) == 2 * abs(D), 'gcd(*raw) == 2 * abs(D)')
            prim = (c * a, c * b + D // 2)
            require(
                prim[0] * z + prim[1] == 2 ** (u - 1) * (2 * c * q + K),
                'prim[0] * z + prim[1] == 2 ** (u - 1) * (2 * c * q + K)',
            )
            require((2 * c * q + K) % 2, '(2 * c * q + K) % 2')
            g = gcd(b, y['b'])
            require(g == 2**d * gcd(b // 2**d, K), 'g == 2 ** d * gcd(b // 2 ** d, K)')
            cancel = [(y['b'] // g) ** 2, -((b // g) ** 2)]
            cr = row_sum([x['square'], y['square']], cancel)
            require(cr[1] == 0, 'cr[1] == 0')
            if sigma == 1 and b > 0:
                require(
                    sum(map(abs, cancel)) > (b // 2**d) ** 2,
                    'sum(map(abs, cancel)) > (b // 2 ** d) ** 2',
                )
            main_term = 2 * c * b * D + D * D
            error = y['q'] ** 2 * y['optb'] - c * c * q * q * x['optb']
            drift = y['m'] - c * c * x['m']
            require(
                kap * z * drift == -main_term + error,
                'kap * z * drift == -main_term + error',
            )
            require(
                abs(error) <= kap * z * (y['q'] ** 2 + c * c * q * q),
                "abs(error) <= kap * z * (y['q'] ** 2 + c * c * q * q)",
            )
            if sigma == 1:
                require(
                    Fraction(q, v * v) < Fraction(z * p**t, 8**t * 2 ** (3 * x['k'])),
                    "Fraction(q, v * v) < Fraction(z * p ** t, 8 ** t * 2 ** (3 * x['k']))",
                )
            counts['pairs'] += 1
            if i == 4 or (sigma == -1 and i == 0):
                pair_examples.append(
                    dict(
                        z=z,
                        p=p,
                        sigma=sigma,
                        times=[t, y['t']],
                        h=h,
                        c=c,
                        K=K,
                        common_square_weights=[-c * c, 1],
                        primitive=prim,
                        odd_evaluation_factor=2 * c * q + K,
                        first_difference=q_info(raw, z),
                        original_prefix=prefix_mix(
                            [x, y], [-c * c, 1], z, sigma, H, p=p
                        ),
                        constant_cancel_weights=cancel,
                        constant_cancel_Q=q_info(cr, z),
                        main_term=main_term,
                        error=error,
                        retuning_drift=drift,
                        error_over_main=str(Fraction(error, main_term))
                        if main_term
                        else None,
                    )
                )
        for i in range(len(exits) - 2):
            bank = exits[i : i + 3]
            x = bank[0]
            a, b, u = (x[k] for k in ('a', 'b', 'u'))
            v = 2**u
            M, s = (2 ** (u - d), b // 2**d)
            Cs = [ex['a'] // a for ex in bank]
            Ds = [(ex['b'] - c * b) // v for ex, c in zip(bank, Cs)]
            require(
                all((ex['b'] == c * b + v * D for ex, c, D in zip(bank, Cs, Ds))),
                "all((ex['b'] == c * b + v * D for ex, c, D in zip(bank, Cs, Ds)))",
            )
            Es = [ex['b'] ** 2 - c * c * b * b for ex, c in zip(bank, Cs)]
            gg = gcd(Es[1], Es[2])
            require(gg, 'gg')
            w1, w2 = (Es[2] // gg, -Es[1] // gg)
            ws = [-w1 * Cs[1] ** 2 - w2 * Cs[2] ** 2, w1, w2]
            A = sum((w * c * c for w, c in zip(ws, Cs)))
            B = sum((w * c * D for w, c, D in zip(ws, Cs, Ds)))
            C = sum((w * D * D for w, D in zip(ws, Ds)))
            require(
                A == 0 and 2 * s * B + M * C == 0, 'A == 0 and 2 * s * B + M * C == 0'
            )
            require(B % (M // 2) == 0, 'B % (M // 2) == 0')
            tau = B // (M // 2)
            require(C == -s * tau, 'C == -s * tau')
            require(tau, 'tau')
            if u - d >= 2:
                require(v2(tau) == bank[1]['u'] - u, "v2(tau) == bank[1]['u'] - u")
                counts['late_valuation_gates'] += 1
            raw = row_sum([ex['square'] for ex in bank], ws)
            require(raw == (a * v * M * tau, 0), 'raw == (a * v * M * tau, 0)')
            require(
                Fraction(2 ** v2(raw[0] * z // gcd(*raw)), 1) == 2**d,
                'Fraction(2 ** v2(raw[0] * z // gcd(*raw)), 1) == 2 ** d',
            )
            cost = sum(map(abs, ws))
            CB = max((abs(c * D) for c, D in zip(Cs, Ds)))
            CC = max((D * D for D in Ds))
            require(
                cost * CB >= M // 2 and cost * CC >= abs(s),
                'cost * CB >= M // 2 and cost * CC >= abs(s)',
            )
            span = bank[-1]['t'] - x['t']
            require(
                max(Cs) <= p**span and max(map(abs, Ds)) <= p**span,
                'max(Cs) <= p ** span and max(map(abs, Ds)) <= p ** span',
            )
            require(
                cost * p ** (2 * span) >= max(M // 2, abs(s)),
                'cost * p ** (2 * span) >= max(M // 2, abs(s))',
            )
            ms = sum((w * ex['m'] for w, ex in zip(ws, bank)))
            residual = sum((w * ex['q'] ** 2 * ex['optb'] for w, ex in zip(ws, bank)))
            require(kap * z * ms == residual, 'kap * z * ms == residual')
            completed_raw = row_add(raw, (1, -z), -kap * ms)
            require(
                completed_raw[0] * z + completed_raw[1] == raw[0] * z,
                'completed_raw[0] * z + completed_raw[1] == raw[0] * z',
            )
            counts['triples'] += 1
            counts['nontrivial_transport'] += 1
            if i in (0, 4):
                joint = exact_joint_completion(bank, ws, z, p, sigma, H)
                residual_examples.append(smallest_residual(bank, z, p, sigma, H))
                counts['priced_dyadic_lifts'] += len(
                    residual_examples[-1]['dyadic_lifts']
                )
                counts['pure_coordinate_completions'] += 1
                triple_examples.append(
                    dict(
                        z=z,
                        p=p,
                        sigma=sigma,
                        times=[ex['t'] for ex in bank],
                        Cs=Cs,
                        Ds=Ds,
                        weights=ws,
                        square_weight_cost=cost,
                        base_denominator=M,
                        base_odd_numerator=s,
                        tau=tau,
                        B=B,
                        C=C,
                        exact_cost_lower_bound=str(
                            max(Fraction(M, 2 * CB), Fraction(abs(s), CC))
                        ),
                        raw=prefix_mix(bank, ws, z, sigma, H, p=p),
                        individual_completions_combined_before_division=prefix_mix(
                            bank, ws, z, sigma, H, kap * ms, p
                        ),
                        joint_completion=joint,
                    )
                )
        for i in range(len(exits) - 3):
            bank = exits[i : i + 4]
            x = bank[0]
            v = 2 ** x['u']
            Cs = [ex['a'] // x['a'] for ex in bank]
            Ds = [(ex['b'] - c * x['b']) // v for ex, c in zip(bank, Cs)]
            cols = [[c * c, c * D, D * D] for c, D in zip(Cs, Ds)]
            ws = [(-1) ** j * det3(cols[:j] + cols[j + 1 :]) for j in range(4)]
            g = gcd_all(ws)
            require(g, 'g')
            ws = [w // g for w in ws]
            require(
                all(
                    (
                        sum((w * col[j] for w, col in zip(ws, cols))) == 0
                        for j in range(3)
                    )
                ),
                'all((sum((w * col[j] for w, col in zip(ws, cols))) == 0 for j in range(3)))',
            )
            require(
                row_sum([ex['square'] for ex in bank], ws) == (0, 0),
                "row_sum([ex['square'] for ex in bank], ws) == (0, 0)",
            )
            counts['formal_quadruples'] += 1
            if i == 0:
                formal_examples.append(
                    dict(
                        z=z,
                        p=p,
                        sigma=sigma,
                        times=[ex['t'] for ex in bank],
                        weights=ws,
                        square_weight_cost=sum(map(abs, ws)),
                        original_prefix=prefix_mix(bank, ws, z, sigma, H, p=p),
                        excluded='identically zero polynomial before evaluation',
                    )
                )
        for i in (0, 4):
            if i + 5 >= len(exits):
                continue
            bank = [exits[j] for j in (i, i + 2, i + 5)]
            res = smallest_residual(bank, z, p, sigma, H)
            res['selection'] = 'sparse actual exits, indices i,i+2,i+5'
            residual_examples.append(res)
            counts['sparse_residual_banks'] += 1
            counts['priced_dyadic_lifts'] += len(res['dyadic_lifts'])
        if p == 3 and sigma == 1:
            cycle_start = next((t for t, (y, _, _) in enumerate(H) if y == 2))
            require(
                [x[0] for x in H[cycle_start : cycle_start + 3]] == [2, 3, 2],
                '[x[0] for x in H[cycle_start:cycle_start + 3]] == [2, 3, 2]',
            )
            future_max = 3 - 2 * cycle_start
            anchors = defaultdict(list)
            for t in range(cycle_start - 1, -1, -1):
                depth = v2(H[t][0])
                hh = 3 * depth - 2 * t
                if hh >= future_max and 1 <= depth <= 3:
                    exit_t = t + depth
                    suffix_k = v2(H[exit_t][0] - 1)
                    next_h = v2(H[exit_t + suffix_k][0])
                    require(
                        3 * next_h <= 5 * depth + 2 * suffix_k,
                        '3 * next_h <= 5 * depth + 2 * suffix_k',
                    )
                    counts['pd_local_inequalities'] += 1
                    anchors[t + depth].append(dict(time=t, depth=depth))
                future_max = max(future_max, hh)
            selected = [
                ex for ex in exits if ex['t'] in anchors and ex['t'] < cycle_start
            ]
            selections = [list(range(3))]
            if len(selected) >= 6:
                selections.append([1, 3, 5])
            for indices in selections:
                if max(indices) >= len(selected):
                    continue
                bank = [selected[j] for j in indices]
                res = smallest_residual(bank, z, p, sigma, H)
                res['selection'] = (
                    'exits reached from actual global pd anchors of depths 1..3'
                )
                res['pd_anchors'] = [anchors[ex['t']] for ex in bank]
                res['cycle_start'] = cycle_start
                residual_examples.append(res)
                counts['genuine_pd_residual_banks'] += 1
                counts['priced_dyadic_lifts'] += len(res['dyadic_lifts'])
    cycle_H = history(2, 3, 1, 60)
    require(
        all((y == (2 if t % 2 == 0 else 3) for t, (y, _, _) in enumerate(cycle_H))),
        'all((y == (2 if t % 2 == 0 else 3) for t, (y, _, _) in enumerate(cycle_H)))',
    )
    for r in range(1, 25):
        t = 2 * r + 1
        a = cycle_H[t][1]
        b = cycle_H[t][2] - 2**t
        M, s = (2**t, b // 2)
        require(s == M - a and a == 3 ** (r + 1), 's == M - a and a == 3 ** (r + 1)')
        j1, j2 = (3 * s + M // 2, 63 * s + 49 * M // 2)
        require(gcd(j1, j2) == 1, 'gcd(j1, j2) == 1')
        require(j2 - 21 * j1 == 14 * M, 'j2 - 21 * j1 == 14 * M')
        require(j1 % 7 and j1 % 2, 'j1 % 7 and j1 % 2')
        counts['positive_cycle_controls'] += 1
    data = dict(
        counts=counts,
        pair_examples=pair_examples,
        triple_examples=triple_examples,
        formal_examples=formal_examples,
        residual_examples=residual_examples,
        positive_cycle_control=dict(
            z=2,
            exit_times='2r+1,2r+3,2r+5; r>=1',
            pd_anchor_depth=1,
            Cs=[1, 3, 9],
            Ds=[0, 1, 7],
            g0=1,
            scope='H2 alone, without DIV, does not force growing g0',
        ),
    )
    return data
