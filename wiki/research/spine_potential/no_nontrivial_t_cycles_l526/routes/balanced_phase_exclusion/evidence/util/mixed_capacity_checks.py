"""Minimum-descent witnesses and literal mixed-precision composition."""

from fractions import Fraction
from math import comb

from util.unit_checks import _carry, _words


def mixed_capacity_checks() -> dict[str, bool]:
    witnesses = {
        3: ('1100', 2), 5: ('10', 4), 7: ('1110100', 5), 9: ('10', 7),
        11: ('11010', 10), 13: ('10', 10), 15: ('1111000', 10),
        17: ('10', 13), 19: ('1100', 11), 21: ('10', 16),
        23: ('11100', 20), 25: ('10', 19),
        27: ('11011111010110111011110100111011011111100111100010101000100', 23),
        29: ('10', 22),
        31: ('11111010110111011110100111011011111100111100010101000100', 23),
        33: ('10', 25),
    }
    floor_ok = set(witnesses) == set(range(3, 34, 2))
    for start, (bits, endpoint) in witnesses.items():
        n = start
        for char in bits:
            bit = int(char)
            floor_ok &= n % 2 == bit
            n = (3 * n + 1) // 2 if bit else n // 2
        floor_ok &= n == endpoint < start

    labels_ok = offsets_ok = endpoint_ok = True
    fair_digit_failure = False
    trivial_seen = False
    for length, weight in ((8, 4), (22, 13), (24, 14)):
        m, j = length // 2, weight // 2
        h, d = weight - j, 2**length - 3**weight
        specs = [(0, 0), (1, 0), (2, 0), (1, 1), (m, h)]
        moduli = [2**t * 3**s for t, s in specs]
        left, right = [], []
        for u in _words(m - 2, j - 1):
            p, su = (u << 1) | (1 << (m - 1)), _carry(u, m - 2)
            sp = _carry(p, m)
            fold, x = divmod(3**h * sp, d)
            labels = [((-pow(3, -j, 2**t) * sp - fold) % 2**t,
                       -fold % 3**s) for t, s in specs]
            offsets_ok &= sp == 6 * su + 2**(m - 1)
            root_address = (3**(h + 1) * su + 2**(m - 2) * 3**h) % d
            offsets_ok &= x == 2 * root_address % d
            left.append((p, sp, x, labels))
        for v in _words(m, h):
            sv = _carry(v, m)
            fold = (2**m * sv + d - 1) // d
            y = d * fold - 2**m * sv
            labels = [(fold % 2**t,
                       (fold - pow(2, -m, 3**s) * sv) % 3**s) for t, s in specs]
            offsets_ok &= y == 2 * ((-2**(m - 1) * sv) % d) % d
            right.append((v, y, labels))
        widths = [2**(length - 4)] + ([4096] if length == 24 else [])
        counts = {width: [0] * len(specs) for width in widths}
        closed = 0
        for p, sp, x, ll in left:
            for v, y, rr in right:
                word = p | (v << m)
                offsets_ok &= (x - y - _carry(word, length)) % d == 0
                closed += x == y
                for i, q in enumerate(moduli):
                    match = ll[i] == rr[i]
                    labels_ok &= match == ((x - y) % q == 0)
                    for width in widths:
                        counts[width][i] += match and x // width == y // width
        size, qstar = comb(m - 2, j - 1) * comb(m, h), moduli[-1]
        endpoint_ok &= len(left) * len(right) == size
        endpoint_ok &= qstar**2 >= 2**length * 3**weight
        for width in widths:
            endpoint_ok &= counts[width][0] <= size and counts[width][-1] >= closed
            if qstar >= width:
                endpoint_ok &= counts[width][-1] == closed
        endpoint_ok &= 5 * (widths[0] - 1) < d
        if length == 24:
            fair_digit_failure = counts[4096] == [61, 29, 19, 11, 0]
            fair_digit_failure &= 2 * counts[4096][2] > counts[4096][1]
            fair_digit_failure &= 3 * counts[4096][3] > counts[4096][1]
        elif length == 8:
            trivial_seen = closed > 0

    # A genuine parameter cell where the simplified labels stop before an atom.
    length, weight = 2000, 1256
    qstar, width = 2**(length // 2) * 3**((weight + 1) // 2), 2**(length - 4)
    capacity_ok = 2**length - 3**weight >= 2**(length - 1)
    capacity_ok &= 106**weight > 2**length * 35**weight
    capacity_ok &= qstar < width and qstar**210 > 2**(209 * length)
    capacity_ok &= 106**5 < 2**8 * 35**5 and 5**125 * 3**75 > 2**408
    capacity_ok &= Fraction(1, 40) + Fraction(39, 40 * 210) == Fraction(83, 2800)
    capacity_ok &= Fraction(83, 2800) < Fraction(3, 100) < Fraction(1, 25)
    return {
        'all sixteen literal minimum-descent witnesses retain every branch parity': floor_ok,
        'mixed labels and doubled crossing addresses keep both folds and the offset': labels_ok and offsets_ok,
        'mixed endpoint charge holds with the original product and trivial closure': endpoint_ok and trivial_seen,
        'actual binary and ternary one-digit increments can both be positive': fair_digit_failure,
        'unresolved mixed precision fits the explicit conditional exponent budget': capacity_ok,
    }
