"""Exact arithmetic of the literal words; all obligations survive -O."""
from fractions import Fraction as F


def need(condition, label):
    if not condition:
        raise ValueError(label)


def numerator(word, multiplier=3):
    value = total = 0
    for exponent in word:
        need(type(exponent) is int and exponent >= 1, 'positive exponent')
        value = multiplier*value + (1 << total)
        total += exponent
    return value


def valuation(n):
    need(n > 0, 'positive valuation argument')
    return (n & -n).bit_length()-1


def least(word, multiplier=3, offset=1):
    total = sum(word)
    modulus = 1 << (total+1)
    r = ((1 << total)-offset*numerator(word, multiplier))*pow(multiplier**len(word), -1, modulus) % modulus
    need(0 < r < modulus and r % 2, 'positive odd representative')
    return r


def trace(seed, word, multiplier=3, offset=1):
    values = [seed]
    for exponent in word:
        raw = multiplier*values[-1]+offset
        need(valuation(raw) == exponent, 'literal exponent')
        values.append(raw >> exponent)
    return values


def repaired_cost(word):
    r, modulus = least(word), 1 << (sum(word)+1)
    for j in range(3):
        n = r+j*modulus
        if n >= 5 and n % 3 and 1 not in trace(n, word):
            return n
    raise ValueError('three representatives must suffice')


def analyze(word):
    k, e = len(word), sum(word)
    denominator = (1 << e)-3**k
    need(denominator > 0, 'contracting unit word')
    start = current = numerator(word)
    nums, gains = [], [F(1)]
    for exponent in word:
        nums.append(current)
        current, rem = divmod(3*current+denominator, 1 << exponent)
        need(rem == 0 and nums[-1] % 2, 'odd rational literal row')
        gains.append(gains[-1]*F(3, 1 << exponent))
    need(current == start, 'rational closure')
    rho = gains[-1]
    height = F(k, 3)/(1-rho)
    need(height > 1, 'height domain')
    depth = 1
    while 1 << (depth-1) < height:
        depth += 1
    suffix = [None]*(k+1)
    for i in range(k-1, -1, -1):
        suffix[i] = gains[i] if i == k-1 else min(gains[i], suffix[i+1])
    records, before = [], None
    for i in range(k):
        if ((before is None or gains[i] < before)
                and (i == k-1 or rho*gains[i] < suffix[i+1])):
            records.append(i)
        before = gains[i] if before is None else min(before, gains[i])
    need(bool(records), 'record existence')
    blocks = [[word[(i+j) % k] for j in range(depth)] for i in range(k)]
    costs = [least(block) for block in blocks]
    moduli = [1 << (sum(block)+1) for block in blocks]
    maxima = []
    for record in records:
        gain, maximum = F(1), F(0)
        for j in range(k-1):
            i = (record+j) % k
            maximum = max(maximum, 3*gain*(height-1)/(moduli[i]*3**depth))
            gain *= F(3, 1 << word[i])
        maxima.append(maximum)
    return {'word': word, 'K': k, 'E': e, 'D': denominator,
            'y': [F(n, denominator) for n in nums], 'u': gains, 'rho': rho,
            'H': height, 't': depth, 'records': records, 'exposures': maxima,
            'blocks': blocks, 'r': costs, 'M': moduli,
            'bad': [i for i in range(k) if costs[i]*denominator > nums[i]]}


def eligible(data):
    return len(set(data['y'])) == data['K'] and min(data['y']) > 1
