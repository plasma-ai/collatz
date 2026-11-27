"""Exact finite tests of genuine output clocks; no infinite-source inference."""

from fractions import Fraction as Q
from itertools import product

from .obligations import require

MAC = ('1101110', '1110110')


def step(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def word_data(z, length):
    w, odd, dep = ('', 0, 0)
    for j in range(length):
        e = int(z % 2 == 0)
        w += str(e)
        odd += e
        dep = 3 * dep if e else dep + 2**j
        z = step(z)
    return (z, w, odd, dep)


def residue(w):
    r, mul, dep = (0, 1, 0)
    for j, e in enumerate(map(int, w)):
        value = (mul * r + dep) // 2**j
        r += (value - (1 - e)) % 2 * 2**j
        if e:
            mul *= 3
            dep *= 3
        else:
            dep += 2**j
    return r


def source(bits):
    w = ''.join((MAC[b] for b in bits))
    r, modulus = (residue(w), 2 ** len(w))
    z = r + modulus * ((5 - r) * pow(modulus, -1, 9) % 9)
    if z < 2:
        z += 9 * modulus
    require(z % 36 == 32, 'z % 36 == 32')
    zs = [z]
    for b in bits:
        z, actual, _, _ = word_data(z, 7)
        require(actual == MAC[b], 'actual == MAC[b]')
        zs.append(z)
    return (zs, modulus)


def next_clock(z, mode='odd'):
    start = z
    w, odd, dep = ('', 0, 0)
    while odd < 5 if mode == 'odd' else len(w) - odd < 2:
        e = int(z % 2 == 0)
        j = len(w)
        w += str(e)
        odd += e
        dep = 3 * dep if e else dep + 2**j
        z = step(z)
    require(
        z * 2 ** len(w) == 3**odd * start + dep,
        'z * 2 ** len(w) == 3 ** odd * start + dep',
    )
    return (z, w, odd, dep)


def clock_run(bits, mode='odd'):
    zs, _ = source(bits)
    remainders = [2 * zs[j] - zs[j + 1] for j in range(len(bits))]
    z = remainders[0]
    require(2 <= z < zs[0], '2 <= z < zs[0]')
    a, b, elapsed = (Q(1), Q(0), 0)
    rows = []
    for j in range(min(len(bits) - 1, 16)):
        z, w, odds, dep = next_clock(z, mode)
        elapsed += len(w)
        D = 172 - 36 * (2 * bits[j] - bits[j + 1])
        anew = a * Q(3) ** (odds - 5) * Q(2) ** (7 - len(w))
        b = (3**odds * b + dep) / 2 ** len(w) - anew * Q(D, 128)
        a = anew
        require(z == a * remainders[j + 1] + b, 'z == a * remainders[j + 1] + b')
        expected = (
            Q(2) ** (7 * (j + 1) - elapsed)
            if mode == 'odd'
            else Q(3, 2) ** (elapsed - 7 * (j + 1))
        )
        require(a == expected, 'a == expected')
        rows.append(
            dict(
                i=j + 1,
                pair=bits[j : j + 2],
                word=w,
                length=len(w),
                odds=odds,
                elapsed=elapsed,
                a=str(a),
                b=str(b),
                within_cylinder=elapsed + 7 <= 7 * len(bits),
            )
        )
    return dict(bits=bits, mode=mode, z0=zs[0], output0=remainders[0], rows=rows)


def v2(n):
    return (n & -n).bit_length() - 1


def depth_scan(blocks=12):
    best = (-1, None)
    for bits in product((0, 1), repeat=blocks):
        zs, _ = source(bits)
        z = 2 * zs[0] - zs[1]
        for t in range(7 * (blocks - 1)):
            d = v2(z)
            if d > best[0] and t + d <= 7 * (blocks - 1):
                best = (
                    d,
                    dict(
                        bits=list(bits),
                        source=zs[0],
                        remainder=2 * zs[0] - zs[1],
                        time=t,
                        output=z,
                        depth=d,
                    ),
                )
            z = step(z)
    return best[1]


def main():
    for Z, R1, wanted_word, want_b in (
        (47120, 89456, '1111000', Q(1, 3)),
        (58100, 110300, '1100101', Q(4, 3)),
    ):
        end, actual, odds, _ = word_data(Z, 7)
        require(
            actual == wanted_word and odds == 4, 'actual == wanted_word and odds == 4'
        )
        require(end == Q(R1, 3) + want_b, 'end == Q(R1, 3) + want_b')
    for Z, R1, mode, want_a, want_b in (
        (47120, 89456, 'odd', Q(1, 4), Q(1)),
        (58100, 110300, 'odd', Q(1, 2), Q(2)),
        (47120, 89456, 'zero', Q(2, 3), -Q(1, 3)),
        (58100, 110300, 'zero', Q(8, 27), Q(14, 27)),
    ):
        end, _, _, _ = next_clock(Z, mode)
        require(end == want_a * R1 + want_b, 'end == want_a * R1 + want_b')
    out = {
        'odd_clock': [
            clock_run(b) for b in ([0, 1] * 20, [1, 0] * 20, [0, 0, 1, 1] * 10)
        ],
        'zero_clock': [
            clock_run(b, 'zero') for b in ([0, 1] * 20, [1, 0] * 20, [0, 0, 1, 1] * 10)
        ],
        'depth_witness': depth_scan(),
    }
    return out
