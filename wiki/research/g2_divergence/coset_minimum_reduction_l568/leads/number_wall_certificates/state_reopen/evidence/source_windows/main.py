"""Exact source-window and actual parent-continuation controls.

From the repository root: uv run --no-sync python <this path>.
Stdlib exact integers plus tools.Checker; no files written. First replay
the original cell-built 64/76 signed collision, then the first actual
signed transport on every j in [0,21], before any grid. Both modes
check retained positive realizers, bilateral row-zero
covers, negative controls, quotient preservation and word transport. Full
mode checks all unimodular cells with 1<=K<=A<=12 (quick: <=8), a
cell and positive-orbit continuation grids with A_i<=8 (quick: <=5), and the retained
179-bit floor certificate at K=21372011 (quick omits that large arithmetic).
The large leg is an integer certificate, not a scan of its window or wall.
Typical full runtime is under a minute; quick mode takes a few seconds.
These checks do not verify BL96, L328, the universal proofs or cofinality.
"""

from __future__ import annotations

import json
from math import gcd
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser
from util.arithmetic import (
    actual_prefix,
    anchor,
    brackets,
    carry,
    certificate,
    conductor,
    cover_set,
    logarithm_coefficient,
    mechanical,
    positive_realizer,
    quotient,
    require,
    row_zero_cover,
    signed_power_expression,
    state,
    valuation,
)
from util.cells import SourceCells, number


HERE = Path(__file__).resolve().parent


def must_reject(call, message: str) -> None:
    try:
        call()
    except (ArithmeticError, ValueError):
        return
    raise ArithmeticError(message)


def cell_first_collision() -> None:
    compiler = SourceCells(mechanical(11, 7), mechanical(8, 5))
    require(number(compiler.modulus) == 7153, 'cell-built first conductor')
    require(number(compiler.carry) == 1568693, 'cell-built first carry')
    for sign, expected, source, target, registers in (
        (1, 2201, 5, (0, 1), (3146, 5851)),
        (-1, 4952, 8, (1, 0), (4007, 1302)),
    ):
        base = compiler.anchor('right', sign, 0)
        require(number(base) == expected, 'cell-built original anchor')
        states = tuple(compiler.at(base, j) for j in (64, 76))
        require(
            tuple(number(z) for z in states) == registers, 'first full cell registers'
        )
        digits = tuple(z[0] for z in states)
        require(digits == target, 'prescribed 64/76 collision separated')
        require(
            state(source, 13, 83) % 2 == state(source, 13, 95) % 2,
            'prescribed identical 83/95 source bits',
        )


def cell_transport_grid(limit: int, data: dict) -> tuple[int, int]:
    pairs = addresses = 0
    for au, ku, av, kv in cells(limit):
        a, k = au + av, ku + kv
        d = abs(conductor(a, k))
        if d <= 1:
            continue
        compiler = SourceCells(mechanical(au, ku), mechanical(av, kv))
        require(number(compiler.modulus) == d, 'cell-built conductor')
        require(number(compiler.carry) == carry(mechanical(a, k)), 'cell-built carry')
        for parent, ap, kp in (('left', au, ku), ('right', av, kv)):
            for sign in (-1, 1):
                for beta in sorted({-1, 0, ku - 1, k - 1, k + 1}):
                    base = compiler.anchor(parent, sign, beta)
                    expected = (
                        sign * pow(3, beta, d) * pow(conductor(ap, kp), -1, d) % d
                    )
                    require(number(base) == expected, 'arbitrary-shift source anchor')
                    for address in (-3, -1, 0, 1, a, a + 2):
                        result = compiler.at(base, address)
                        require(
                            number(result) == state(expected, d, address),
                            'bilateral boundary cells',
                        )
                        require(
                            result[0] == state(expected, d, address) % 2,
                            'bilateral source digit',
                        )
                        addresses += 1
        pairs += 1
    first = data['first_transport']
    compiler = SourceCells(mechanical(*first['left']), mechanical(*first['right']))
    low, high = first['inverse_window']
    for case in first['cases']:
        base = compiler.anchor('left', case['sign'], first['left'][1] - 1)
        witnesses = compiler.cover(base, low, high, case['cover_length'])
        require(
            cover_set(witnesses, case['cover_length'], low, high)
            == set(range(low, high + 1)),
            'cell-built source cover',
        )
        require(
            all(state(case['left_base'], 7153, i) % 2 for i in witnesses),
            'cell witness truth',
        )
        require(any(i < 0 for i in witnesses), 'negative-index boundary exercised')
    return pairs, addresses


def first_transport(data: dict) -> None:
    first = data['first_transport']
    au, ku = first['left']
    av, kv = first['right']
    a, k = first['target']
    low, high = first['inverse_window']
    require((a, k) == (au + av, ku + kv), 'first mediant')
    require(conductor(a, k) == first['delta'], 'first signed conductor')
    require(carry(mechanical(a, k)) == first['carry'], 'first mechanical carry')
    cert = certificate(a, k, conductor(au, ku), ku - 1, low, high)
    for case in first['cases']:
        sign, base = case['sign'], case['left_base']
        right = (
            -sign
            * pow(3, k - 1, cert['d'])
            * pow(conductor(av, kv), -1, cert['d'])
            % cert['d']
        )
        require(
            anchor(cert, sign) == base and right == case['right_base'],
            'first signed anchors',
        )
        require(
            right == base * pow(2, au, cert['d']) % cert['d'], 'signed parent alignment'
        )
        values, qs = [], []
        for j in range(low, high + 1):
            z = state(base, cert['d'], j)
            q = quotient(cert, sign, j, z)
            require(state(right, cert['d'], j + au) == z, 'right physical address')
            require(
                valuation(signed_power_expression(q, j - cert['h'], sign), 3)
                >= cert['ell'],
                'first source valuation',
            )
            values.append((z, j))
            qs.append(q)
        require(list(min(values)) == case['minimum'], 'first physical minimum')
        epsilon = 1 if cert['delta'] > 0 else -1
        for j, ((z, _), q) in enumerate(zip(values[:-1], qs[:-1])):
            require(
                2 * qs[j + 1] == q + epsilon * cert['m'] * (z % 2),
                'first quotient propagation',
            )
        for repetitions in (1, 2):
            jl = (repetitions - 1) * a + 1
            jr = repetitions * a - av + 1
            require(
                low < jl < high and low + au < jr < high + au,
                'strict physical interior',
            )
            require(jr == jl + au, 'unreduced parent address')
        length, floor, ones = row_zero_cover(base, cert['d'], low, high, min(values)[0])
        require(
            (length, floor) == (case['cover_length'], case['cover_floor']),
            'first bilateral cover',
        )
        require(
            cover_set(ones, length, low, high) == set(range(low, high + 1)),
            'row-zero coverage',
        )
        require(
            cover_set([i + 1705 for i in ones], length, low, high)
            != set(range(low, high + 1)),
            'period relocation mutation',
        )
        must_reject(
            lambda: quotient(cert, -sign, 1, values[1][0]), 'wrong sign accepted'
        )
        must_reject(
            lambda: quotient(cert, sign, 1 + 1705, values[1][0]),
            'period-reduced address accepted',
        )
        require(
            state(right, cert['d'], 1) != state(base, cert['d'], 1),
            'omitted source phase mutation',
        )
        wrong = certificate(a, k, cert['parent'], ku, low, high)
        must_reject(
            lambda: quotient(wrong, sign, 1, values[1][0]), 'wrong three-shift accepted'
        )


def cells(limit: int):
    points = [(a, k) for a in range(1, limit + 1) for k in range(1, a + 1)]
    for au, ku in points:
        for av, kv in points:
            if au * kv - av * ku == -1:
                yield au, ku, av, kv


def transport_grid(limit: int) -> tuple[int, int]:
    pairs = addresses = 0
    for au, ku, av, kv in cells(limit):
        a, k = au + av, ku + kv
        u, v, w = mechanical(au, ku), mechanical(av, kv), mechanical(a, k)
        du, dv, delta = conductor(au, ku), conductor(av, kv), conductor(a, k)
        cu, cv, c = carry(u), carry(v), carry(w)
        require(w == u + v, 'mechanical concatenation')
        require(
            cu * dv - cv * du == (1 << (av - 1)) * 3 ** (ku - 1), 'closed UW exponents'
        )
        require(
            cu * delta - c * du == (1 << (a - 1)) * 3 ** (ku - 1),
            'left exact Wronskian',
        )
        require(
            c * dv - cv * delta == (1 << (av - 1)) * 3 ** (k - 1),
            'right exact Wronskian',
        )
        require(
            gcd(abs(du), abs(delta)) == gcd(abs(dv), abs(delta)) == 1,
            'parent coprimality',
        )
        pairs += 1
        if abs(delta) <= 1 or abs(du) <= 1:
            continue
        for beta in sorted({0, ku - 1, k - 1}):
            cert = certificate(a, k, du, beta, -2, a + 2)
            for sign in (-1, 1):
                base = anchor(cert, sign)
                previous = None
                for j in range(cert['low'], cert['high'] + 1):
                    z = state(base, cert['d'], j)
                    q = quotient(cert, sign, j, z)
                    expression = signed_power_expression(q, j - cert['h'], sign)
                    require(valuation(expression, 3) >= cert['ell'], 'source precision')
                    require(
                        abs(q) * cert['d'] <= cert['numerator'] * z,
                        'coefficient height',
                    )
                    require(z >= cert['floor'], 'computed source floor')
                    if previous is not None:
                        old_z, old_q = previous
                        epsilon = 1 if delta > 0 else -1
                        require(
                            2 * z == old_z + cert['d'] * (old_z % 2),
                            'canonical inverse update',
                        )
                        require(
                            2 * q == old_q + epsilon * cert['m'] * (old_z % 2),
                            'signed quotient update',
                        )
                    previous = z, q
                    addresses += 1
        # Rotation formula, including the physical exponent and three-shift.
        for cut in range(a):
            rotated = w[cut:] + w[:cut]
            weight = sum(w[:cut])
            require(
                (
                    carry(rotated)
                    - c * pow(3, weight, abs(delta)) * pow(2, -cut, abs(delta))
                )
                % abs(delta)
                == 0,
                'rotation carry',
            )
            for repetitions in (1, 2, 3):
                jl = (repetitions - 1) * a + 1 + cut
                numerator = pow(3, ku - 1 + weight, abs(delta)) * pow(
                    du, -1, abs(delta)
                )
                require(
                    (
                        numerator * pow(2, -jl, abs(delta))
                        + carry(rotated) * pow(2, -repetitions * a, abs(delta))
                    )
                    % abs(delta)
                    == 0,
                    'rotated physical transport',
                )
    return pairs, addresses


def valuation_controls() -> tuple[int, int, int]:
    independent = dependent = zeros = 0
    for magnitude in range(1, 257):
        if magnitude % 3 == 0:
            continue
        for q in (-magnitude, magnitude):
            for exponent in range(-12, 13):
                for sign in (-1, 1):
                    n = signed_power_expression(q, exponent, sign)
                    if n == 0:
                        zeros += 1
                        must_reject(lambda: valuation(n, 3), 'zero valuation accepted')
                        continue
                    t, coefficient = logarithm_coefficient(abs(exponent))
                    require(t >= 12, 'integer logarithm envelope')
                    require(
                        valuation(n, 3) < coefficient * max(2, magnitude.bit_length()),
                        'valuation envelope sample',
                    )
                    if magnitude & (magnitude - 1):
                        independent += 1
                    else:
                        dependent += 1
                        odd = abs(n) >> valuation(n, 2)
                        power = max(magnitude.bit_length() - 1 + exponent, -exponent, 0)
                        require(
                            valuation(n, 3) <= 1 + max(1, power).bit_length(),
                            'dependent LTE control',
                        )
                        require(odd >= 1, 'dependent normalization')
    return independent, dependent, zeros


def continuation_grid(limit: int) -> int:
    count = 0
    for au, ku, av, kv in cells(limit):
        a, k = au + av, ku + kv
        w, u, v = mechanical(a, k), mechanical(au, ku), mechanical(av, kv)
        for repetitions in (1, 2, 3):
            for depth in sorted({0, 1, au - 1, au, max(0, av - 2), av - 1, av}):
                x, y, endpoint = positive_realizer(a, k, repetitions, depth)
                prefix, actual_end = actual_prefix(x, repetitions * a)
                require(
                    prefix == w * repetitions and actual_end == endpoint,
                    'actual positive realization',
                )
                require(valuation(y, 2) == depth, 'retained endpoint depth')
                predecessor_conditions(x, y, repetitions, au, ku, av, kv)
                next_bits = actual_prefix(endpoint, depth + 1)[0]
                periodic = tuple(w[i % a] for i in range(depth + 1))
                require(
                    next_bits[:depth] == periodic[:depth]
                    and next_bits[-1] != periodic[-1],
                    'exact periodic exit depth',
                )
                left = actual_prefix(endpoint, au)[0] == u
                right = actual_prefix(endpoint, av)[0] == v
                require(
                    left == (depth >= au) and right == (depth == av - 1),
                    'actual parent continuation iff',
                )
                if left or right:
                    require(abs(y) >= 1 << min(au, av - 1), 'all-repetition lift floor')
                count += 1
    return count


def predecessor_conditions(
    x: int, y: int, r: int, au: int, ku: int, av: int, kv: int
) -> tuple[bool, bool]:
    a = au + av
    cu, cv = carry(mechanical(au, ku)), carry(mechanical(av, kv))
    left_residue = pow(2, av - 1 - r * a, 3**ku) * 3 ** (ku - 1) % (3**ku)
    proposed = (
        (1 << au) * x > cu and y % (3**ku) == left_residue,
        (1 << av) * x > cv and y % (3**kv) == 0,
    )
    actual = []
    for ap, kp, cp, expected in ((au, ku, cu, proposed[0]), (av, kv, cv, proposed[1])):
        start, remainder = divmod((1 << ap) * x - cp, 3**kp)
        possible = remainder == 0 and start > 0
        require(possible == expected, 'exact positive predecessor criterion')
        if possible:
            bits, endpoint = actual_prefix(start, ap)
            require(
                bits == mechanical(ap, kp) and endpoint == x,
                'actual predecessor branches',
            )
        actual.append(possible)
    if actual[0]:
        require(valuation(y, 3) == ku - 1, 'left predecessor depth')
    if actual[1]:
        require(valuation(y, 3) >= kv, 'right predecessor depth')
    return tuple(actual)


def preceding_grid(limit: int) -> int:
    count = 0
    for au, ku, av, kv in cells(limit):
        a, k = au + av, ku + kv
        w = mechanical(a, k)
        for r in (1, 2, 3):
            for side, prefix in enumerate((mechanical(au, ku), mechanical(av, kv))):
                word = prefix + w * r
                modulus = 1 << len(word)
                start = -carry(word) * pow(3, -sum(word), modulus) % modulus
                if start == 0:
                    start += modulus
                x = actual_prefix(start, len(prefix))[1]
                y, remainder = divmod(conductor(a, k) * x - carry(w), 1 << (r * a))
                require(remainder == 0, 'preceded actual lift integral')
                if y == 0:
                    start += modulus
                    x = actual_prefix(start, len(prefix))[1]
                    y, remainder = divmod(conductor(a, k) * x - carry(w), 1 << (r * a))
                require(remainder == 0 and y != 0, 'nonzero preceded lift')
                require(
                    actual_prefix(start, len(word))[0] == word,
                    'actual full preceding context',
                )
                conditions = predecessor_conditions(x, y, r, au, ku, av, kv)
                require(conditions[side], 'selected source parent really precedes')
                bound = 3 ** (ku - 1) if side == 0 else 3**kv
                require(abs(y) >= bound, 'preceding-parent lift floor')
                count += 1
    return count


def retained_realizers(data: dict) -> None:
    first = data['first_transport']
    a, k = first['target']
    au, ku = first['left']
    av, kv = first['right']
    delta, c = first['delta'], first['carry']
    w = mechanical(a, k)
    for case in data['continuations']:
        r, depth, y = case['repetitions'], case['depth'], case['lift']
        require(y == -(1 << depth), 'retained signed lift')
        x, rem = divmod(c + (1 << (r * a)) * y, delta)
        require(rem == 0 and x > 0, 'retained positive integer start')
        require(
            predecessor_conditions(x, y, r, au, ku, av, kv) == (False, False),
            'retained small lifts have no positive parent predecessor',
        )
        word, endpoint = actual_prefix(x, r * a)
        require(word == w * r, 'retained actual repeated prefix')
        require(delta * endpoint - c == 3 ** (r * k) * y, 'retained exact endpoint')
        require(valuation(delta * x - c, 2) // a == r, 'retained maximality')
        require(
            (actual_prefix(endpoint, au)[0] == mechanical(au, ku)) == case['left_next'],
            'retained left continuation',
        )
        require(
            (actual_prefix(endpoint, av)[0] == mechanical(av, kv))
            == case['right_next'],
            'retained right continuation',
        )
        jl, jr = (r - 1) * a + 1, r * a - av + 1
        require(
            state(4225, abs(delta), jl) == state(4823, abs(delta), jr) == abs(y),
            'retained same signed address',
        )
        require(jl > a + 2 and jr > au + a + 2, 'counterexample outside proved windows')
    require(data['continuations'][0]['lift'] == -1, 'window-renewal counterexample')
    require(
        state(4225, 7153, 21091) == 1 < first['cases'][0]['minimum'][0],
        'renewed first-window floor is false',
    )


def local_recenter_controls(data: dict) -> int:
    first, family = data['first_transport'], data['local_recenter']
    a, k = first['target']
    delta, c, d = first['delta'], first['carry'], abs(first['delta'])
    period, initial = family['repetition_step'], family['first_repetition']
    require(pow(2, a * period, d) == 1, 'infinite realizer-family congruence')
    require(pow(2, a * initial, d) == c % d, 'family initial congruence')
    maximum_exit, maximum_word, maximum_count = (
        family['exit_bound'],
        family['word_bound'],
        family['count_bound'],
    )
    samples = 0
    for t in (0, 1):
        r = initial + t * period
        x, remainder = divmod((1 << (a * r)) - c, d)
        require(remainder == 0 and x > 0, 'family positive start')
        word, endpoint = actual_prefix(x, a * r)
        require(word == mechanical(a, k) * r, 'family actual word realization')
        require(d * endpoint == 3 ** (r * k) - c, 'family endpoint height')
        cropped = actual_prefix(x, (r - 2) * a)[1]
        require(
            delta * cropped - c == -(1 << (2 * a)) * 3 ** ((r - 2) * k),
            'cropped lift has its power of three',
        )
        lower_numerator = endpoint - (1 << maximum_exit) * 6**maximum_word
        require(lower_numerator > 0, 'positive recenter lower bound')
        for exit_length in range(maximum_exit + 1):
            start = actual_prefix(endpoint, exit_length)[1]
            require(
                start * (1 << exit_length) >= endpoint, 'positive shortcut height bound'
            )
            for length in range(1, maximum_word + 1):
                prefix = actual_prefix(start, length)[0]
                local_delta = (1 << length) - 3 ** sum(prefix)
                local_carry = carry(prefix)
                for repetitions in range(1, maximum_count + 1):
                    if (
                        actual_prefix(start, length * repetitions)[0]
                        != prefix * repetitions
                    ):
                        continue
                    lift, rem = divmod(
                        local_delta * start - local_carry, 1 << (length * repetitions)
                    )
                    require(rem == 0, 'actual recentered integer lift')
                    require(
                        abs(lift) * (1 << (maximum_exit + maximum_count * maximum_word))
                        >= lower_numerator,
                        'uniform short-recenter bound',
                    )
                    samples += 1
    return samples


def growth_controls() -> int:
    count = 0
    for (au, ku), (av, kv) in brackets(5000):
        a, k = au + av, ku + kv
        du, dv, delta = conductor(au, ku), conductor(av, kv), conductor(a, k)
        require(au * kv - av * ku == -1 and du < 0 < dv, 'near-critical bracket')
        if abs(du) <= 1 or abs(delta) <= 1:
            continue
        require(361**10 * kv**133 > k**10, 'parent-growth interface')
        require(
            abs(delta) ** 10 * 2880**10 * k**133 > 3 ** (10 * k),
            'relative conductor interface',
        )
        for rotation in {0, kv // 2}:
            cert = certificate(a, k, du, ku - 1 + rotation, 0, a + 2)
            require(
                cert['numerator'] ** 10 < 80640**10 * k**133 * cert['d'] ** 10,
                'polynomial height interface',
            )
            count += 1
    return count


def large_certificate(data: dict) -> None:
    case = data['large_certificate']
    au, ku = case['left']
    av, kv = case['right']
    a, k = case['target']
    require((a, k) == (au + av, ku + kv), 'large mediant coordinates')
    require(au * kv - av * ku == -1, 'large unimodularity')
    du, dv = conductor(au, ku), conductor(av, kv)
    require(du < 0 < dv, 'large bracket verified by exact powers')
    cert = certificate(a, k, du, ku - 1, 0, a + 2, parent_cell=(au, ku))
    require(cert['delta'] < 0, 'large target sign')
    height = (cert['numerator'] + cert['d'] - 1) // cert['d']
    require(
        (cert['t'], cert['r'], height, cert['floor'])
        == (case['t'], case['r'], case['height_ceiling'], case['floor']),
        'large exact certificate arithmetic',
    )
    require(cert['floor'] > 1 << 178 and cert['floor'] < 1 << 179, '179-bit floor')
    # A larger false floor fails the exact inequality, not a digest pin.
    false_floor = cert['floor'] + 1
    require(
        (false_floor - 1) * cert['numerator'] >= (1 << cert['r']) * cert['d'],
        'floor-rounding mutation',
    )
    print(
        {
            'large_target': [a, k],
            'T': cert['t'],
            'R': cert['r'],
            'height_ceiling': height,
            'floor': cert['floor'],
            'window_scan': False,
        }
    )


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    try:
        data = json.loads((HERE / 'assets/cases.json').read_text())
        cell_first_collision()
        checks.check(
            'cell-built original collision split at 64/76 for both signs', True
        )
        # The prescribed first actual signed transport precedes all larger grids.
        first_transport(data)
        checks.check('first signed physical transport, boundary state and covers', True)
        retained_realizers(data)
        checks.check('six positive maximal realizers and failed window renewal', True)
        recenter_count = local_recenter_controls(data)
        checks.check(
            'infinite realizer-family identity, cropping and local exit controls', True
        )
        pair_count, address_count = transport_grid(8 if args.quick else 12)
        checks.check(
            'exact UW, sign/rotation transport and quotient preservation', True
        )
        cell_pairs, cell_addresses = cell_transport_grid(5 if args.quick else 8, data)
        checks.check(
            'fixed-cell shifted anchors, bilateral boundaries and covers', True
        )
        valuation_counts = valuation_controls()
        checks.check(
            'independent/dependent valuation interfaces and zero exceptions', True
        )
        continuation_count = continuation_grid(5 if args.quick else 8)
        checks.check(
            'actual positive parent continuations on both conductor signs', True
        )
        preceding_count = preceding_grid(5 if args.quick else 8)
        checks.check('actual preceding contexts and exact three-adic criteria', True)
        growth_count = growth_controls()
        checks.check('exact finite controls of the asymptotic growth interfaces', True)
        if not args.quick:
            large_certificate(data)
            checks.check('large source certificate without a window scan', True)
        print(
            {
                'unimodular_pairs': pair_count,
                'quotient_addresses': address_count,
                'cell_pairs': cell_pairs,
                'cell_addresses': cell_addresses,
                'valuation_cases': valuation_counts,
                'positive_continuations': continuation_count,
                'positive_preceding_contexts': preceding_count,
                'local_recenter_samples': recenter_count,
                'growth_cases': growth_count,
                'large_certificate_executed': not args.quick,
            }
        )
    except (ArithmeticError, ValueError, KeyError, TypeError, OSError) as error:
        checks.check('source-window evidence complete', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
