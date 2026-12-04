"""Normal forms, scoped germ controls and ordinary ternary quotient repairs."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

from util.arithmetic import (
    compositions,
    primitive_period,
    profile,
    require,
    rho,
    target,
    valuation,
)
from util.finite_correction import finite_columns
from util.crossing_shift import seam_and_controls

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def frac(x):
    return str(x)


def ternary_fold(p, forcing):
    """Select (P+Q)/3 or |P-Q|/3 by the preceding height parity."""
    t = p['t']
    P = [forcing * x for x in p['P'][:t]]
    Q = [forcing * x for x in p['Q'][:t]]
    mode = ['sum' if p['H'][(i - 1) % t] % 2 else 'difference' for i in range(t)]
    R = [(x + y) / 3 if m == 'sum' else abs(x - y) / 3 for x, y, m in zip(P, Q, mode)]
    require(all((x > 0 for x in R)), 'all((x > 0 for x in R))')
    residual = [(1 << p['alpha'][i]) * R[(i + 1) % t] - 3 * R[i] for i in range(t)]
    require(
        p['D'] * R[0] == sum((c * f for c, f in zip(p['c'], residual))),
        "p['D'] * R[0] == sum((c * f for c, f in zip(p['c'], residual)))",
    )
    ordinary = all((x.denominator == 1 for x in R))
    q = [valuation(x.numerator) - valuation(x.denominator) for x in R]
    beta = [p['alpha'][i] + q[(i + 1) % t] - q[i] for i in range(t)]
    literal = [f == forcing * F(2) ** z for f, z in zip(residual, q)]
    return dict(
        mode=mode,
        row=list(map(frac, R)),
        ordinary=ordinary,
        q=q,
        beta=beta,
        residual=list(map(frac, residual)),
        unit_ratios=list(
            map(frac, [f / F(2) ** z / forcing for f, z in zip(residual, q)])
        ),
        literal_edges=literal,
        target=ordinary and all(literal) and (min(beta) > 0),
    )


def normal_form_test():
    """Check the elementary sign-crossing proof on complete small word sets."""
    counts = []
    for t, a in ((1, 1), (1, 2), (3, 5), (3, 6), (5, 8), (5, 9)):
        total = changed = 0
        for w in compositions(2 * t, 2 * a):
            total += 1
            hs = [sum((w + w)[i : i + t]) - a for i in range(2 * t)]
            cuts = [i for i, h in enumerate(hs) if 0 <= h < w[(i + t - 1) % (2 * t)]]
            require(cuts, 'cuts')
            if any((h != 0 for h in hs)):
                crossing = [i for i, h in enumerate(hs) if hs[i - 1] < 0 <= h]
                require(
                    crossing and all((i in cuts for i in crossing)),
                    'crossing and all((i in cuts for i in crossing))',
                )
                changed += 1
            for i in cuts:
                h = hs[i]
                wr = w[i:] + w[:i]
                v1 = wr[: t - 1] + (wr[t - 1] - h,)
                v2 = wr[t:-1] + (wr[-1] + h,)
                require(
                    min(v1 + v2) > 0 and sum(v1) == sum(v2) == a,
                    'min(v1 + v2) > 0 and sum(v1) == sum(v2) == a',
                )
                require(
                    rho(v1) == rho(wr[:t]) and rho(v2) == rho(wr[t:]),
                    'rho(v1) == rho(wr[:t]) and rho(v2) == rho(wr[t:])',
                )
        counts.append(dict(t=t, a=a, words=total, nonzero_height=changed))
    return counts


def analytic_tests(p):
    """Exact identities that delimit, rather than extend, the germ theorem."""
    lam = F(3 ** p['t'], 1 << p['a'])
    for s, u in product(range(-3, 4), repeat=2):
        require(abs(-lam * u) == lam * abs(u), 'abs(-lam * u) == lam * abs(u)')
    u0 = p['U'][0]
    eps = abs(u0) / 10
    R = lambda u: u0 - lam * (u - u0)
    A = lambda y: abs(u0) + lam * (y - abs(u0))
    delta = abs(R(u0 + eps)) - A(abs(u0 + eps))
    require(delta != 0, 'delta != 0')
    for S in range(-5, 6):
        require(
            F(3 * S + 5, 8) / 5 == F(3, 8) * F(S, 5) + F(1, 8),
            'F(3 * S + 5, 8) / 5 == F(3, 8) * F(S, 5) + F(1, 8)',
        )
    from math import gcd

    require(
        gcd(1 - 4, 15) == 3 and gcd(1 - 11, 15) == 5,
        'gcd(1 - 4, 15) == 3 and gcd(1 - 11, 15) == 5',
    )
    require(gcd(gcd(1 - 4, 1 - 11), 15) == 1, 'gcd(gcd(1 - 4, 1 - 11), 15) == 1')
    require(
        [r for r in range(15) if 3 * r % 15 == 10 * r % 15 == 0] == [0],
        '[r for r in range(15) if 3 * r % 15 == 10 * r % 15 == 0] == [0]',
    )

    def q2_fold(u):
        if not u:
            return F(0)
        v = valuation(u.numerator) - valuation(u.denominator)
        return (-1 if v // p['a'] % 2 else 1) * u

    for exponent in range(-15, 16):
        for odd in (-7, -3, -1, 1, 3, 7):
            u = odd * F(2) ** exponent
            require(
                q2_fold(-lam * u) == lam * q2_fold(u),
                'q2_fold(-lam * u) == lam * q2_fold(u)',
            )
    return dict(
        lambda_=frac(lam),
        u0=frac(u0),
        epsilon=frac(eps),
        fold_intertwining_defect=frac(delta),
        affine_coefficient='1/5',
        source_fixed_point='1',
        target_fixed_point='1/5',
        intercept='0',
        composite_modulus=15,
        multipliers=[4, 11],
        q2_continuous_tests=31 * 6,
    )


def repairs(p, forcing):
    """All canonical words and all scales relevant to preserving good edges.

    Fixed-height targets already form a complete finite set; enlarging a seed
    neighborhood is not presumed to prove nonemptiness.
    """
    t = p['t']
    seed = ternary_fold(p, forcing)
    B = [F(x) for x in seed['row']]
    seed_q = seed['q']
    good = [i for i, ok in enumerate(seed['literal_edges']) if ok]
    if not good:
        return dict(good=[], skipped='no good edges to preserve')
    all_targets = []
    frozen = []
    for v in compositions(t, p['a']):
        if forcing * rho(v) % p['D']:
            continue
        q = [0]
        for i in range(t - 1):
            q.append(q[-1] + v[i] - p['alpha'][i])
        m = min(q)
        q = [z - m for z in q]
        shifts = {0, *(seed_q[i] - q[i] for i in good if seed_q[i] >= q[i])}
        for shift in sorted(shifts):
            qs = [z + shift for z in q]
            word, N, R = target(p, qs, forcing)
            need_edits = [i for i in good if qs[i] != seed_q[i]]
            E = [R[i] - B[i] for i in range(t)]
            require(
                all((z.denominator == 1 for z in E)),
                'all((z.denominator == 1 for z in E))',
            )
            for i in range(t):
                fi = F(seed['residual'][i])
                require(
                    (1 << p['alpha'][i]) * E[(i + 1) % t] - 3 * E[i]
                    == forcing * (1 << qs[i]) - fi,
                    "(1 << p['alpha'][i]) * E[(i + 1) % t] - 3 * E[i] == forcing * (1 << qs[i]) - fi",
                )
                finite_columns(
                    int(R[i]), int(R[(i + 1) % t]) << p['alpha'][i], qs[i], forcing
                )
            require(
                p['D'] * E[0] == N - p['D'] * B[0], "p['D'] * E[0] == N - p['D'] * B[0]"
            )
            pper = primitive_period(word)
            y = [int(R[i]) >> qs[i] for i in range(t)]
            require(
                pper <= t < 2 * t and sum(word[:pper]) <= p['a'] < 2 * p['a'],
                "pper <= t < 2 * t and sum(word[:pper]) <= p['a'] < 2 * p['a']",
            )
            require(
                not set(y) & {int(forcing * x) for x in p['xu']},
                "not set(y) & {int(forcing * x) for x in p['xu']}",
            )
            rec = dict(
                q=qs,
                v=word,
                R=[int(x) for x in R[:-1]],
                E=list(map(frac, E)),
                edited_good=need_edits,
                edit_count=len(need_edits),
                radius=max((abs(z) for z in E)),
                in_source_box=all((R[i] < forcing * p['S'][i] for i in range(t))),
                k=int(forcing * p['Q'][0] - R[0]),
                I=int(p['D'] * (forcing * p['Q'][0] - R[0])),
                primitive_odd=pper,
                primitive_shortcut=sum(word[:pper]),
            )
            require(
                rec['k'] and rec['I'] == p['D'] * rec['k'],
                "rec['k'] and rec['I'] == p['D'] * rec['k']",
            )
            all_targets.append(rec)
            if not need_edits:
                frozen.append(rec)
    chosen = (
        min(all_targets, key=lambda r: (r['edit_count'], r['radius'], r['R'][0]))
        if all_targets
        else None
    )
    for r in all_targets:
        r['radius'] = frac(r['radius'])
    return dict(
        good=good,
        frozen_count=len(frozen),
        min_good_edits=chosen['edit_count'] if chosen else None,
        chosen=chosen,
        count_with_relevant_scales=len(all_targets),
    )


def local_unit_test():
    P = [7, 11, 17]
    Q = [17, 26, 40]
    B = []
    for x, y in zip(P, Q):
        require(x % 3 and y % 3, 'x % 3 and y % 3')
        require(
            x >> valuation(x) > 1 and y >> valuation(y) > 1,
            'x >> valuation(x) > 1 and y >> valuation(y) > 1',
        )
        B.append((x + y) // 3 if (x + y) % 3 == 0 else abs(x - y) // 3)
    for i in range(2):
        for path in (P, Q):
            n = path[i]
            require(
                3 * n + (n & -n) == 2 * path[i + 1],
                '3 * n + (n & -n) == 2 * path[i + 1]',
            )
            finite_columns(n, 2 * path[i + 1], valuation(n), 1)
    f = [2 * B[i + 1] - 3 * B[i] for i in range(2)]
    require(B == [8, 5, 19] and f == [-14, 23], 'B == [8, 5, 19] and f == [-14, 23]')
    return dict(
        P=P,
        Q=Q,
        alpha=[1, 1],
        quotient=B,
        forcing=f,
        literal_injections=[8, 1],
        closed_source=False,
    )


def internal_switch(word):
    p = profile(word)
    t, D = (p['t'], p['D'])
    d = 2617
    q = [0] * t
    q[7] = 1
    v, N, R = target(p, q, d)
    U = [d * z for z in p['U']]
    uhat = [F(1 << p['A'][i], 3**i) * U[i] for i in range(t)]
    phi = U[0] + uhat[8] - uhat[7]
    I = 3**t * phi
    require(N == D * d * p['Q'][0] - I, "N == D * d * p['Q'][0] - I")
    require(
        I == 138452385 and phi == F(46150795, 6561),
        'I == 138452385 and phi == F(46150795, 6561)',
    )
    require(
        I % D == 0 and I != 0 and (U[8] % D != 0),
        'I % D == 0 and I != 0 and (U[8] % D != 0)',
    )
    for i in range(t):
        finite_columns(int(R[i]), int(R[(i + 1) % t]) << p['alpha'][i], q[i], d)
    return dict(
        phi=str(phi),
        I=int(I),
        R0=int(R[0]),
        endpoint_residue=int(U[8] % D),
        both_endpoints=True,
    )


def control_cases(joint):
    fixtures = json.loads((ASSETS / 'fixtures.json').read_text())
    return [
        *joint['controls'],
        *joint['mirror_controls'],
        dict(forcing=5063, word=fixtures['interior']['word']),
        dict(forcing=2617, word=joint['switch_word']),
    ]


def check_normal_form_quotients(joint):
    expected = json.loads((ASSETS / 'quotient_bounds.json').read_text())
    counts = normal_form_test()
    require(
        counts == expected['normal_forms'], 'complete normal-form calibration cells'
    )
    require(sum(c['words'] for c in counts) == 29907, 'normal-form word count')
    analytic = analytic_tests(profile(joint['controls'][0]['word']))
    require(
        analytic['fold_intertwining_defect'] == '1269/9440',
        'nonzero-source analytic fold is not a neighborhood intertwiner',
    )
    rows = []
    for case in control_cases(joint):
        d = case['forcing']
        p = profile(case['word'], d)
        require(
            all(x.denominator == 1 and x > 1 for x in p['x']), 'ordinary positive donor'
        )
        require(primitive_period(case['word']) == 2 * p['t'], 'primitive donor')
        require(
            p['t'] % 2 == 1 and p['a'] < 2 * p['t'] and len(set(p['H'])) > 1,
            'source domain apart from forcing',
        )
        for i in range(p['t']):
            for key in ('P', 'Q'):
                n = int(d * p[key][i])
                finite_columns(
                    n, int(d * p[key][i + 1]) << p['alpha'][i], valuation(n), d
                )
        Nell = sum(c * (1 << z) for c, z in zip(p['c'], p['ell']))
        Nr = sum(c * (1 << z) for c, z in zip(p['c'], p['r']))
        require(p['M'] * p['U'][0] == Nr - Nell, 'signed antiperiodic conductor')
        if d == 125:
            require(
                p['S'][0] == F(109473, 125),
                'rational affine coefficient carries a denominator',
            )
            for i in range(p['t']):
                require(
                    (1 << p['alpha'][i]) * p['S'][i + 1]
                    == 3 * p['S'][i] + 1 + (1 << p['H'][i]),
                    'integer variable forcing with zero affine intercept',
                )
        scaled, unit = ternary_fold(p, d), ternary_fold(p, 1)
        require(
            scaled['ordinary'] and not unit['ordinary'],
            'ordinary ternary seed requires actual forcing',
        )
        rec = dict(
            forcing=d,
            literal=sum(scaled['literal_edges']),
            min_beta=min(scaled['beta']),
        )
        rows.append(rec)
        if d in (59, 2741, 5063, 2617):
            repair = repairs(p, d)
            require(
                repair == expected['repairs'][str(d)],
                'complete good-edge repair and selected target',
            )
    require(rows == expected['ternary_rows'], 'all ternary literal-edge counts')
    local_unit_test()
    internal_switch(joint['switch_word'])
    seam_and_controls()
