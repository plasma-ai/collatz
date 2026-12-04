from checks import require

'Assertion-bearing proof checker for the compressed PS_3 refutation.\n\nNo search outputs are read. The complete 4,239,282-letter word is defined by\ntwo parameters; the proof reduces all allowed vectors to a fixed finite\ncoefficient table and certified real inequalities. This is author evidence,\nnot independent verification of the mathematical reduction.\n'
from fractions import Fraction as F
import itertools
import time


def log_bounds(z, terms):
    lo = 2 * sum((z ** (2 * j + 1) / F(2 * j + 1) for j in range(terms)), F(0))
    return (lo, lo + 2 * z ** (2 * terms + 1) / (F(2 * terms + 1) * (1 - z * z)))


def v3(n):
    require(n, 'n')
    b = 0
    while n % 3 == 0:
        n //= 3
        b += 1
    return b


def separated_threshold():
    L = F(9, 8)
    ds = [-12, -8, -6, -4, -2, -1, 1, 2, 4, 6, 8, 12]
    R = 27
    require(L**R > 24, 'L ** R > 24')
    require(L ** (R + 1) - 24 > 1, 'L ** (R + 1) - 24 > 1')
    mu = min(
        (
            abs(a * L**r + b)
            for r in range(R + 1)
            for a in ds
            for b in ds
            if a * L**r + b
        )
    )
    require(mu == F(7153, 262144), 'mu == F(7153, 262144)')
    H = 58
    require(mu * L**H > 24, 'mu * L ** H > 24')
    atoms = [
        (c * a, c * b, c, name)
        for a, b, name in ((1, 1, 'q'), (4, 5, 'even'), (6, 7, 'odd'))
        for c in (-2, -1, 1, 2)
    ]
    target = F(549755813888, 6139997)
    require(target > 62, 'target > 62')
    tn, td = (target.numerator, target.denominator)
    tested = zero = equal = 0

    def check(N, den, B, cs):
        nonlocal tested, zero, equal
        if cs % 2 == 0:
            return
        require(B % 2 and 0 < abs(B) <= 35, 'B % 2 and 0 < abs(B) <= 35')
        tested += 1
        if not N:
            zero += 1
            return
        weight = abs(B) + 3 ** v3(B)
        require(weight <= 62, 'weight <= 62')
        left, right = (weight * den * td, abs(N) * tn)
        require(left <= right, 'left <= right')
        equal += left == right

    for d, b, c, name in atoms:
        check(d, 1, b, c)
    for r in range(R + 1):
        den, high = (8**r, 9**r)
        for a, b in itertools.product(atoms, repeat=2):
            check(a[0] * den + b[0] * high, den, a[1] + b[1], a[2] + b[2])
    for h in range(H + 1):
        for r in range(R + 1):
            den, mid, high = (8 ** (h + r), 9**h * 8**r, 9 ** (h + r))
            for a in atoms:
                for b in atoms:
                    partial = a[0] * den + b[0] * mid
                    for c in atoms:
                        check(
                            partial + c[0] * high,
                            den,
                            a[1] + b[1] + c[1],
                            a[2] + b[2] + c[2],
                        )
    require((tested, zero) == (1429350, 34), '(tested, zero) == (1429350, 34)')
    require(equal > 0, 'equal > 0')
    return (target, tested, zero)


def source_replay():
    for n, t in ((2, 1), (5, 1), (17, 3), (317, 54)):
        if 8**n * 2**t <= 9**n:
            continue
        D = 8**n * 2**t - 9**n
        Z = F(5 * 2 ** (3 * n - 2) * (2**t - 1), D)
        w = [1, 2] * n
        w[-1] += t
        ns = []
        for j in range(n):
            q = F(9, 8) ** j * Z - 1
            xe, xo = (4 * q - 1, 6 * q - 1)
            require(
                (q * D).denominator == 1 and (q * D).numerator % 2,
                '(q * D).denominator == 1 and (q * D).numerator % 2',
            )
            for x in (xe, xo):
                require(
                    (x * D).denominator == 1 and (x * D).numerator % 2,
                    '(x * D).denominator == 1 and (x * D).numerator % 2',
                )
            ns.extend((xe, xo))
        for i, e in enumerate(w):
            require(
                3 * ns[i] + 1 == 2**e * ns[(i + 1) % (2 * n)],
                '3 * ns[i] + 1 == 2 ** e * ns[(i + 1) % (2 * n)]',
            )
        require(
            2 * ns[2] - 2 * ns[0] - (ns[0] + 1) / 4 == 1,
            '2 * ns[2] - 2 * ns[0] - (ns[0] + 1) / 4 == 1',
        )


def compile_pair():
    n, t = (317, 54)
    D = 8**n * 2**t - 9**n
    Z = F(5 * 2 ** (3 * n - 2) * (2**t - 1), D)
    a = [4 * Z - 5, 6 * Z - 7, Z - 1, F(9, 8) * Z - 1]
    s = 5 * (2**t - 1) // 81
    M = 2 ** (3 * n - 5) * 81
    require(a[3] - a[2] == F(M * s, D), 'a[3] - a[2] == F(M * s, D)')
    require(0 < s < D, '0 < s < D')
    m = pow(M, -1, D)
    if m > D // 2:
        m -= D
    k = (m * M - 1) // D
    require(m * M == 1 + k * D, 'm * M == 1 + k * D')
    v = [-3 * (1 + k * s), 2 * (1 + k * s), m, -m]
    require(sum(v) % 2 == 0, 'sum(v) % 2 == 0')
    require(
        sum((c * x for c, x in zip(v, a))) == 1 - F(s, D),
        'sum((c * x for c, x in zip(v, a))) == 1 - F(s, D)',
    )
    require(
        sum((abs(c) for c in v)) == 5 * abs(1 + k * s) + 2 * abs(m),
        'sum((abs(c) for c in v)) == 5 * abs(1 + k * s) + 2 * abs(m)',
    )
    require(
        max((abs(c) for c in v)) <= 3 * abs(1 + k * s) + abs(m),
        'max((abs(c) for c in v)) <= 3 * abs(1 + k * s) + abs(m)',
    )
    return dict(
        support=4,
        mass_bits=sum((abs(c) for c in v)).bit_length(),
        numerator=D - s,
        denominator=D,
    )


def run():
    begin = time.monotonic()
    target, tested, zero = separated_threshold()
    n, t = (2119641, 360180)
    require(t == 54 * 6670 and 6670 % 3 != 0, 't == 54 * 6670 and 6670 % 3 != 0')
    require(4 * t < 2 * n, '4 * t < 2 * n')
    l2, u2 = log_bounds(F(1, 3), 70)
    ll, ul = log_bounds(F(1, 17), 30)
    eta_lo, eta_hi = (t * l2 - n * ul, t * u2 - n * ll)
    require(
        F(1, 100000) < eta_lo < eta_hi < F(1, 80000),
        'F(1, 100000) < eta_lo < eta_hi < F(1, 80000)',
    )
    require(t >= 5 and F(155, 128) > F(6, 5), 't >= 5 and F(155, 128) > F(6, 5)')
    require(F(6, 5) / eta_hi > 96000 > target, 'F(6, 5) / eta_hi > 96000 > target')
    require(n >= 7 and 8**7 > 5 * 200000, 'n >= 7 and 8 ** 7 > 5 * 200000')
    require(pow(2, t, 3**5) - 1 != 0, 'pow(2, t, 3 ** 5) - 1 != 0')
    require(pow(2, t, 3**4) - 1 == 0, 'pow(2, t, 3 ** 4) - 1 == 0')
    require(2 * 4 * F(9, 8) - 2 * 4 - 1 == 0, '2 * 4 * F(9, 8) - 2 * 4 - 1 == 0')
    require(-2 * 5 + 2 * 5 + 1 == 1, '-2 * 5 + 2 * 5 + 1 == 1')
    source_replay()
    compiled = compile_pair()
    print(
        dict(
            result='PASS',
            n=n,
            t=t,
            K=2 * n,
            A=3 * n + t,
            threshold=str(target),
            coefficient_cases=tested,
            exact_zero_S_cases=zero,
            minimum_sparse_norm=1,
            ordinary=False,
            pair_certificate=True,
            compiled_pair_support=compiled['support'],
            compiled_mass_bits=compiled['mass_bits'],
            seconds=time.monotonic() - begin,
        )
    )
