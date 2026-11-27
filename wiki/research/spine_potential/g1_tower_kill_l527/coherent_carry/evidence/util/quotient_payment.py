"""Exact odd quotients, finite pd completions and primitive floors.

The finite ramp uses one source for its entire panel, but its height
depends on the horizon. Formal floor panels use parity-wrong real
shadows and assign no integer valuations to them."""

from fractions import Fraction
from math import gcd, isqrt
from util.source_payment import affine, step, v2


def valuation(n, p):
    if not n != 0:
        raise RuntimeError('quotient_payment.valuation: exact obligation')
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def orbit_normalization(limit=2048, memory=8):
    first = None
    best = None
    best_ratio = Fraction(1)
    tests = 0
    for M in range(1, limit, 2):
        x, n, s = (M, 0, 0)
        heads = []
        while x != 1:
            if x & 1:
                heads.append((x, n, s))
                d = v2(x + 1)
                for _ in range(d):
                    x = step(x)
                    n += 1
                    s += 1
            else:
                x //= 2
                n += 1
            if not n < 20000:
                raise RuntimeError(
                    'quotient_payment.orbit_normalization: exact obligation'
                )
        heads.append((1, n, s))
        for i, (x, n, s) in enumerate(heads):
            for y, nn, ss in heads[i + 1 : i + 1 + memory]:
                K, a = (nn - n, ss - s)
                p, q = (3**a, 2**K)
                if p <= q or y <= x:
                    continue
                delta = y - x
                odd = delta >> v2(delta)
                normalized = Fraction(odd * 2**n, 3**s)
                tests += 1
                if normalized < best_ratio:
                    best_ratio = normalized
                    best = dict(
                        M=M,
                        B=M.bit_length(),
                        n=n,
                        s=s,
                        x=x,
                        y=y,
                        K=K,
                        a=a,
                        difference=delta,
                        odd=odd,
                        normalized=str(normalized),
                    )
                    if first is None:
                        first = best
    return dict(tests=tests, first_below_one=first, minimum=best)


def actual_ramp(blocks=66):
    word = [b for j in range(1, blocks + 1) for b in [1] * j + [0]]
    N, S, A = affine(word)
    mod = 2**N
    r = -A * pow(3**S, -1, mod) % mod
    M = r + max(0, (2**64 - r + mod - 1) // mod) * mod
    M += -M * pow(mod, -1, 3) % 3 * mod
    if not (M >= 2**64 and M % 3 == 0):
        raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
    xs, times, counts = ([], [], [])
    x, n, s = (M, 0, 0)
    for j in range(1, blocks + 1):
        if not v2(x + 1) == j:
            raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
        xs.append(x)
        times.append(n)
        counts.append(s)
        for b in [1] * j + [0]:
            if not x % 2 == b:
                raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
            x = step(x)
            n += 1
            s += b
    checks, gcd_checks, denominator_checks = (0, 0, 0)
    sample = []
    for j in range(2, 33):
        x, n, s = (xs[j - 1], times[j - 1], counts[j - 1])
        for m in range(1, 33):
            y = xs[j + m - 1]
            delta = y - x
            if not delta > 0:
                raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
            if not v2(delta) == j:
                raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
            if not valuation(delta, 3) == j - 1:
                raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
            unit = delta // (2**j * 3 ** (j - 1))
            if not gcd(unit, 6) == 1:
                raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
            normalized = Fraction((delta >> j) * 2**n, 3**s)
            if not normalized.denominator == 3 ** ((j - 1) * (j - 2) // 2):
                raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
            checks += 1
            denominator_checks += 1
            if m == 1:
                z = xs[j + 1]
                unit_next = (z - y) // (2 ** (j + 1) * 3**j)
                if not gcd(unit, unit_next) == 1:
                    raise RuntimeError('quotient_payment.actual_ramp: exact obligation')
                gcd_checks += 1
                if j in (2, 3, 4, 8, 16, 32):
                    sample.append(
                        dict(
                            j=j,
                            original_clock=n,
                            odd_count=s,
                            reduced_denominator_power=(j - 1) * (j - 2) // 2,
                            primitive_unit_bits=unit.bit_length(),
                        )
                    )
    return dict(
        blocks=blocks,
        source_bits=M.bit_length(),
        exact_cells=checks,
        primitive_gcd_checks=gcd_checks,
        denominator_checks=denominator_checks,
        sample=sample,
    )


def formal_primitive_floors(heads=64, memory=64):
    M = 2**64 - 1
    if not M % 3 == 0:
        raise RuntimeError('quotient_payment.formal_primitive_floors: exact obligation')
    x = Fraction(M)
    minimum = None
    for j in range(1, heads + 1):
        if not x >= 16 * 6**j:
            raise RuntimeError(
                'quotient_payment.formal_primitive_floors: exact obligation'
            )
        p, q, A = (1, 1, 0)
        for m in range(1, memory + 1):
            d = j + m - 1
            pp, qq, AA = (3**d, 2 ** (d + 1), 3**d - 2**d)
            p, A, q = (pp * p, pp * A + q * AA, q * qq)
            y = (p * x + A) / q
            delta = y - x
            ratio = abs(delta) / (2**j * 3 ** (j - 1))
            if not ratio >= 1:
                raise RuntimeError(
                    'quotient_payment.formal_primitive_floors: exact obligation'
                )
            minimum = ratio if minimum is None else min(minimum, ratio)
        x = (3**j * x + 3**j - 2**j) / 2 ** (j + 1)
    return dict(
        formal_source=M,
        heads=heads,
        memory=memory,
        floor_tests=heads * memory,
        minimum_floor_ratio=str(minimum),
    )


def switching_determinants():
    rows = []
    for d in (3, 4, 5, 8, 16, 32, 64, 128):
        a, A = (3**d - 2 ** (d + 1), 3**d - 2**d)
        b, B = (3 ** (d + 1) - 2 ** (d + 2), 3 ** (d + 1) - 2 ** (d + 1))
        det = a * B - b * A
        if not det == -(6**d):
            raise RuntimeError(
                'quotient_payment.switching_determinants: exact obligation'
            )
        primitive = abs(det) // (2 ** valuation(det, 2) * 3 ** valuation(det, 3))
        if not primitive == 1:
            raise RuntimeError(
                'quotient_payment.switching_determinants: exact obligation'
            )
        rows.append(
            dict(
                d=d,
                v2=valuation(det, 2),
                v3=valuation(det, 3),
                primitive=primitive,
                twice_weighted_switch=d * d + 5 * d + 3,
            )
        )
    return rows


def pd_source_27():
    xs, word = ([27], [])
    while xs[-1] != 1:
        if len(word) >= 20000:
            raise RuntimeError('source-27 finite pd fixture did not close')
        word.append(xs[-1] & 1)
        xs.append(step(xs[-1]))
    E = [0] * len(xs)
    E[-1] = 3
    for n in range(len(xs) - 2, -1, -1):
        E[n] = max(3 * v2(xs[n] + 1), E[n + 1] - 2)
    pd_heads = [
        n
        for n, x in enumerate(xs)
        if x & 1 and (n == 0 or not xs[n - 1] & 1) and (E[n] == 3 * v2(x + 1))
    ]
    if not (11 in pd_heads and 14 in pd_heads):
        raise RuntimeError('quotient_payment.pd_source_27: exact obligation')
    if not pd_heads[pd_heads.index(11) + 1] == 14:
        raise RuntimeError('quotient_payment.pd_source_27: exact obligation')
    if not ''.join(map(str, word[:11])) == '11011111010':
        raise RuntimeError('quotient_payment.pd_source_27: exact obligation')
    if not ''.join(map(str, word[11:14])) == '110':
        raise RuntimeError('quotient_payment.pd_source_27: exact obligation')
    if not affine(word[:11]) == (11, 8, 9221):
        raise RuntimeError('quotient_payment.pd_source_27: exact obligation')
    return dict(
        source=27,
        B=5,
        prefix='11011111010',
        prefix_affine=[11, 8, 9221],
        block='110',
        consecutive_pd_clocks=[11, 14],
        states=[xs[11], xs[14]],
        full_envelopes=[E[11], E[14]],
        normalized_odd_quotient='2048/2187',
        tail_reaches_one=len(xs) - 1,
    )


def discrete_log_two(target, modulus, order):
    size = isqrt(order) + 1
    table = {}
    value = 1
    for j in range(size):
        table.setdefault(value, j)
        value = 2 * value % modulus
    factor = pow(pow(2, size, modulus), -1, modulus)
    value = target % modulus
    for i in range(size + 1):
        if value in table:
            exponent = i * size + table[value]
            if exponent < order:
                if not pow(2, exponent, modulus) == target % modulus:
                    raise RuntimeError(
                        'quotient_payment.discrete_log_two: exact obligation'
                    )
                return exponent
        value = value * factor % modulus
    raise AssertionError('2 must generate the unit group modulo 3**S')


def convergent_pd_cells():
    rows = []
    for d in (1, 2, 3):
        word = [b for k in (d, d + 1, d + 2) for b in [1] * k + [0]]
        N, S, A = affine(word)
        modulus, order = (3**S, 2 * 3 ** (S - 1))
        exponent = discrete_log_two(A, modulus, order)
        t = (exponent - N) % order
        if t < 2:
            t += order
        for _ in range(3):
            source_mod3 = (pow(2, N + t, 3 * modulus) - A) % (3 * modulus) // modulus
            if source_mod3 == 1:
                break
            t += order
        else:
            raise AssertionError('one of the three lifts must give M=1 mod3')
        M = ((1 << N + t) - A) // modulus
        if not (M > 0 and M % 3 == 1):
            raise RuntimeError('quotient_payment.convergent_pd_cells: exact obligation')
        xs = [M]
        for b in word:
            if not xs[-1] % 2 == b:
                raise RuntimeError(
                    'quotient_payment.convergent_pd_cells: exact obligation'
                )
            xs.append(step(xs[-1]))
        if not xs[-1] == 1 << t:
            raise RuntimeError('quotient_payment.convergent_pd_cells: exact obligation')
        E = [0] * len(xs)
        for n in range(N - 1, -1, -1):
            E[n] = max(3 * v2(xs[n] + 1), E[n + 1] - 2)
        heads = [0, d + 1, 2 * d + 3]
        if not [v2(xs[n] + 1) for n in heads] == [d, d + 1, d + 2]:
            raise RuntimeError('quotient_payment.convergent_pd_cells: exact obligation')
        if not all((E[n] == 3 * v2(xs[n] + 1) for n in heads)):
            raise RuntimeError('quotient_payment.convergent_pd_cells: exact obligation')
        rows.append(
            dict(
                d=d,
                prefix_length=N,
                odd_count=S,
                tail_power=t,
                source_bits=M.bit_length(),
                source_mod3=M % 3,
                pd_clocks=heads,
                pd_envelopes=[E[n] for n in heads],
            )
        )
    return rows


def late_ancestor_cell():
    y, a = (91, 1)
    while 3**a <= 2 * (y + 1):
        a += 1
    modulus, order = (3**a, 2 * 3 ** (a - 1))
    g = discrete_log_two(-pow(y, -1, modulus), modulus, order)
    if g < 1:
        g += order
    u = ((1 << g) * y + 1) // modulus
    if not (u > 0 and u & 1):
        raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
    if not u < 1 << g - 1:
        raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
    M = (1 << a) * u - 1
    if not v2(M + 1) == a:
        raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
    z = M
    for _ in range(a):
        if not z & 1:
            raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
        z = step(z)
    if not (z == (1 << g) * y and v2(z) == g):
        raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
    if not z >> g == y:
        raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
    n, B = (a + g, M.bit_length())
    if not n >= B + 1:
        raise RuntimeError('quotient_payment.late_ancestor_cell: exact obligation')
    return dict(
        target=y,
        original_source=M,
        original_B=B,
        odd_prefix=a,
        even_prefix=g,
        entry_clock=n,
        late_pd_states=[91, 103],
        late_pd_clocks=[n, n + 3],
    )
