"""Test the actual A-dependent graph at mixed source collision factors."""

import sys, json, math
from util.asymmetric_windows import (
    ONE,
    ZERO,
    forms,
    monomial,
    mul,
    power,
    inv,
    coords,
    require,
)


def awayden(x, a):
    d = math.lcm(*(int(c.q) for c in coords(x)))
    for p in (2, a):
        while d % p == 0:
            d //= p
    return d


def shift(k, q, z):
    c = mul(power(q, -k * (k + 1) // 2), power(z, k))
    if k >= 0:
        U = sum(
            (mul(power(q, j * (j - 1) // 2 - k * j), power(z, j)) for j in range(k)),
            ZERO,
        )
    else:
        U = -mul(
            c,
            sum(
                (mul(power(q, j * (j - 1) // 2), power(z, j)) for j in range(-k)), ZERO
            ),
        )
    return c, U


def short_U(k, q, z, beta, c_short):
    if k == 0:
        return ZERO

    def rq(e):
        div, rem = divmod(e, abs(k))
        return mul(power(q, rem), power(beta, -div if k > 0 else div))

    if k > 0:
        return sum(
            (mul(rq(j * (j - 1) // 2 - k * j), power(z, j)) for j in range(k)), ZERO
        )
    return -mul(
        c_short, sum((mul(rq(j * (j - 1) // 2), power(z, j)) for j in range(-k)), ZERO)
    )


def run(h, a):
    m = 18 * h // 5
    D = h // 6
    q = monomial(26, a)
    z = monomial(295, a**11)
    beta = monomial(0) * a / 2
    fs = [forms(h, m, d, a) for d in range(-D, D + 2)]
    n0 = h - D
    n1 = h - D - 1
    checks = 0
    failures_without_A = []
    outside = []
    small = None
    height = 0
    for k in range(-n1 - 2, n0 + 3):
        c, U = shift(k, q, z)
        F = ONE - mul(beta, power(q, k))
        Fi = inv(F)
        char = ONE if k % 2 == 0 else mul(monomial(3), power(q, (k - 1) // 2))
        compressed = mul(power(beta, 2 * k - 12), char)
        require(
            awayden(mul(c - compressed, Fi), a) == 1,
            'short multiplier representative at a mixed collision',
        )
        require(
            awayden(mul(mul(char, char) - ONE, Fi), a) == 1,
            'collision character is an involution',
        )
        Us = short_U(k, q, z, beta, compressed)
        require(
            awayden(mul(U - Us, Fi), a) == 1,
            'short A-correction representative at a mixed collision',
        )
        den = math.lcm(*(int(x.q) for x in coords(Us)))
        height = max(
            height,
            den.bit_length()
            + max((abs(int(x * den)).bit_length() for x in coords(Us)), default=0),
        )
        good = True
        for d, f in zip(range(-D, D + 2), fs):
            A, C, (B0, B1), _ = f
            with_A = mul(B1 - mul(c, B0) - mul(U, A), Fi)
            no_A = mul(B1 - mul(c, B0), Fi)
            if -n1 <= k <= n0:
                require(awayden(with_A, a) == 1, 'actual source graph congruence')
                checks += 1
                if awayden(no_A, a) != 1 and len(failures_without_A) < 6:
                    failures_without_A.append(
                        dict(k=k, delta=d, away_denominator=str(awayden(no_A, a)))
                    )
                if k == 1 and d == 0:
                    small = dict(
                        k=k, delta=d, without_A_away_denominator=str(awayden(no_A, a))
                    )
            elif awayden(with_A, a) != 1:
                good = False
        if not (-n1 <= k <= n0):
            outside.append(dict(k=k, all_windows_integral=good))
    require(failures_without_A, 'the A-dependent term cannot simply be discarded')
    print(
        json.dumps(
            dict(
                h=h,
                a=a,
                checks=checks,
                range=[-n1, n0],
                without_A_counterexamples=failures_without_A,
                small_example=small,
                compressed_multiplier=True,
                compressed_U=True,
                max_complete_U_bits=height,
                outside_range=outside,
            )
        ),
        flush=True,
    )


if __name__ == '__main__':
    for a, h in [(3, 6), (3, 12), (5, 6)]:
        run(h, a)
