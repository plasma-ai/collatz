"""Exact run minima and proper-factor residue tests on a specified family."""
from fractions import Fraction
from .exact import check, path

def rho(w):
    out = 0
    for i, b in enumerate(w):
        if b:
            out = 3 * out + 2 ** i
    return out

def factor_data(w):
    n, k = (len(w), sum(w))
    numerator = rho(w)
    residue = -numerator * pow(3 ** k, -1, 2 ** n) % 2 ** n
    endpoint = (3 ** k * residue + numerator) // 2 ** n
    return (residue, endpoint)

def factor_run(r):
    h = (3 ** r).bit_length() - r
    check(2 ** (r + h - 1) < 3 ** r < 2 ** (r + h), '2 ** (r + h - 1) < 3 ** r < 2 ** (r + h)')
    word = tuple(([1] * r + [0] * h) * 2 + [1] * r + [0] * (h + 1))
    n, k = (len(word), sum(word))
    d = 2 ** n - 3 ** k
    b = 2 ** (n - k) * (3 ** k - 2 ** k) // d + 1
    check(n < 2 * k and d > 0, 'n < 2 * k and d > 0')
    check(all((word != word[i:] + word[:i] for i in range(1, n))), 'all((word != word[i:] + word[:i] for i in range(1, n)))')
    check(3 ** r - 1 < b, '3 ** r - 1 < b')
    amplification = Fraction(3 ** r, 2 ** r)
    maximum = Fraction(1)
    first_fail = None
    count = 0
    for length in range(1, n):
        for start in range(n):
            factor = (word + word)[start:start + length]
            ratio = Fraction(3 ** sum(factor), 2 ** length)
            maximum = max(maximum, ratio)
            residue, endpoint = factor_data(factor)
            if residue >= b or endpoint >= b:
                count += 1
                if first_fail is None:
                    first_fail = {'length': length, 'start': start, 'word': ''.join(map(str, factor)), 'residue': residue, 'endpoint': endpoint}
    check(maximum == amplification and amplification < b, 'maximum == amplification and amplification < b')
    alpha = Fraction(3 ** r, 2 ** (r + h))
    beta = Fraction(3 ** r - 2 ** r, 2 ** (r + h))
    start = beta * (alpha ** 2 + alpha + 1) / (2 - alpha ** 3)
    starts = [start, alpha * start + beta]
    starts.append(alpha * starts[-1] + beta)
    check(all((0 < x < 5 for x in starts)), 'all((0 < x < 5 for x in starts))')
    record = {'r': r, 'h': h, 'N': n, 'K': k, 'D': d, 'B': b, 'single_run_min': 3 ** r - 1, 'max_factor_amplification': str(maximum), 'rational_run_starts': list(map(str, starts)), 'proper_factors_failing_residue_or_endpoint': count, 'first_fail': first_fail}
    return record


def run_factors():
    records = [factor_run(r) for r in (3,4,8,16,32)]
    check([row['first_fail']['length'] for row in records] == [6,8,15,28,55],
          'first overflowing proper-factor lengths')
    states, word = path(7,5)
    check(word == (1,1,1,0,1) and states == [7,11,17,26,13,20], 'literal separated-run foil')
    check(states[-1] < 3**sum(word)-1, 'separated odd-run minima cannot be multiplied')
    return records
