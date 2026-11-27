"""Exact graph, finite-marker, shift-precision, and shadow-lift controls."""

from fractions import Fraction as F
from itertools import combinations
from .arithmetic import outside, val
from .checking import require
from .fixtures import PRIMARY_SPECS

def gap(word, mult=3, sign=1):
    a = 0
    odd = 0
    for j, letter in enumerate(word):
        if letter == "1":
            a *= mult
            odd += 1
        else:
            a += sign * 2**j
    return len(word), odd, a


def fixture(name, depths, words):
    rows = []
    clocks, odds, carries = [0], [0], [0]
    for i, word in enumerate(words):
        g, o, a = gap(word)
        k, d = g + depths[i + 1], o + depths[i]
        rows.append((k, d, a))
        carries.append(3**d * carries[-1] + 2 ** clocks[-1] * a)
        clocks.append(clocks[-1] + k)
        odds.append(odds[-1] + d)
    mod = 2 ** (clocks[-1] + 1)
    source = ((2 ** clocks[-1] - carries[-1]) * pow(3 ** odds[-1], -1, mod)) % mod
    if source == 0:
        source = mod
    while source % 3 == 0:
        source += mod
    banks = [source]
    for k, d, a in rows:
        z = 3**d * banks[-1] + a
        require(z % 2 ** k == 0, 'cross_ratios.fixture: z % 2 ** k == 0')
        z //= 2**k
        require(z > 0 and z % 2 == 1, 'cross_ratios.fixture: z > 0 and z % 2 == 1')
        banks.append(z)
    full = "".join("1" * depths[i] + words[i] for i in range(len(words)))
    full += "1" * depths[-1]
    x = 2 ** depths[0] * source - 1
    for b in full:
        require(x % 2 == int(b), 'cross_ratios.fixture: x % 2 == int(b)')
        x = (3 * x + 1) // 2 if b == "1" else x // 2
    require(x == 3 ** depths[-1] * banks[-1] - 1, 'cross_ratios.fixture: x == 3 ** depths[-1] * banks[-1] - 1')
    poles = [F(a, 3**s) for a, s in zip(carries, odds)]
    q0, q1, q2, q3 = poles
    q_cross = (q1 - q0) * (q3 - q2) / ((q2 - q0) * (q3 - q1))
    q_complement = (q3 - q0) * (q2 - q1) / ((q2 - q0) * (q3 - q1))
    require(q_cross + q_complement == 1, 'cross_ratios.fixture: q_cross + q_complement == 1')
    require(0 < q_cross < 1, 'cross_ratios.fixture: 0 < q_cross < 1')
    for x in [F(source), F(source + mod), F(1), F(7), F(13, 5)]:
        r = [1 / (x + q) for q in poles]
        d = {(i, j): r[i] - r[j] for i, j in combinations(range(4), 2)}
        require(d[0, 2] * d[1, 3] == d[0, 1] * d[2, 3] + d[0, 3] * d[1, 2], 'cross_ratios.fixture: d[0, 2] * d[1, 3] == d[0, 1] * d[2, 3] + d[0, 3] * d[1, 2]')
        require(d[0, 1] * d[2, 3] / (d[0, 2] * d[1, 3]) == q_cross, 'cross_ratios.fixture: d[0, 1] * d[2, 3] / (d[0, 2] * d[1, 3]) == q_cross')
        marked = (r[0] - r[1]) * r[2] / ((r[0] - r[2]) * r[1])
        require(marked == (q1 - q0) / (q2 - q0), 'cross_ratios.fixture: marked == (q1 - q0) / (q2 - q0)')
        # A marked infinity in the pole coordinate corresponds to R=0:
        # it still cancels X. A fixed finite reciprocal mark is different.
        mark = F(1)
        if all(z != mark for z in r[:3]):
            finite_mark = (r[0] - r[1]) * (r[2] - mark) / ((r[0] - r[2]) * (r[1] - mark))
            predicted = (q1-q0) / (q2-q0) * (1-mark*(x+q2)) / (1-mark*(x+q1))
            require(finite_mark == predicted, 'cross_ratios.fixture: finite_mark == predicted')
    # The positive source marker produces an exact affine numerator/root.
    marker = F(1)
    z = F(source)
    ratio = (q1-q0) / (q2-q0) * (1-marker*(z+q2)) / (1-marker*(z+q1))
    flat = (q1-q0) / (q2-q0)
    difference = ratio-flat
    require(difference == -flat * marker * (q2 - q1) / (1 - marker * (z + q1)), 'cross_ratios.fixture: difference == -flat * marker * (q2 - q1) / (1 - marker * (z + q1))')
    for shift in [1, 2, 4, 16]:
        marker = -F(1, shift)
        r = [1/(z+q) for q in poles]
        marked = (r[0]-r[1])*(r[2]-marker)/((r[0]-r[2])*(r[1]-marker))
        require(marked - flat == flat * (q2 - q1) / (z + q1 + shift), 'cross_ratios.fixture: marked - flat == flat * (q2 - q1) / (z + q1 + shift)')
        for n, q in zip(clocks[1:], poles[1:]):
            require(n > val(shift, 2), 'cross_ratios.fixture: n > val(shift, 2)')
            shifted = z+q+shift
            require(val(shifted.numerator, 2) - val(shifted.denominator, 2) == val(shift, 2), 'cross_ratios.fixture: val(shifted.numerator, 2) - val(shifted.denominator, 2) == val(shift, 2)')
    return {
        "fixture": name,
        "source": str(source),
        "pole_dyadic_clocks": clocks,
        "cross_ratio_num_bits": q_cross.numerator.bit_length(),
        "cross_ratio_den_bits": q_cross.denominator.bit_length(),
        "cross_ratio_v2": val(q_cross.numerator, 2)-val(q_cross.denominator, 2),
        "cross_ratio_v2_expected": clocks[2]-clocks[1],
        "source_marker_outside_den_bits": outside(difference.denominator).bit_length(),
        "source_marker_sign": 1 if difference > 0 else -1,
        "checked_ordinary_letters": len(full),
    }


def run():
    result = [fixture(name, list(depths), [word.translate(str.maketrans('EO', '01')) for word in words]) for name, depths, words, _, _ in PRIMARY_SPECS[:3]]
    for row in result:
        require(row['cross_ratio_v2'] == row['cross_ratio_v2_expected'], "cross_ratios.run: row['cross_ratio_v2'] == row['cross_ratio_v2_expected']")
    require(F(9 * (7 - 7), 4096) == 0, 'cross_ratios.run: F(9 * (7 - 7), 4096) == 0')
    require(2 ** 3 == 3 ** 2 - 1, 'cross_ratios.run: 2 ** 3 == 3 ** 2 - 1')
    require(2 ** 5 == 5 ** 2 + 7, 'cross_ratios.run: 2 ** 5 == 5 ** 2 + 7')
    for depth in [2, 3, 8, 64]:
        g, o, toll = gap('0' + '1' * depth + '0')
        shadow = -F(toll, 3 ** o)
        require(shadow == -1 - 2 * F(2, 3) ** depth, 'cross_ratios.run: shadow == -1 - 2 * F(2, 3) ** depth')
        require(-2 < shadow < -1, 'cross_ratios.run: -2 < shadow < -1')
        modulus = 2 ** g
        least = -toll * pow(3 ** o, -1, modulus) % modulus
        require(least == 2 ** (depth + 1) - 1, 'cross_ratios.run: least == 2 ** (depth + 1) - 1')
    return result
