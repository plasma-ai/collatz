"""Exact positive-integer block orbits and periodic rational-shadow lifts."""

import math
import sys

sys.set_int_max_str_digits(0)

def require(condition, message):
    if not condition:
        raise AssertionError(message)


def step(n, mult=3, add=1):
    require(n > 0 and n % 2 == 1, "positive odd input")
    y = mult * n + add
    require(y > 0, "positive affine numerator")
    a = (y & -y).bit_length() - 1
    return y >> a, a


def trace(x, mult=3, add=1, blocks=16, stop_on_descent=False):
    n, total_a, total_t = x, 0, 0
    rows = []
    first = None
    for j in range(1, blocks + 1):
        if n == 1:
            break
        start, k = n, n.bit_length() - 1
        a_sum, t = 0, 0
        while a_sum <= k and n != 1:
            n, a = step(n, mult, add)
            a_sum += a
            t += 1
        total_a += a_sum
        total_t += t
        if n < x and first is None:
            first = j
        rows.append(dict(
            j=j, start=str(start), end=str(n), k=k, A=a_sum, t=t,
            total_A=total_a, total_t=total_t, below_source=n < x,
            complete=a_sum > k,
        ))
        if stop_on_descent and first is not None:
            break
    return dict(
        source=str(x), source_bits=x.bit_length(), mult=mult, add=add,
        first_descent=first, reached_one=n == 1, final_below_source=n < x,
        rows=rows,
    )


def slow_check(result):
    """Recompute each edge by division and carry, checking the first crossing."""
    x = int(result['source'])
    n = x
    d, c = result['mult'], result['add']
    total_a = total_t = 0
    first = None
    for j, row in enumerate(result['rows'], 1):
        start = n
        k = 0
        while 2 ** (k + 1) <= start:
            k += 1
        a_sum = t = carry = 0
        while a_sum <= k and n != 1:
            y, a = d * n + c, 0
            while y % 2 == 0:
                y //= 2
                a += 1
            require(a > 0 and y > 0 and y % 2, 'exact edge domain')
            carry = d * carry + c * (1 << a_sum)
            a_sum += a
            t += 1
            n = y
            require((1 << a_sum) * n == d ** t * start + carry,
                    'block absolute carry identity')
        total_a += a_sum
        total_t += t
        expected = dict(j=j, start=str(start), end=str(n), k=k, A=a_sum, t=t,
                        total_A=total_a, total_t=total_t, below_source=n < x,
                        complete=a_sum > k)
        require(row == expected, 'independent block replay')
        if n < x and first is None:
            first = j
    require(first == result['first_descent'], 'first boundary descent')
    require((n == 1) == result['reached_one'], 'termination')
    return True


def shadow(word, d, c):
    """Reduced periodic rational center of a specified valuation word."""
    A = C = 0
    for a in word:
        C = d * C + c * (1 << A)
        A += a
    den = (1 << A) - d ** len(word)
    g = math.gcd(C, den)
    p, q = C // g, den // g
    if q < 0:
        p, q = -p, -q
    require(q > 0 and q % 2, 'odd shadow denominator')
    return p, q


def lift(word, repeats, d, c, translate=0):
    p, q = shadow(word, d, c)
    V = repeats * sum(word)
    modulus = 1 << (V + 1)
    x = (p * pow(q, -1, modulus)) % modulus + translate * modulus
    require(x > 0 and x % 2, 'positive ordinary lift')
    n = x
    for _ in range(repeats):
        for a in word:
            n, actual = step(n, d, c)
            require(a == actual, 'full prescribed word realized')
    return x, dict(word=list(word), repeats=repeats, V=V, modulus_bits=V + 2,
                   p=p, q=q, translate=translate, after_shadow=str(n))
