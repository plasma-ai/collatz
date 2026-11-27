"""Exact native cycles and their actual positive-debt excursions."""

from fractions import Fraction as F


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rho(word):
    value = count = 0
    for exponent in word:
        value = 3 * value + 2**count
        count += exponent
    return value


def word(labels):
    return [exponent for s in labels for exponent in [1] * s + [2, 2]]


def parse(exponents):
    labels = []
    i = 0
    while i < len(exponents):
        s = 0
        while i < len(exponents) and exponents[i] == 1:
            s += 1
            i += 1
        require(s <= 2 and exponents[i:i + 2] == [2, 2], 'paired block')
        labels.append(s)
        i += 2
    require(word(labels) == exponents, 'complete paired parsing')
    return labels


def primitive(exponents):
    return all(
        exponents != exponents[:p] * (len(exponents) // p)
        for p in range(1, len(exponents)) if len(exponents) % p == 0
    )


def examine(labels):
    require(sum(labels) % 6 == 0, 'seven count residual')
    exponents = word(labels)
    K, A = len(exponents), sum(exponents)
    k, a = K // 2, A // 2
    require(K % 2 == A % 2 == 0, 'even source counts')
    D = 2**A - 3**K
    require(D > 0, 'positive full conductor')
    y = [rho(exponents)]
    for exponent in exponents:
        numerator = 3 * y[-1] + D
        require(numerator % 2**exponent == 0, 'exact native division')
        following = numerator >> exponent
        require(following > 0 and following % 2 == 1, 'positive odd numerator')
        y.append(following)
    require(y[-1] == y[0], 'complete rational closure')
    y.pop()
    prefix = [0]
    for exponent in exponents + exponents:
        prefix.append(prefix[-1] + exponent)
    debts = [a - prefix[i + k] + prefix[i] for i in range(K)]
    require(0 in debts, 'balanced cut')
    zero = debts.index(0)
    d = [debts[(zero + t) % K] for t in range(K + 1)]
    carry = [
        y[(zero + t + k) % K] - 2**d[t] * y[(zero + t) % K]
        if d[t] >= 0 else None
        for t in range(K + 1)
    ]
    t = 0
    out = []
    while t < K:
        if d[t] <= 0:
            t += 1
            continue
        start = t - 1
        crossing = None
        maxratio = F(0)
        while d[t] > 0:
            if crossing is not None:
                maxratio = max(maxratio, F(-carry[t], D * 4**d[t]))
            if d[t + 1] > 0 and carry[t] > 0 and carry[t + 1] < 0:
                crossing = t
            t += 1
        if crossing is None or carry[t - 1] >= 0:
            continue
        last = t - 1
        index = (zero + last) % K
        require(d[last] == 1, 'last positive debt is one')
        mn = -carry[last]
        divisions = sum(exponents[(zero + j) % K] for j in range(start, t))
        bound = F(2 * y[index] * (2**a - 3**k), D * 2**a)
        tests = {}
        for tag, precision in [('rows', t - start), ('divisions', divisions), ('whole_lap', A)]:
            modulus = 2**precision
            residue = mn * pow(D, -1, modulus) % modulus or modulus
            tests[tag] = dict(precision=precision, residue=str(residue), sharp=residue > bound)
        out.append(dict(
            labels=''.join(map(str, labels)), K=K, A=A,
            start=(zero + start) % K, crossing=(zero + crossing) % K,
            source_index=index, debts=d[start:t + 1],
            seed_debt=d[crossing], seed_carry=str(F(carry[crossing], D)),
            M=str(F(mn, D)), max_ratio=str(maxratio), sharp_B=str(bound), tests=tests,
        ))
    return out


def controls():
    fixtures = [
        (3, -1, 5, [1, 2]),
        (3, -1, 17, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, 13, [1, 1, 5]),
        (5, 1, 17, [1, 3, 3]),
        (3, 1, -1, [1]),
        (3, 1, -5, [1, 2]),
        (3, 1, -17, [1, 1, 1, 2, 1, 1, 4]),
    ]
    for multiplier, forcing, initial, exponents in fixtures:
        x = initial
        for exponent in exponents:
            numerator = multiplier * x + forcing
            require(numerator % 2**exponent == 0, 'control exact division')
            x = numerator // 2**exponent
            require(x % 2 == 1, 'control native valuation')
        require(x == initial, 'control complete closure')
    return len(fixtures)
