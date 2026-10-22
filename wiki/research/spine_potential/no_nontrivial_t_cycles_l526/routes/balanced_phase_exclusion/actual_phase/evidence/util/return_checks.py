"""Actual return joins, unit transports, and mixed divisibility controls.

Called by the owner's main.py. All arithmetic is integer or Fraction.
The two large return joins enumerate each half law, not their Cartesian
product; all same-cell pairs are then visited. No discovery search or files
written. The infinite return-tail theorem is proved and checked under L900.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb


def words(length: int, weight: int):
    for positions in combinations(range(length), weight):
        mask = value = 0
        for i in positions:
            mask |= 1 << i
            value = 3 * value + (1 << i)
        yield mask, value


def carry(mask: int) -> int:
    value = 0
    for i in range(mask.bit_length()):
        if (mask >> i) & 1:
            value = 3 * value + 2**i
    return value


def rotate(mask: int, length: int, steps: int) -> int:
    steps %= length
    return (mask >> steps) | ((mask & (2**steps - 1)) << (length - steps))


def locate(mask: int, length: int, weight: int, cut: int, d: int):
    left, right = mask & (2**cut - 1), mask >> cut
    j = left.bit_count()
    return 3**(weight - j) * carry(left) % d, -2**cut * carry(right) % d, j


def move(x: int, y: int, j: int, b: int, c: int,
         weight: int, cut: int, d: int, direction: int):
    if direction == 1:
        term = c * 2**cut * 3**(weight - j + b - c) - b * 3**weight
        unit = pow(2, -1, d)
        return (3**b * x + term) * unit % d, (3**b * y + term) * unit % d, j - b + c
    term = -c * 2**cut * 3**(weight - j) + b * 3**weight
    unit = pow(3**b, -1, d)
    return (2 * x + term) * unit % d, (2 * y + term) * unit % d, j + b - c


def unit_controls() -> tuple[bool, bool, int]:
    transport_ok = fold_ok = True
    count = 0
    for length in range(2, 11):
        for mask in range(2**length):
            weight = mask.bit_count()
            delta = 2**length - 3**weight
            d = abs(delta)
            if d <= 1:
                continue
            for cut in range(1, length):
                x, y, j = locate(mask, length, weight, cut, d)
                b, c = mask & 1, (mask >> cut) & 1
                transport_ok &= move(x, y, j, b, c, weight, cut, d, 1) == locate(
                    rotate(mask, length, 1), length, weight, cut, d)
                b, c = (mask >> (length - 1)) & 1, (mask >> (cut - 1)) & 1
                transport_ok &= move(x, y, j, b, c, weight, cut, d, -1) == locate(
                    rotate(mask, length, -1), length, weight, cut, d)
                if delta > 0:
                    su, sv = carry(mask & (2**cut - 1)), carry(mask >> cut)
                    left_fold = 3**(weight - j) * su // d
                    right_fold = (2**cut * sv + d - 1) // d
                    for t in range(cut + 1):
                        modulus = 2**t
                        residue = -pow(3, -j, modulus) * su - left_fold - right_fold
                        fold_ok &= (residue % modulus == 0) == ((x - y) % modulus == 0)
                    for h in range(weight - j + 1):
                        modulus = 3**h
                        residue = pow(2, -(length - cut), modulus) * sv - left_fold - right_fold
                        fold_ok &= (residue % modulus == 0) == ((x - y) % modulus == 0)
                count += 1
    # Actual positive closures and the literal negative cycle, through a full orbit.
    for start, length in [(1, 6), (2, 6), (-17, 11)]:
        value, mask = start, 0
        for i in range(length):
            bit = value % 2
            mask |= bit << i
            value = (3 * value + 1) // 2 if bit else value // 2
        weight, cut = mask.bit_count(), length // 2
        d = abs(2**length - 3**weight)
        transport_ok &= value == start
        for r in range(length):
            x, y, _ = locate(rotate(mask, length, r), length, weight, cut, d)
            transport_ok &= x == y
        if start == -17:
            transport_ok &= weight == 7 and d == 139 and carry(mask) == 2363
    return transport_ok, fold_ok, count


def first_return(mask: int, length: int, cut: int, j: int):
    count = (mask & (2**cut - 1)).bit_count()
    for r in range(1, length):
        count += ((mask >> ((r + cut - 1) % length)) & 1) - ((mask >> (r - 1)) & 1)
        if count == j + 1 and (mask >> r) & 1 and not (mask >> ((r + cut) % length)) & 1:
            return r, (mask & (2**r - 1)).bit_count()
    raise ValueError("An up-crossing must have a subsequent down-crossing")


def long_join(row: dict) -> bool:
    length, weight, s = row['A'], row['K'], row['s']
    m, k = length // 2, weight // 2
    cut, j = m - 1, k - 1
    d, bins = 2**length - 3**weight, 2**s
    total = comb(m - 2, j) * comb(m, k)
    r0, h0 = m - 2, k - 2
    c, e = 2**(cut - 1) * 3**k, pow(2, -1, d) * 3**(weight - 1) % d
    right = defaultdict(list)
    for v, sv in words(m, k):
        y = -2**cut * sv % d
        right[((y + 1) * bins - 1) // d].append((v, y))
    coarse = long_coarse = joint = 0
    ok = True
    for u, su in words(m - 2, j):
        x = (3**(k + 1) * su + c) % d
        for v, y in right[((x + 1) * bins - 1) // d]:
            coarse += 1
            word = (u << 1) | 2**cut | (v << (cut + 1))
            r, h = first_return(word, length, cut, j)
            if (r, h) != (r0, h0):
                continue
            long_coarse += 1
            rotated = rotate(word, length, r)
            ud, vd = (rotated >> 1) & (2**(cut - 1) - 1), rotated >> (cut + 1)
            xd, yd = (3**k * carry(ud) + e) % d, -2**cut * carry(vd) % d
            if ((xd + 1) * bins - 1) // d == ((yd + 1) * bins - 1) // d:
                joint += 1
                ok &= 2**r * (xd - yd) == 3**h * (x - y)
    p = Fraction(k * (k - 1), m * (m - 1) * (m - 2))
    return (ok and 7 * weight > 4 * length and 2 * 3**weight <= 2**length
            and [d, total, r0, h0] == [row['D'], row['N'], row['r'], row['h']]
            and bins >= 2**r0 + 3**h0 and total * p == row['long_count']
            and [coarse, long_coarse, joint] == [row['coarse_all'], row['long_coarse'], row['long_joint']]
            and Fraction(bins * long_coarse, total) == Fraction(*row['charge']))


def unit_join(row: dict) -> tuple[bool, bool]:
    length, weight, s = row['A'], row['K'], row['s']
    cut, j = length // 2, weight // 2
    d, width = 2**length - 3**weight, 2**(length - s)
    total = comb(cut - 2, j - 1) * comb(cut, weight - j)
    limit, tmax, hmax = length - s, min(8, cut), min(6, weight - j)
    forward, binary = [0] * (limit + 1), [0] * (limit + 1)
    mixed = [[0] * (hmax + 1) for _ in range(tmax + 1)]
    two_sided = [[0] * 7 for _ in range(tmax + 1)]
    right = defaultdict(list)
    for v, sv in words(cut, weight - j):
        y = -2**cut * sv % d
        right[y // width].append((v, y))
    ok = (5 * (width - 1) < d and d == row['D'] and total == row['N'])
    for u, su in words(cut - 2, j - 1):
        p = (u << 1) | 2**(cut - 1)
        x = 3**(weight - j) * (6 * su + 2**(cut - 1)) % d
        for v, y in right[x // width]:
            word, difference = p | (v << cut), x - y
            credit = limit if difference == 0 else min(
                limit, (abs(difference) & -abs(difference)).bit_length() - 1)
            for t in range(credit + 1):
                binary[t] += 1
            reached, xx, yy, jj = 0, x, y, j
            forward[0] += 1
            ones = 0
            for t in range(1, limit + 1):
                b, c = (word >> (t - 1)) & 1, (word >> ((t + cut - 1) % length)) & 1
                xp, yp, jp = move(xx, yy, jj, b, c, weight, cut, d, 1)
                if xp // width != yp // width:
                    break
                ones += b
                ok &= 2 * (xp - yp) == 3**b * (xx - yy)
                ok &= 2**t * (xp - yp) == 3**ones * difference and difference % 2**t == 0
                forward[t] += 1
                reached, xx, yy, jj = t, xp, yp, jp
            past, xx, yy, jj = 0, x, y, j
            past_weights = [0]
            for r in range(1, 7):
                b, c = (word >> (length - r)) & 1, (word >> ((cut - r) % length)) & 1
                xp, yp, jp = move(xx, yy, jj, b, c, weight, cut, d, -1)
                ok &= (xp, yp, jp) == locate(rotate(word, length, -r), length, weight, cut, d)
                past_weights.append(past_weights[-1] + b)
                if r == past + 1 and xp // width == yp // width:
                    ok &= 2 * (xx - yy) == 3**b * (xp - yp)
                    past = r
                xx, yy, jj = xp, yp, jp
            for t in range(tmax + 1):
                for h in range(hmax + 1):
                    mixed[t][h] += difference % (2**t * 3**h) == 0
                for r in range(7):
                    if t <= reached and r <= past:
                        two_sided[t][r] += 1
                        ok &= difference % (2**t * 3**past_weights[r]) == 0
    majorant = all(a <= b for a, b in zip(forward, binary)) and forward[-1] == binary[-1]
    return (ok and majorant and binary == row['binary'] and forward == row['forward'],
            mixed == row['mixed'] and two_sided == row['two_sided'])


def precision_witness(row: dict) -> bool:
    word = row['word']
    length, weight, cut = row['A'], row['K'], row['A'] // 2
    mask = sum(int(bit) * 2**i for i, bit in enumerate(word))
    d, width = 2**length - 3**weight, 2**(length - row['s'])
    x, y, j = locate(mask, length, weight, cut, d)
    difference = x - y
    x1, y1, _ = locate(rotate(mask, length, -1), length, weight, cut, d)
    x2, y2, _ = locate(rotate(mask, length, -2), length, weight, cut, d)
    return (len(word) == length and word.count('1') == weight
            and word[0] == '0' and word[cut - 1] == '1' and j == weight // 2
            and [x, y, difference] == [row['x'], row['y'], row['difference']]
            and x // width == y // width and difference == 2**row['v2'] * 3**row['v3'] * 17
            and difference % 2**13 == 0 and difference % 9 != 0 and word[-2:] == '11'
            and x1 // width == y1 // width and x2 // width != y2 // width)
