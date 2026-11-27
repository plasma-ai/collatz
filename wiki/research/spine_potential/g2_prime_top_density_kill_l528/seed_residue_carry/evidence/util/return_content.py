"""Exact selected-content lifts, source-phase certificates and controls.

The finite domains are declared in the evidence index. All obligations
raise on failure, including under optimization. No infinite supply is tested.
"""

from .checks import require as check

from fractions import Fraction as F
from math import gcd


def vprime(n, p):
    check(n != 0, 'n != 0')
    n = abs(n)
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def shortcut(n, a=3, b=1):
    return (a * n + b) // 2 if n % 2 else n // 2


def history(n, a=3, b=1, cap=40):
    xs, ps, bs, tape, blocks, starts = ([n], [1], [0], [], [], [])
    x, p, bb = (n, 1, 0)
    for _ in range(cap):
        for d in (2, 3):
            C = b * (a**d - 2**d) // (a - 2)
            if (a**d * x + C) % 2 ** (d + 1) == 0:
                blocks.append(d)
                starts.append(len(tape))
                for bit in [1] * d + [0]:
                    t = len(tape)
                    check(x % 2 == bit, 'x % 2 == bit')
                    x = shortcut(x, a, b)
                    p, bb = (a**bit * p, a**bit * bb + b * bit * 2**t)
                    check(
                        2 ** (t + 1) * x == p * n + bb, '2 ** (t + 1) * x == p * n + bb'
                    )
                    tape.append(bit)
                    xs.append(x)
                    ps.append(p)
                    bs.append(bb)
                break
        else:
            break
    return (xs, ps, bs, tape, blocks, starts)


def seed(word, a, b):
    tape = sum(([1] * d + [0] for d in word), [])
    p, bb = (1, 0)
    for t, bit in enumerate(tape):
        p, bb = (a**bit * p, a**bit * bb + b * bit * 2**t)
    modulus = 2 ** len(tape)
    return -bb * pow(p, -1, modulus) % modulus + modulus


def content_lifts(n, a=3, b=1):
    xs, ps, bs, tape, blocks, starts = history(n, a, b)
    h = a * a - 8
    kappa = vprime(a - 1, 2)
    R = h - 2 ** (kappa - 1) * (a * a + 4 * a + 8)
    Q = 2 ** (kappa + 1) * (a + 2) - h
    C = (a + 2) * (a * a + 4)
    base_content = (a - 2) * 2 ** (kappa + 1) * C
    expected_price = 2 * (a + 1) * (16 * abs(R) + abs(Q))
    check(gcd(R, Q) == 1, 'gcd(R, Q) == 1')
    events = []
    previous = None
    for ix, d in enumerate(blocks):
        if d != 3:
            continue
        t = starts[ix]
        z = h * xs[t] + (a + 2) * b
        check(z % 4 == 0, 'z % 4 == 0')
        u = z // 4
        if previous is not None:
            r = ix - previous - 1
            check(
                blocks[previous + 1 : ix] == [2] * r,
                'blocks[previous + 1:ix] == [2] * r',
            )
            g = a ** (2 * r + 2)
            raw_form = [h * ps[t], h * bs[t] + (a + 2) * b * 2**t]
            check(gcd(*raw_form) == g, 'gcd(*raw_form) == g')
            A, B = [v // g for v in raw_form]
            m = u // g
            check(
                vprime(u, a) == 2 * r + 2 and m % 2,
                'vprime(u, a) == 2 * r + 2 and m % 2',
            )
            check(gcd(A, B) == 1 and A > 1, 'gcd(A, B) == 1 and A > 1')
            check(A * n + B == 2 ** (t + 2) * m, 'A * n + B == 2 ** (t + 2) * m')
            left, right, L = (t - 1, t + 3, t + 4)
            coeff = {t - 3: a * R, t - 2: -2 * R, t + 1: a * Q, t + 2: -2 * Q}
            zrow = [(a - 2) * x + b for x in xs]
            check(
                tape[left - 2 : left + 1] == tape[right - 2 : right + 1] == [1, 1, 0],
                'tape[left - 2:left + 1] == tape[right - 2:right + 1] == [1, 1, 0]',
            )
            check(
                sum((c * zrow[j] for j, c in coeff.items())) == 0,
                'sum((c * zrow[j] for j, c in coeff.items())) == 0',
            )
            check(
                sum((c * zrow[j + 1] for j, c in coeff.items())) == 0,
                'sum((c * zrow[j + 1] for j, c in coeff.items())) == 0',
            )
            raw = [
                sum(
                    (
                        2 ** (L - 2 - j) * c * (a - 2) * ps[j + 2]
                        for j, c in coeff.items()
                    )
                ),
                sum(
                    (
                        2 ** (L - 2 - j) * c * ((a - 2) * bs[j + 2] + b * 2 ** (j + 2))
                        for j, c in coeff.items()
                    )
                ),
            ]
            check(
                raw == [base_content * v for v in raw_form],
                'raw == [base_content * v for v in raw_form]',
            )
            full_gcd = gcd(*raw)
            check(full_gcd == base_content * g, 'full_gcd == base_content * g')
            precision = L - vprime(full_gcd, 2)
            check(precision == t + 3 - kappa, 'precision == t + 3 - kappa')
            price = sum((2 ** (L - 2 - j) * abs(c) for j, c in coeff.items()))
            check(price == expected_price, 'price == expected_price')
            selected = sum((c * zrow[j + 2] for j, c in coeff.items()))
            check(
                raw[0] * n + raw[1] == 2**L * selected,
                'raw[0] * n + raw[1] == 2 ** L * selected',
            )
            quality = F(2**precision, abs(A) + abs(B))
            if a == 3 and b == 1:
                check(quality <= F(n, m), 'quality <= F(n, m)')
                check(
                    F(price, 2 ** (L - 2)) == F(934, 2**t),
                    'F(price, 2 ** (L - 2)) == F(934, 2 ** t)',
                )
            item = dict(
                n=n,
                a=a,
                b=b,
                event_index=ix,
                t=t,
                prior_twos=r,
                u=u,
                m=m,
                selected_content=g,
                primitive=[A, B],
                columns=coeff,
                raw=raw,
                full_content=full_gcd,
                M=precision,
                L=L,
                literal_price=price,
                normalized_at_zero=str(F(price, 2 ** (L - 2))),
                normalized_at_first_column=str(F(price, 2**5)),
                quality=str(quality),
                selected_value=selected,
            )
            if events:
                prev = events[-1]
                delta = 3 * r + 4
                check(t - prev['t'] == delta, "t - prev['t'] == delta")
                prev_r = prev['prior_twos']
                pA, pB = prev['primitive']
                check(
                    [A, B]
                    == [
                        a ** (2 * prev_r + 3) * pA,
                        a ** (2 * prev_r + 3) * pB - b * 2 ** (prev['t'] + 2),
                    ],
                    "[A, B] == [a ** (2 * prev_r + 3) * pA, a ** (2 * prev_r + 3) * pB - b * 2 ** (prev['t'] + 2)]",
                )
                check(
                    a ** (2 * prev_r + 3) * prev['m'] - 2**delta * m == b,
                    "a ** (2 * prev_r + 3) * prev['m'] - 2 ** delta * m == b",
                )
            events.append(item)
        previous = ix
    return events


def inverse_data(path, a=3, b=1):
    E, D = (0, 0)
    for j, e in enumerate(path):
        E += e
        D = 2**e * D + b * a**j
    return (E, D)


def phase_certificate():
    path = (2, 3, 1, 1, 1, 2, 1, 1, 2, 2, 1, 1)
    E, D = inverse_data(path)
    check(
        (len(path), E, D) == (12, 18, 1039657), '(len(path), E, D) == (12, 18, 1039657)'
    )
    data = []
    for n in (110247, 188629308582567):
        check(n % 128 == 39 and n % 2187 == 897, 'n % 128 == 39 and n % 2187 == 897')
        y = (243 * n + 251) // 128
        for e in path:
            check((2**e * y - 1) % 3 == 0, '(2 ** e * y - 1) % 3 == 0')
            y = (2**e * y - 1) // 3
        check(
            2187 * y == 2048 * n - 2163 and 0 < y < n,
            '2187 * y == 2048 * n - 2163 and 0 < y < n',
        )
        data.append([n, y])
    return dict(
        inverse_exponents=path,
        original_twos=7,
        original_odds=5,
        inverse_twos=18,
        inverse_odds=12,
        inverse_offset=D,
        coefficient=2048,
        constant=-2163,
        denominator=2187,
        binary_residue=[39, 128],
        ternary_residue=[897, 2187],
        values=data,
    )


def fixed_endpoint_counterexample():
    n, endpoint = (39, 76)
    dat = history(n)
    check(
        dat[4][:2] == [3, 2] and dat[0][7] == endpoint,
        'dat[4][:2] == [3, 2] and dat[0][7] == endpoint',
    )
    records = []
    for m in range(1, n):
        x = m
        path = []
        while x != 1:
            check(
                x != endpoint and len(path) < 1000, 'x != endpoint and len(path) < 1000'
            )
            path.append(x)
            x = shortcut(x)
        records.append(dict(source=m, steps_to_one=len(path), maximum=max(path + [1])))
    check(
        shortcut(1) == 2 and shortcut(2) == 1, 'shortcut(1) == 2 and shortcut(2) == 1'
    )
    return dict(source=n, depth_word=[3, 2], endpoint=endpoint, smaller_sources=records)


def plateau_failures():
    records = []
    for n, expected in (
        (1644539, '222322332'),
        (16324603, '222322222'),
        (188629308582567, '32222322333222222233'),
    ):
        xs, ps, bs, tape, blocks, starts = history(n)
        check(''.join(map(str, blocks)) == expected, 'complete retained F prefix')
        length, odds = len(tape), sum(blocks)
        check(2 ** (2 * length) > n * 3**odds, 'source-bit deficit bound fails')
        records.append(
            dict(n=n, word=expected, length=length, odd_steps=odds, endpoint=xs[-1])
        )
    check(vprime(3 * 1250235 - 1, 2) == 4, 'allowed selected-content state')
    check(1250235 == 3**6 * 1715, 'selected ternary unit')
    check(vprime(3 * 1715 - 1, 2) == 3, 'unit part leaves return domain')
    return records


def run():
    lifts = []
    for n in (1644539, 188629308582567):
        lifts.extend(content_lifts(n))
    for a, b in ((3, -1), (5, 1)):
        n = seed([3, 2, 3, 2, 3], a, b)
        lifts.extend(content_lifts(n, a, b))
    check(len(lifts) == 12, 'complete declared return-lift domain')
    check(
        sum(v['a'] == 3 and v['b'] == 1 for v in lifts) == 8,
        'eight positive ternary return lifts',
    )
    signed = history(5, 3, -1, 8)
    check(
        signed[4] == [2] * 8 and signed[0][-1] == 5,
        'signed[4] == [2] * 8 and signed[0][-1] == 5',
    )
    result = dict(
        content_lifts=lifts,
        phase_certificate=phase_certificate(),
        fixed_endpoint_failure=fixed_endpoint_counterexample(),
        signed_cycle_retained=True,
    )
    result['plateau_failures'] = plateau_failures()
    return result
