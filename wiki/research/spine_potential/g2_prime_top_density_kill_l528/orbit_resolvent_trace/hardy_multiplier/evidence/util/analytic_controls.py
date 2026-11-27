"""Exact rational controls for companion offsets, depth, and path values.

All formal tails use the analytic enclosure [0,6] derived in
analytic_scope_tests.md. Finite quinary windows do not certify infinite H2
or divergence. Every check remains active under Python optimization.
"""

from fractions import Fraction as Q
from math import isqrt

from .kernel_controls import require


def orbit(n, a, c, length):
    out = [n]
    for _ in range(length - 1):
        x = out[-1]
        out.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return out


def v2(n):
    require(n != 0, 'finite control failed: n != 0')
    return (abs(n) & -abs(n)).bit_length() - 1


def runs(bits):
    out = [0] * len(bits)
    for j in range(len(bits) - 1, -1, -1):
        out[j] = 1 + (out[j + 1] if j + 1 < len(bits) else 0) if bits[j] else 0
    return out


def finite_pd(depths, horizon=40, cap=2):
    indices = [
        k
        for k in range(len(depths) - horizon)
        if depths[k] <= cap
        and all((depths[k + h] <= depths[k] + 2 * h // 3 for h in range(1, horizon)))
    ]
    return {
        'count': len(indices),
        'denominator': len(depths) - horizon,
        'rate': len(indices) / (len(depths) - horizon),
    }


def affine(word):
    """2^t x_t = 3^o x_0 + B, under prescribed branches."""
    B, t, o = (0, 0, 0)
    for bit in word:
        if bit:
            B = 3 * B + (1 << t)
            o += 1
        t += 1
    return (t, o, B)


def stage(j, family):
    if family in ('L4901_k1', 'L4901_k2'):
        D = j + 8
        k = 1 if family.endswith('k1') else 2
        head = ([1] * D + [0]) * k
        base = head + [1, 1, 0] * (D + 1)
        step = 1
    else:
        D = 8 + isqrt(j)
        head = []
        for d in (D, D + 1, D + 2, D + 3):
            head += [1] * d + [0]
        base = head + [1, 1, 0] * (D + 1)
        step = 6
    b, o = (len(base), sum(base))
    e = 1 if step == 1 else 2
    while 3 ** (o + 1) >= 4 * 2 ** (b + e + step):
        e += step
    require(
        3 ** (o + 1) >= 4 * 2 ** (b + e),
        'finite control failed: 3 ** (o + 1) >= 4 * 2 ** (b + e)',
    )
    word = base + [0] * e
    t, o, B = affine(word)
    lam = Q(3**o, 2**t)
    W = Q(B, 3**o)
    require(
        lam >= Q(4, 3) and 0 < W < Q(7, 5),
        'finite control failed: lam >= Q(4, 3) and 0 < W < Q(7, 5)',
    )
    return {
        'D': D,
        'word': word,
        'anchor': len(head),
        't': t,
        'o': o,
        'B': B,
        'lambda': lam,
        'W': W,
    }


def out_interval(lo, hi, places=12):
    scale = 10**places
    L = lo.numerator * scale // lo.denominator
    U = -(-hi.numerator * scale // hi.denominator)
    return {
        'lower_numerator': L,
        'upper_numerator': U,
        'denominator': scale,
        'width': float(hi - lo),
    }


def companion_test(family, count=128, observed=12):
    stages = [stage(j, family) for j in range(count)]
    lo, hi = (Q(0), Q(6))
    boundaries = {}
    for j in range(count - 1, -1, -1):
        st = stages[j]
        lo = st['W'] + lo / st['lambda']
        hi = st['W'] + hi / st['lambda']
        if j < observed:
            boundaries[j] = (lo, hi)
    rows, frac_intervals = ([], [])
    global_t = 0
    P, B, t = (1, 0, 0)
    for j, st in enumerate(stages[:observed]):
        q, o, bp = affine(st['word'][: st['anchor']])
        lp = Q(3**o, 2**q)
        low, high = boundaries[j]
        low, high = (lp * low - Q(bp, 2**q), lp * high - Q(bp, 2**q))
        fl, fh = (low.numerator // low.denominator, high.numerator // high.denominator)
        require(fl == fh, 'Increase the number of buffer stages for a wrap.')
        flo, fhi = (low - fl, high - fh)
        frac_intervals.append((flo, fhi))
        for bit in st['word'][: st['anchor']]:
            if bit:
                B = 3 * B + (1 << t)
                P *= 3
            t += 1
        x = Q(3 * P + B, 1 << t)
        fx = x - x.numerator // x.denominator
        rows.append(
            {
                'stage': j,
                'D': st['D'],
                'time': global_t + st['anchor'],
                'tau_fraction': out_interval(flo, fhi),
                'distance_real_x_to_integer': float(min(fx, 1 - fx)),
            }
        )
        for bit in st['word'][st['anchor'] :]:
            if bit:
                B = 3 * B + (1 << t)
                P *= 3
            t += 1
        global_t += len(st['word'])
    witness = None
    for i, (al, ah) in enumerate(frac_intervals):
        for j, (bl, bh) in enumerate(frac_intervals[i + 1 :], i + 1):
            if Q(1, 3) < bl - ah and bh - al < Q(2, 3):
                witness = {
                    'stages': [i, j],
                    'difference_interval': out_interval(bl - ah, bh - al),
                }
                break
            if Q(1, 3) < al - bh and ah - bl < Q(2, 3):
                witness = {
                    'stages': [j, i],
                    'difference_interval': out_interval(al - bh, ah - bl),
                }
                break
        if witness:
            break
    require(witness is not None, 'finite control failed: witness is not None')
    return {
        'buffer_stage_count': count,
        'source': 'prescribed real x_0=3',
        'infinite_tail_enclosure': '0 <= tau_boundary <= 6',
        'no_one_third_arc_witness': witness,
        'anchors': rows,
    }


def path_value_mod(xs, a, c, precision=60):
    modulus = 1 << precision
    value, odds = (0, 0)
    for t, x in enumerate(xs):
        value = (
            value + pow(2, t, modulus) * pow(pow(a, odds, modulus), -1, modulus)
        ) % modulus
        odds += x % 2
    expected = (-1 - 2 * (a - 1) * xs[0] * c) % modulus
    require(value == expected, 'finite control failed: value == expected')
    return {
        'precision': precision,
        'expected_integer': -1 - 2 * (a - 1) * xs[0] * c,
        'match': True,
    }


def exact_schur_test():
    one, lam = ((Q(1), Q(0)), (Q(0), Q(1)))

    def sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    def mul(x, y):
        return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] + 3 * x[1] * y[1])

    def inv(x):
        norm = x[0] ** 2 + 3 * x[0] * x[1] + x[1] ** 2
        return ((x[0] + 3 * x[1]) / norm, -x[1] / norm)

    def power(x, n):
        ans = one
        for _ in range(n):
            ans = mul(ans, x)
        return ans

    determinants = [1, 3]
    for _ in range(12):
        determinants.append(3 * determinants[-1] - determinants[-2])
    rows = []
    for length_minus_one in range(13):
        L = length_minus_one
        schur = Q(determinants[L + 1], determinants[L])
        formula = mul(
            inv(lam),
            mul(sub(one, power(lam, 2 * L + 4)), inv(sub(one, power(lam, 2 * L + 2)))),
        )
        require(
            formula == (schur, Q(0)), 'finite control failed: formula == (schur, Q(0))'
        )
        defect = mul(
            inv(lam),
            mul(
                power(lam, 2 * L + 2),
                mul(sub(one, power(lam, 2)), inv(sub(one, power(lam, 2 * L + 2)))),
            ),
        )
        require(
            defect == sub((schur, Q(0)), inv(lam)),
            'finite control failed: defect == sub((schur, Q(0)), inv(lam))',
        )
        rows.append({'L': L, 'Schur': str(schur), 'formula_exact': True})
    require(
        rows[0]['Schur'] == '3' and rows[1]['Schur'] == '8/3',
        "finite control failed: rows[0]['Schur'] == '3' and rows[1]['Schur'] == '8/3'",
    )
    return rows


def run_checks():
    xs = orbit(7, 5, 1, 3100)
    direct = [v2(x + 1) for x in xs[:3000]]
    generalized = [v2(3 * x + 1) for x in xs[:3000]]
    run_depths = runs([x % 2 for x in xs])[:3000]
    require(generalized == run_depths, 'quinary odd-run coordinate')
    depths = {
        'first_literal_depth': direct[0],
        'first_run_depth': run_depths[0],
        'different_depth_count': sum(x != y for x, y in zip(direct, run_depths)),
        'literal_window': finite_pd(direct),
        'run_window': finite_pd(run_depths),
    }
    paths = {}
    for n, a, c in ((27, 3, 1), (1, 3, 1), (5, 3, -1), (7, 5, 1)):
        paths[f'a={a},c={c},n={n}'] = path_value_mod(orbit(n, a, c, 400), a, c)
    companions = {
        family: companion_test(family) for family in ('L4901_k1', 'L4901_k2', 'L4902')
    }
    expected = {
        'L4901_k1': ([0, 1], 370033077834, 370033077835),
        'L4901_k2': ([3, 0], 518325183282, 518325183283),
        'L4902': ([1, 0], 503978779268, 503978779269),
    }
    for family, (pair, lower, upper) in expected.items():
        witness = companions[family]['no_one_third_arc_witness']
        interval = witness['difference_interval']
        require(witness['stages'] == pair, 'declared ordered anchor stages')
        require(
            interval['lower_numerator'] == lower
            and interval['upper_numerator'] == upper
            and interval['denominator'] == 10**12,
            'outward rational companion enclosure',
        )
    return {
        'quinary_depth': depths,
        'path_values': paths,
        'companion_offsets': companions,
        'two_row_schur': exact_schur_test(),
    }
