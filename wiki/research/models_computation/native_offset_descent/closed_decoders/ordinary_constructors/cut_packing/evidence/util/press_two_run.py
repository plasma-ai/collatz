"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
from pathlib import Path
import json

A = (F(3**17, 2**27), F(2**16, 2**27))
B = (F(3**12, 2**19), F(2**8, 2**19))


def compose(f, g):
    return (f[0] * g[0], f[0] * g[1] + f[1])


def power(f, h):
    a, b = f
    return (a**h, b * (a**h - 1) / (a - 1))


def value(f, x):
    return f[0] * x + f[1]


def x_from_z(z):
    return (93312 * z + 319) / 13


def main():
    alpha, c = A
    beta, d = B
    DA = 2**27 - 3**17
    require(
        DA == 5077565 and DA < 2**23, 'press_two_run: DA == 5077565 and DA < 2 ** 23'
    )
    require(
        alpha < 1 < beta and alpha * beta < 1 < alpha * beta**3,
        'press_two_run: alpha < 1 < beta and alpha * beta < 1 < alpha * beta ** 3',
    )
    require(alpha + c / 10 < 1, 'press_two_run: alpha + c / 10 < 1')
    require(
        (alpha + c / 10) ** 2 * (beta + d / 10) ** 3 < 1,
        'press_two_run: (alpha + c / 10) ** 2 * (beta + d / 10) ** 3 < 1',
    )
    BA = compose(B, A)
    require(
        BA[0] < 1 and value(BA, F(10)) < 10,
        'press_two_run: BA[0] < 1 and value(BA, F(10)) < 10',
    )
    require(
        F(93312, 13) * F(243, 256) ** 2 > 4096,
        'press_two_run: F(93312, 13) * F(243, 256) ** 2 > 4096',
    )
    require(alpha ** (-7) < 2 < 512, 'press_two_run: alpha ** (-7) < 2 < 512')
    require(
        3 ** (17 * 7) > 2**23 * (106 * 8) ** 15,
        'press_two_run: 3 ** (17 * 7) > 2 ** 23 * (106 * 8) ** 15',
    )
    require(3**17 * 8**15 > 9**15, 'press_two_run: 3 ** 17 * 8 ** 15 > 9 ** 15')
    require(alpha ** (-161) < 512, 'press_two_run: alpha ** (-161) < 512')
    require(
        2**243 * alpha**180 > 2**11 * (106 * 180) ** 15,
        'press_two_run: 2 ** 243 * alpha ** 180 > 2 ** 11 * (106 * 180) ** 15',
    )
    require(
        3 ** (340 * 181) > 2 ** (513 * 181 + 220) * (106 * 181) ** 300,
        'press_two_run: 3 ** (340 * 181) > 2 ** (513 * 181 + 220) * (106 * 181) ** 300',
    )
    require(
        3**340 * 181**300 > 2**513 * 182**300,
        'press_two_run: 3 ** 340 * 181 ** 300 > 2 ** 513 * 182 ** 300',
    )
    L = 16628004660076039

    def failed_height(z):
        xx = x_from_z(z)
        entrance = x_from_z(value(A, z))
        return F(L * entrance + 68105205899674019, 1444408272617472) - (16 * xx - 4) / 3

    require(
        failed_height(11) > failed_height(10) > 0,
        'press_two_run: failed_height(11) > failed_height(10) > 0',
    )
    fixtures = []
    for h in (7, 64, 256):
        k = 1
        while alpha ** (h + 1) * beta ** (k + 2) < 1:
            k += 1
        require(
            k >= 3 and k + 1 < 3 * (h + 1),
            'press_two_run: k >= 3 and k + 1 < 3 * (h + 1)',
        )
        fk = power(B, k)
        fh = power(A, h)
        cyc = compose(fh, compose(B, compose(A, fk)))
        require(cyc[0] < 1, 'press_two_run: cyc[0] < 1')
        Y = cyc[1] / (1 - cyc[0])
        X = value(fk, Y)
        short_low = value(A, X)
        Z = value(B, short_low)
        require(
            value(fh, Z) == Y and Y < short_low < Z < X,
            'press_two_run: value(fh, Z) == Y and Y < short_low < Z < X',
        )
        require(Y.denominator > 1, 'press_two_run: Y.denominator > 1')
        spread = X / Y
        if h == 256:
            require(spread > 512, 'press_two_run: spread > 512')
        require(
            DA * Y - 2**16 < 3 ** (17 * h),
            'press_two_run: DA * Y - 2 ** 16 < 3 ** (17 * h)',
        )
        require(failed_height(X) > 0, 'press_two_run: failed_height(X) > 0')
        n = 17 * (h + 1) + 12 * (k + 1)
        E = 27 * (h + 1) + 19 * (k + 1)
        require(
            n < 53 * (h + 1) and E < 2 * n,
            'press_two_run: n < 53 * (h + 1) and E < 2 * n',
        )
        P = (1, 2, 1, 2, 2)
        Q = (1, 2, 1, 2, 1, 2, 2)
        aw = P + P + Q
        bw = P + Q
        word = bw * k + aw + bw + aw * h
        start = x_from_z(Y)
        num, den = (start.numerator, start.denominator)
        require(den % 2 and den % 3, 'press_two_run: den % 2 and den % 3')
        maximum = 0
        for e in word:
            prod = 3 * num + den
            require(
                (prod & -prod).bit_length() - 1 == e,
                'press_two_run: (prod & -prod).bit_length() - 1 == e',
            )
            maximum = max(maximum, prod)
            num = prod // 2**e
            require(num > 0 and num % 2, 'press_two_run: num > 0 and num % 2')
        require(
            F(num, den) == start and len(word) == n and (sum(word) == E),
            'press_two_run: F(num, den) == start and len(word) == n and (sum(word) == E)',
        )
        require(
            F(maximum, den) == (16 * x_from_z(X) - 4) / 3,
            'press_two_run: F(maximum, den) == (16 * x_from_z(X) - 4) / 3',
        )
        fixtures.append(
            {
                'h': h,
                'k': k,
                'n': n,
                'E': E,
                'spread_exceeds_512': spread > 512,
                'spread_lower_integer': int(spread),
                'minimum_is_integer': Y.denominator == 1,
                'all_native_exponents_and_full_maximum_checked': True,
                'fails_L9717_at_single_B': True,
                'fails_integer_minimum_floor': True,
            }
        )
    out = {
        'standing': 'author exact checks; published-input ordinary exclusion',
        'excluded_maximal_A_run_count': 20,
        'flat_total_A_count_cap': 161,
        'asymptotic_base_total_A_count': 181,
        'two_run_family_large_run_threshold': 7,
        'fixtures': fixtures,
    }
    print(json.dumps(out, indent=2))
