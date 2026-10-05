"""Claim-local helpers for L274: odd-chain words, backward
realization, the (i)-(iii) encoding predicate, cycle-face witnesses,
and class minima.

Conventions: signed accelerated odd maps U_c(v) = (3 v + c) / 2^e
with c = +-1 and e = v_2(3 v + c), on the committed INTO-1 odd-chain
domain: chains v_0 -> v_1 -> ... -> v_r of odd positives ENDING at
v_r = 1, full extraction, orbit words w = (e_0, ..., e_{r-1}) with
e_i >= 1 the extracted 2-exponents. Prefix exponents E_i = e_0 + ...
+ e_{i-1} (E_0 = 0), E = E_{r-1} + e_{r-1}, X = 2^E, register
rho = sum_i 3^(r-1-i) 2^(E_i). Realization of a word is decided
backward from v_r = 1 (each backward step needs 2^(e_i) v_{i+1} - c
divisible by 3 with odd positive quotient). Exact integers only.
"""

from itertools import combinations


def compositions(total, parts):
    """All tuples of `parts` integers >= 1 summing to `total`."""
    for cuts in combinations(range(1, total), parts - 1):
        word, previous = [], 0
        for cut in cuts:
            word.append(cut - previous)
            previous = cut
        word.append(total - previous)
        yield tuple(word)


def word_stats(word):
    """Return (prefix exponents E_i, E, X, rho) of an orbit word."""
    prefix, total = [], 0
    for exponent in word:
        prefix.append(total)
        total += exponent
    x_value = 1 << total
    rho = sum(3 ** (len(word) - 1 - i) * (1 << prefix[i])
              for i in range(len(word)))
    return prefix, total, x_value, rho


def backward(word, sign):
    """Backward realization from v_r = 1; the chain v_0..v_r or None."""
    value, chain = 1, [1]
    for exponent in reversed(word):
        numerator = (1 << exponent) * value - sign
        if numerator % 3:
            return None
        value = numerator // 3
        if value < 1 or value % 2 == 0:
            return None
        chain.append(value)
    return list(reversed(chain))


def encoding(word, sign, positivity='committed', tower='full'):
    """The (i)-(iii) predicate on a word's (X, rho) values.

    (i) chain shape is implicit in the word; (ii) the suffix tower of
    congruences (level 0 only when tower='level0'); (iii) positivity
    X - c rho > 0 under the committed convention, or the defective
    c (X - c rho) > 0 when positivity='wrong'.
    """
    r = len(word)
    prefix, _, x_value, rho = word_stats(word)
    levels = range(r) if tower == 'full' else (0,)
    for level in levels:
        suffix = sum(3 ** (r - 1 - i) * (1 << prefix[i])
                     for i in range(level, r))
        if (x_value - sign * suffix) % 3 ** (r - level):
            return False
    margin = x_value - sign * rho
    return (sign * margin > 0) if positivity == 'wrong' else (margin > 0)


def pair_bits(x_value, rho):
    """Synchronized lsd-first two-track word of the pair (X, rho)."""
    length = max(x_value.bit_length(), rho.bit_length())
    return [((x_value >> p) & 1, (rho >> p) & 1) for p in range(length)]


def class_minimum(r, total, sign):
    """min rho over realized words of the cell (r, E = total), or None."""
    values = [word_stats(word)[3] for word in compositions(total, r)
              if backward(word, sign)]
    return min(values) if values else None


def forward_orbit_period(start, sign, limit):
    """Least m <= limit with U_c^m(start) == start, else None."""
    value = start
    for steps in range(1, limit + 1):
        shifted = 3 * value + sign
        value = shifted >> ((shifted & -shifted).bit_length() - 1)
        if value == start:
            return steps
    return None


def cycle_witnesses(m, sign):
    """Odd x with U_c^m(x) == x found through the CYC-A reduction.

    c = -1: for each A with 2^A < 3^m, D = 3^m - 2^A; a length-m word
    with rho == 0 (mod D) and odd quotient proposes x = rho / D,
    confirmed by forward simulation (m steps, total extraction A,
    return to x). c = +1: the least A* with 2^A* > 3^m gives
    D = 2^A* - 3^m and the same divisibility scan; the A > A* range
    is covered by the bounded direct scan x <= 2 (3^m - 2^m) / 2^m.
    """
    witnesses = set()
    if sign == -1:
        span = m
        while (1 << span) < 3 ** m:
            divisor = 3 ** m - (1 << span)
            for word in compositions(span, m) if span >= m else ():
                rho = word_stats(word)[3]
                if rho % divisor == 0 and (rho // divisor) % 2 == 1:
                    if forward_orbit_period(rho // divisor, sign, m):
                        witnesses.add(rho // divisor)
            span += 1
        return witnesses
    span = 1
    while (1 << span) < 3 ** m:
        span += 1
    divisor = (1 << span) - 3 ** m
    for word in compositions(span, m) if span >= m else ():
        rho = word_stats(word)[3]
        if rho % divisor == 0 and (rho // divisor) % 2 == 1:
            witnesses.add(rho // divisor)
    bound = 2 * (3 ** m - 2 ** m) >> m
    for candidate in range(1, bound + 1, 2):
        value = candidate
        for _ in range(m):
            shifted = 3 * value + 1
            value = shifted >> ((shifted & -shifted).bit_length() - 1)
        if value == candidate:
            witnesses.add(candidate)
    return witnesses
