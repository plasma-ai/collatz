"""Exact universal projection-family covariance and numeral interfaces."""

from fractions import Fraction as Q
from pathlib import Path
import json

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
FEATURES = ["X_a", "X_c", "initial_ones_after_leading", "L", "trailing_ones", "all_ones", "O", "one"]


def step(n, multiplier=3, sign=1):
    return n // 2 if n % 2 == 0 else (multiplier * n + sign) // 2


def trailing(n):
    value = n + 1
    return (value & -value).bit_length() - 1


def features(n):
    if type(n) is not int or n < 1:
        raise ValueError("positive integer numeral required")
    bits = bin(n)[2:]
    prefix = 1
    xa = xc = 0
    for bit in bits[1:]:
        if bit == "1":
            length = prefix.bit_length() - 1
            tail = trailing(prefix)
            allones = int(prefix & (prefix + 1) == 0)
            xa += length - tail + 1 + 2 * allones
            xc += tail + 1 - 2 * allones
        prefix = 2 * prefix + int(bit)
    initial = len(bits.split("0")[0]) - 1
    return [xa, xc, initial, len(bits) - 1, trailing(n),
            int(n & (n + 1) == 0), n.bit_count() - 1, 1]


def covariance(checker, path):
    data = json.loads(path.read_text())
    starts = data["starts"]
    weights = [Q(x) for x in data["weights"]]
    valid = (data["features"] == FEATURES and len(starts) == len(weights) == 28
             and len(set(starts)) == 28 and all(type(n) is int and n >= 3 for n in starts)
             and all(w > 0 for w in weights))
    checker.check("positive native covariance inputs", valid)
    if not valid:
        raise ValueError("invalid covariance witness")
    moment = [[Q(0) for _ in range(8)] for _ in range(8)]
    length = Q(0)
    for n, weight in zip(starts, weights):
        target = step(n)
        a, b = features(n), features(target)
        length += weight * (target.bit_length() - n.bit_length())
        for i in range(8):
            for j in range(8):
                moment[i][j] += weight * (b[i] * b[j] - a[i] * a[j])
    expected = [[int(i == j and i < 2) for j in range(8)] for i in range(8)]
    checker.check("all 64 rational covariance entries", moment == expected)
    checker.check("zero native length balance", length == 0)
    checker.check("recorded target and length labels",
                  data["target"] == "diag(1,1,0,0,0,0,0,0)" and data["length_balance"] == 0)


def state_bridge(checker):
    good = True
    for a, eta in ((Q(-2), Q(1)), (Q(0), Q(3)), (Q(1, 2), Q(1)),
                   (Q(1, 3), Q(-2)), (Q(1), Q(5))):
        for sx, p, u in ((Q(0), Q(0), Q(0)), (Q(2, 3), Q(-3, 2), Q(5, 4))):
            for n in range(1, 257):
                x, y, z = sx, 2 * a + eta, 2 - 2 * a - eta
                for bit in bin(n)[3:]:
                    if bit == "1":
                        x, y, z = x + y + u, y + 1, z
                    else:
                        x, y, z = x + p, a * (y + z) + 1, (1 - a) * (y + z)
                xa, xc, initial, length, tail, allones, ones, _ = features(n)
                yy = a * (length - tail + 1 + 2 * allones) + eta * allones + tail + 1 - 2 * allones
                xx = sx + p * (length - ones) + u * ones + a * xa + xc + eta * initial
                good = good and (x, y, z) == (xx, yy, length + 2 - yy)
    checker.check("universal features against independent affine iteration", good)


def counts_and_pump(checker):
    counts_ok = True
    for j in range(2, 41):
        for m, expected in (((4 ** j - 1) // 3, (2 - j, j)),
                            (4 * (4 ** j - 1) // 3, (j + 1, -j))):
            before, after = features(m), features(3 * m + 2)
            delta_ones = after[6] - before[6]
            delta_zeros = after[3] - after[6] - before[3] + before[6]
            counts_ok = counts_ok and (delta_ones, delta_zeros) == expected
            counts_ok = counts_ok and before[4] == after[4] and before[5] == after[5] == 0
    checker.check("both unbounded scalar count families with actual leading digits", counts_ok)
    native_ok = remaining_ok = True
    for b in range(22, 124, 2):
        n = (5 << b) + 3774
        target = (1215 << (b - 6)) + 14336
        nxt = (5 << (b + 2)) + 3774
        value = n
        for _ in range(6):
            value = step(value)
        native_ok = native_ok and value == target
        remaining_ok = remaining_ok and features(target)[2:] == features(nxt)[2:] == [0, b + 4, 0, 0, 10, 1]
    checker.check("actual six-step matched-prefix pump", native_ok)
    checker.check("all surviving features agree along the pump", remaining_ok)


def projection_checks(checker):
    def mm(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    trace_ok = True
    for vector, row in (([1, 2, 3], [1, 0, 0]), ([2, -1, 1], [0, 1, 0]),
                        ([1, 0, 2], [1, 2, 1]), ([0, 1, -1], [0, 1, -1])):
        product = sum(a * b for a, b in zip(vector, row))
        ell = [Q(x, product) for x in row]
        a = [[Q(int(i == j)) - vector[i] * ell[j] for j in range(3)] for i in range(3)]
        trace_ok = trace_ok and mm(a, a) == a
        for t in range(7):
            jt = [[Q(1), Q(t), Q(0)], [Q(0), Q(1), Q(0)], [Q(0), Q(0), Q(1)]]
            m = mm(a, jt)
            tr = sum(m[i][i] for i in range(3))
            square = mm(m, m)
            second = (tr * tr - sum(square[i][i] for i in range(3))) / 2
            trace_ok = trace_ok and tr == 2 + t * a[1][0] and second == 1 + t * a[1][0]
    checker.check("rank-two projection characteristic coefficients", trace_ok)
    controls_ok = True
    for multiplier, sign, cycle in ((3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])):
        controls_ok = controls_ok and [step(n, multiplier, sign) for n in cycle] == cycle[1:] + cycle[:1]
    checker.check("bounded control cycles retain constant weak values", controls_ok)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--certificate", type=Path, default=HERE / "assets" / "certificate.json")
    args = parser.parse_args()
    checker = Checker(quiet=True)
    try:
        covariance(checker, args.certificate)
        state_bridge(checker)
        counts_and_pump(checker)
        projection_checks(checker)
    except (OSError, ArithmeticError, ValueError, TypeError, IndexError, KeyError) as err:
        checker.check("execution", False, str(err))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
