"""Exact word arithmetic for the retained gain bounds."""

from fractions import Fraction as Q


def need(condition, label):
    if not condition:
        raise ValueError(label)


def valuation(n):
    need(n > 0, 'positive valuation argument')
    return (n & -n).bit_length()-1


def numerator(word, multiplier=3):
    value = total = 0
    for exponent in word:
        need(type(exponent) is int and exponent >= 1, 'positive exponent')
        value = multiplier*value+(1 << total)
        total += exponent
    return value


def cycle(word):
    denominator = (1 << sum(word))-3**len(word)
    need(denominator > 0, 'contracting word')
    first = value = Q(numerator(word), denominator)
    values = []
    for e in word:
        values.append(value)
        need(value > 0 and value.numerator % 2 and value.denominator % 2,
             'positive odd rational vertex')
        value = (3*value+1)/(1 << e)
    need(value == first and len(set(values)) == len(word), 'simple rational closure')
    return values


def actual_cycle(seed, multiplier=3, offset=1):
    values, word, value = [], [], seed
    seen = set()
    while value not in seen:
        need(len(word) < 10000, 'finite control must close')
        seen.add(value)
        values.append(value)
        raw = multiplier*value+offset
        e = valuation(raw)
        need(e >= 1, 'positive exponent on literal control')
        word.append(e)
        value = raw >> e
    need(value == seed, 'periodic control seed')
    return values, word


def path(seed, word):
    need(seed > 0 and seed % 2, 'ordinary positive odd source')
    values = [seed]
    gain = peak = Q(1)
    for e in word:
        raw = 3*values[-1]+1
        need(valuation(raw) == e, 'exact ordinary exponent')
        values.append(raw >> e)
        gain *= Q(3, 1 << e)
        peak = max(peak, gain)
    return values, gain, peak


def records(word):
    gains = [Q(1)]
    for e in word:
        gains.append(gains[-1]*Q(3, 1 << e))
    rho = gains[-1]
    need(rho < 1, 'contracting record problem')
    answer = []
    for r in range(len(word)):
        if all(gains[r] < gains[j] for j in range(r)) and all(
            rho*gains[r] < gains[j] for j in range(r+1, len(word))
        ):
            answer.append(r)
    need(answer, 'existence of homogeneous record')
    return answer


def exposure(word, height):
    need(height > 1, 'nonempty native interval')
    depth = 1
    while 1 << (depth-1) < height:
        depth += 1
    k = len(word)
    gains = [Q(1)]
    for i in range(k+depth):
        gains.append(gains[-1]*Q(3, 1 << word[i % k]))
    rho = gains[k]
    ratios = []
    for i in range(k):
        window = sum(word[(i+j) % k] for j in range(depth))
        direct = 3*gains[i]*(height-1)/((1 << (window+1))*3**depth)
        shifted = 3*(height-1)*gains[i+depth]/(2*9**depth)
        need(direct == shifted, 'wrapped shifted-gain identity')
        ratios.append(direct)
    need(ratios[-1] <= rho*(height-1)/6**depth < Q(1, 2*3**depth),
         'closing row exposure bound')
    need(Q(2*9**depth, 3)/(height-1) > 6*height**2,
         'rational weaker gain threshold')
    return depth, ratios


def all_record_exposures(word, offset=1):
    rho = Q(3**len(word), 1 << sum(word))
    height = Q(offset*len(word), 3)/(1-rho)
    rows = {}
    for r in records(word):
        depth, values = exposure(word[r:]+word[:r], height)
        rows[r] = (depth, values)
    for r, (_, first) in rows.items():
        for s, (_, second) in rows.items():
            if r == s:
                continue
            for i, value in enumerate(first):
                other = second[(i+r-s) % len(word)]
                need(rho*value < other < value/rho, 'same physical row at two records')
    maxima = [max(values) for _, values in rows.values()]
    need(min(maxima) > rho*max(maxima), 'record maximum comparison')
    return rows
