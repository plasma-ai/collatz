"""Exact repeated affine word and joint pair-form stress tests."""
from util.checks import require
from fractions import Fraction
import json
from util.horizon import horizon, local, local_x, rank, step

def vp(n, p):
    require(n, 'n')
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def pair(h, v):
    return (3 ** (h + 2) - (1 << h + 4)) * v + 3 ** h + (1 << h + 1)

def endpoint_test(n):
    c = 8
    s, a = step(n)
    h = a + horizon(s, c)
    x, A, T, minimum = (n, 0, 0, n)
    while True:
        y, av = step(x)
        if A + av > h:
            break
        x, A, T = (y, A + av, T + 1)
        minimum = min(minimum, x)
    l0, le = (local(n, c)[0], local(x, c)[0])
    X = local_x(n, c)
    gain = 19 * T - 10 * A + le - l0
    return dict(n=str(n), X=X, T=T, endpoint=str(x), minimum=str(minimum), gain=gain, Q=rank(x, c) < rank(n, c), G3=gain <= 3 * T if X and minimum >= 33 else None)

def run():
    d, a = (144379, 45811)
    center = Fraction(-a, d)
    word = [1, 2, 1, 1, 2, 1, 2, 1, 1, 1, 2]
    A = C = 0
    for av in word:
        C = 3 * C + (1 << A)
        A += av
    require(A == 15 and C == 327623 and (3 ** 11 - (1 << A) == d), 'A == 15 and C == 327623 and (3 ** 11 - (1 << A) == d)')
    require((C - 3 ** 11 + (1 << A)) // 4 == a, '(C - 3 ** 11 + (1 << A)) // 4 == a')
    x = 4 * center - 1
    for expected_a in word:
        z = 3 * x + 1
        actual_a = vp(z.numerator, 2) - vp(z.denominator, 2)
        require(actual_a == expected_a, 'actual_a == expected_a')
        x = z / (1 << actual_a)
    require(x == 4 * center - 1, 'x == 4 * center - 1')
    require((4 * (1 << 12) * 3 ** 10 - d) * (1 << 15) > d + 4 * a, '(4 * (1 << 12) * 3 ** 10 - d) * (1 << 15) > d + 4 * a')
    center_pair_values = {}
    for h in range(3, 17):
        z = pair(h, center)
        vv = (vp(z.numerator, 2) - vp(z.denominator, 2), vp(z.numerator, 3) - vp(z.denominator, 3))
        expected = (11, 3) if h == 3 else (4, 9) if h == 4 else (4, 4)
        require(vv == expected, 'vv == expected')
        center_pair_values[str(h)] = dict(value=str(z), valuations=vv)
    require(d - 9 * a == -267920 and 2 * d + 16 * a == 1021734, 'd - 9 * a == -267920 and 2 * d + 16 * a == 1021734')
    require(vp(267920, 2) == 4 and vp(267920, 3) == 0, 'vp(267920, 2) == 4 and vp(267920, 3) == 0')
    require(vp(1021734, 2) == 1 and vp(1021734, 3) == 4, 'vp(1021734, 2) == 1 and vp(1021734, 3) == 4')
    for g in range(3, 12):
        for h in range(g + 1, 17):
            ah, bh = (9 * 3 ** h - 16 * 2 ** h, 3 ** h + 2 * 2 ** h)
            ag, bg = (9 * 3 ** g - 16 * 2 ** g, 3 ** g + 2 * 2 ** g)
            res = ah * bg - ag * bh
            require(res == 34 * (3 ** h * 2 ** g - 3 ** g * 2 ** h), 'res == 34 * (3 ** h * 2 ** g - 3 ** g * 2 ** h)')
            require((vp(res, 2), vp(res, 3)) == (g + 1, g), '(vp(res, 2), vp(res, 3)) == (g + 1, g)')
    cases = []
    for repetitions in (1, 2, 4, 8, 16):
        modulus = (1 << 15 * repetitions + 12) * 3 ** 10
        v = -a * pow(d, -1, modulus) % modulus
        require(v > 0 and v % 2 == 1, 'v > 0 and v % 2 == 1')
        require((d * v + a) % modulus == 0, '(d * v + a) % modulus == 0')
        initial = v
        require(4 * initial - 1 > 1 << 15 * repetitions, '4 * initial - 1 > 1 << 15 * repetitions')
        boundaries = []
        all_event_tests = []
        for j in range(repetitions + 1):
            n = 4 * v - 1
            require(vp(n + 1, 2) == 2, 'vp(n + 1, 2) == 2')
            for h in range(3, 17):
                z = pair(h, v)
                expected = (11, 3) if h == 3 else (4, 9) if h == 4 else (4, 4)
                require((vp(z, 2), vp(z, 3)) == expected, '(vp(z, 2), vp(z, 3)) == expected')
            require(vp(d * v + a, 2) >= 15 * (repetitions - j) + 12, 'vp(d * v + a, 2) >= 15 * (repetitions - j) + 12')
            require(vp(d * v + a, 3) >= 10 + 11 * j, 'vp(d * v + a, 3) >= 10 + 11 * j')
            boundaries.append(endpoint_test(n))
            if j == repetitions:
                break
            x = n
            for av in word:
                test = endpoint_test(x)
                if test['X']:
                    all_event_tests.append(test)
                x, actual_a = step(x)
                require(actual_a == av, 'actual_a == av')
            new_v, rem = divmod(3 ** 11 * v + a, 1 << 15)
            require(rem == 0 and new_v % 2 and (new_v > v), 'rem == 0 and new_v % 2 and (new_v > v)')
            require(x == 4 * new_v - 1, 'x == 4 * new_v - 1')
            v = new_v
        cases.append(dict(repetitions=repetitions, initial_v=str(initial), initial_n=str(4 * initial - 1), initial_horizon=horizon(4 * initial - 1, 8), prescribed_word_bits=15 * repetitions, boundaries=boundaries, positive_events=all_event_tests))
    return dict(odd_word=word, unit_center=str(center), odd_center=str(4 * center - 1), odd_carry=C, center_pair_values=center_pair_values, cases=cases)
