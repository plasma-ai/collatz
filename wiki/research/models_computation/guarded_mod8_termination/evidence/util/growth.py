"""Finite falsification checks for the newly written rational-band argument.

No solver and no matrix search. These exact checks exercise boundary words,
the selected inverse chain, rational floors and finite aligned-window bounds.
They do not replace the quantified proof.
"""
from collections import Counter
from fractions import Fraction


def require(ok, detail):
    if not ok:
        raise RuntimeError(detail)


def v3(n):
    require(n > 0, ('v3', n))
    result = 0
    while n % 3 == 0:
        result += 1
        n //= 3
    return result


TABLE = {1: 4, 2: 3, 4: 6, 5: 3, 7: 4, 8: 5}
floor_count = chain_count = frequency_count = 0
for length in range(1, 6):
    radix = 2**length
    denominator = radix - 1
    for digit_value in range(radix):
        for entrance in (1, 2, 5):
            x = denominator * entrance + digit_value
            for t in (v3(x) + 1, v3(x) + 2):
                high = (radix**(2*t)*x-digit_value)//denominator
                require(high >= 3**t, ('high', length, digit_value, t))
                nu = digit_value + denominator * (high % (3**t))
                rational = Fraction(nu, 3**t * denominator)
                alpha = v3(rational.denominator)
                require(0 < rational < 1 and alpha >= t-v3(x), ('rational', rational))
                require(denominator % (rational.denominator//3**alpha) == 0, 'denominator divisor')
                for m in (0, 1, 2, 5, 11):
                    middle_length = length*m
                    middle = digit_value * (radix**m-1)//denominator
                    theta = (middle + (2**middle_length)*(high % (3**t)))//(3**t)
                    require(theta == (2**middle_length*rational.numerator)//rational.denominator,
                            ('floor', length, digit_value, t, m))
                    floor_count += 1
                    for low_length, low in ((0, 0), (2, 0), (2, 3)):
                        y = (high << (middle_length+low_length)) + (middle << low_length) + low
                        if y % 3 == 0:
                            continue
                        n, p = y, 0
                        for _ in range(t):
                            j = TABLE[n % 9]
                            n, rem = divmod((n << j)-1, 3)
                            require(rem == 0 and n % 3 != 0 and n % 8 == 5, ('inverse', n))
                            p += j
                        low_bound = 2**(low_length+p)
                        high_and_middle = (high//(3**t))*(2**middle_length)+theta
                        require(n//low_bound == high_and_middle and p <= 6*t, ('bands', length, t, m))
                        chain_count += 1
                for q in (1, 2, 3, 5):
                    c3 = 1+v3(q*length)
                    period_bound = 2*length*3**max(alpha-c3, 0)
                    eta = Fraction(1, 2**q) + Fraction(3)**(c3-alpha)
                    counts = Counter()
                    remainder = rational.numerator
                    for n in range(1, 129):
                        digit, remainder = divmod(remainder * 2**q, rational.denominator)
                        counts[digit] += 1
                        require(counts[digit] <= (n+period_bound)*eta,
                                ('frequency', rational, length, q, n, digit, counts[digit]))
                        frequency_count += 1

print(f'PASS: {floor_count} rational-floor identities, {chain_count} exact inverse-band cases, '
      f'{frequency_count} aligned-window inequalities; no matrix or solver search.')
