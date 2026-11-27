"""Recompute the finite arithmetic behind L1401 and the correction calibrations.

Full check only; exact integers and fractions, a few seconds, under 1 GiB.
The return and double-prefix certificates support the written reductions.
Other bounded samples do not prove their all-parameter identities or limits.
No external inputs, conjectural premises, output files, or bare assertions.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x: int, multiplier: int = 3, offset: int = 1) -> int:
    return (multiplier * x + offset) // 2 if x & 1 else x // 2


def valuation(x: int) -> int:
    if x == 0:
        raise ValueError('A valuation at zero is not a finite datum.')
    x = abs(x)
    return (x & -x).bit_length() - 1


def a(x: int) -> int:
    return valuation(x + 1)


def energy(x: int, y: int, d: int) -> int:
    r = a(x) - a(y)
    return (d + r) ** 2 + r**2


def pair_rows(n: int, horizon: int):
    x, y, d = n, n + 1, 0
    yield x, y, d, energy(x, y, d)
    for _ in range(horizon):
        d += (x & 1) - (y & 1)
        x, y = step(x), step(y)
        yield x, y, d, energy(x, y, d)


def return_certificate(check: Checker) -> None:
    word = '0111111111001101101000'
    other = '1111111111011000000011'
    base, image = 1817598, 2072698
    p, q, intercept = 3**14, 2**22, 10623730
    check.check('return expands and mu<7/6', q < p and 6 * p < 7 * q)
    check.check('negative rational fixed point',
                Fraction(intercept, q - p) == Fraction(-2124746, 117733))
    for endpoint, bits, target in ((base, word, image), (base + 1, other, image + 1)):
        x, numerator, constant, denominator = endpoint, 1, 0, 1
        check.check(f'word length {endpoint}', len(bits) == 22 and bits.count('1') == 14)
        for t, bit in enumerate(bits):
            odd = int(bit)
            check.check(f'actual return parity {endpoint},{t}', x & 1 == odd)
            if odd:
                numerator *= 3
                constant = 3 * constant + denominator
            denominator *= 2
            x = step(x)
        check.check(f'return image {endpoint}', x == target)
        check.check(f'word affine coefficients {endpoint}',
                    numerator == p and denominator == q
                    and q * target == p * endpoint + constant)
        expected = intercept if endpoint == base else intercept + q - p
        check.check(f'word intercept {endpoint}', constant == expected)
    for high in (0, 1, 2, 17, 1 << 100):
        n = base + high * q
        rows = list(pair_rows(n, 22))
        check.check(f'lifted adjacent return {high}',
                    rows[-1][:3] == (image + high * p, image + high * p + 1, 0))
    for k in (30, 60, 120):
        rows = list(pair_rows((1 << k) + base, 22))
        check.check(f'Q at expanding return {k}', rows[0][3] == 200 and rows[-1][3] == 8)


def discount_signs(check: Checker) -> None:
    certificates = (
        (1817598, 2072698, 104, 0, -41, -3019),
        (1817599, 2072699, 150, -8, -54, -6317),
    )
    for n, image, tau, max_double, final_single, final_double in certificates:
        x, states, values = n, [], []
        for _ in range(tau + 23):
            states.append(x)
            values.append(a(x))
            x = step(x)
        check.check(f'sign witness return {n}', states[22] == image)
        check.check(f'exact first cycle entry {n}',
                    states[tau] == 2 and all(x not in (1, 2) for x in states[:tau]))
        check.check(f'even shift on final cycle {n}', values[tau + 22] == values[tau])
        single = double = 0
        doubles = []
        for t in range(tau):
            single += values[t + 22] - values[t]
            double += single
            doubles.append(double)
        check.check(f'every double-prefix sign {n}',
                    len(doubles) == tau and all(v <= 0 for v in doubles)
                    and any(v < 0 for v in doubles))
        check.check(f'certificate table {n}',
                    max(doubles) == max_double and single == final_single < 0
                    and double == final_double < 0)
    final_upper = Fraction(0)
    for n, expected in (
        (2072698, (0, 1, 0, 0, 3, 2, 1, 0, 0, 0, 0, 1)),
        (2072699, (2, 1, 0, 2, 1, 0, 1, 0, 0, 2, 1, 0)),
    ):
        x, values = n, []
        for _ in range(12):
            values.append(a(x))
            x = step(x)
        check.check(f'twelve-term list {n}', tuple(values) == expected)
        partial = sum(Fraction(v, 1 << t) for t, v in enumerate(values))
        height = (n + 1).bit_length()
        tail = Fraction(2 * (height + 12) + 2, 1 << 12)
        check.check(f'rational tail {n}', height == 21 and tail == Fraction(17, 1024))
        final_upper += partial + tail
    initial_lower = Fraction(0)
    for n in (1817598, 1817599):
        x = n
        for t in range(12):
            initial_lower += Fraction(a(x), 1 << t)
            x = step(x)
    check.check('half-discount strict decrease certificate',
                final_upper - initial_lower == Fraction(-45819, 2048) < -22)


def shadows_and_blocks(check: Checker) -> None:
    for k in (4, 5, 8, 12, 30, 60, 120, 300):
        rows = list(pair_rows((1 << k) - 5, k))
        check.check(f'shadow initial costs {k}',
                    [r[3] for r in rows[:3]] == [8, 5, (k - 4) ** 2 + (k - 2) ** 2])
        check.check(f'shadow counts through horizon {k}',
                    all(rows[t][2] == 2 - t // 3 for t in range(2, k + 1)))
    for j in (0, 1, 2, 4, 6):
        length = 1 << j
        for k in (j + 6, j + 18, j + 60):
            left = (1 << k) - 5 * length
            ds = [list(pair_rows(n, k))[-1][2] for n in range(left, left + length)]
            check.check(f'positive interval telescope {j},{k}',
                        left > 0 and len(ds) == length and sum(ds) == 2 - (k - j) // 3)
            check.check(f'interval quadratic lower bound {j},{k}',
                        length * sum(d * d for d in ds) >= sum(ds) ** 2)
    for k in (5, 12, 60, 120):
        rows = list(pair_rows(8 * ((1 << k) - 1), 3))
        check.check(f'fixed-length residual block debt {k}',
                    rows[0][3] == 2 and rows[1][3] == 1 and rows[3][2] == -2
                    and rows[3][3] == (k - 3) ** 2 + (k - 1) ** 2)
    for j in range(1, 61):
        rows = list(pair_rows((1 << (j + 1)) - 2, j + 1))
        check.check(f'common-odd calibration {j}',
                    rows[0][3] == 2 * (j + 1) ** 2 and all(row[3] == 1 for row in rows[1:]))


def pole_depth(x: int) -> int | None:
    seen = set()
    for t in range(100):
        if x == -1:
            return t
        if x in seen:
            return None
        seen.add(x)
        x = step(x)
    raise ValueError('Uncertified negative anchor: finite limit exhausted.')


def inverse_returns(check: Checker) -> None:
    for z, depths in ((-5, (None, 2)), (-8, (3, None)), (-3, (3, 1))):
        check.check(f'negative anchor depths {z}', (pole_depth(z), pole_depth(z + 1)) == depths)
        for j in range(2, 9):
            modulus, c = 3**j, 1 - z
            for k in (20, 40, 80):
                b = c * pow(2, -k, modulus) % modulus or modulus
                numerator = (1 << k) * b - c
                check.check(f'integer lift divisibility {z},{j},{k}', numerator % modulus == 0)
                n = 1 + 4**j * (numerator // modulus)
                check.check(f'positive return start {z},{j},{k}', n > 0 and n % (4**j) == 1)
                x, y, d = n, n + 1, 0
                check.check(f'inverse return initial Q {z},{j},{k}', energy(x, y, d) == 2)
                for t in range(2 * j):
                    check.check(f'inverse return parities {z},{j},{k},{t}',
                                x & 1 == 1 - t % 2 and y & 1 == t % 2)
                    d += (x & 1) - (y & 1)
                    x, y = step(x), step(y)
                    if t % 2 == 1:
                        check.check(f'adjacent primitive return {z},{j},{k},{t}', d == 0 and y == x + 1)
                check.check(f'inverse return endpoints {z},{j},{k}',
                            x == (1 << k) * b + z and y == x + 1)


def annular_calibration(check: Checker) -> None:
    expected = {
        29: (Fraction(277, 16), Fraction(239, 16), Fraction(205, 16), Fraction(-75, 8)),
        30: (Fraction(29, 2), Fraction(153, 4), Fraction(53, 4), Fraction(27, 2)),
        33: (Fraction(313, 16), Fraction(709, 16), Fraction(231, 16), Fraction(147, 8)),
    }
    for n in (2, 16):
        states = [(x, x + 1, 0) for x in range(n, 2 * n)]
        q0 = sum(energy(x, y, d) for x, y, d in states)
        check.check(f'initial annular Q {n}', Fraction(q0, n) == 12 - Fraction(8, n))
        total_p = total_r = 0
        for h in range(34):
            e = sum(d * d for _, _, d in states)
            q = sum(energy(x, y, d) for x, y, d in states)
            check.check(f'annular drift identity {n},{h}', q == q0 + total_p + total_r)
            terminal = sum(2 * d * (a(x) - a(y)) + 2 * (a(x) - a(y)) ** 2
                           for x, y, d in states) - q0
            check.check(f'terminal covariance identity {n},{h}', total_r == e - total_p + terminal)
            if n == 2 and h <= 6:
                wanted = (8, 3, Fraction(3, 2), 1, Fraction(1, 2), 1, Fraction(1, 2))[h]
                check.check(f'N=2 corrected energy {h}', Fraction(q, n) == wanted)
            if n == 2 and h == 2:
                check.check('E_2(2)=5/2', Fraction(e, n) == Fraction(5, 2))
            if n == 16 and h in expected:
                actual = tuple(Fraction(v, n) for v in (e, q, total_p, total_r))
                check.check(f'N=16 exact row {h}', actual == expected[h])
            next_states = []
            for x, y, d in states:
                r, z = a(x) - a(y), (x & 1) - (y & 1)
                w = (0 if x & 1 else a(x // 2)) - (0 if y & 1 else a(y // 2))
                total_p += z**2
                total_r += 2 * (d + 2 * r) * w + 2 * w**2 - 2 * w * z - 2 * r * z
                next_states.append((step(x), step(y), d + z))
            states = next_states
    for n, h, wanted in ((30, 30, 205), (126, 32, 157)):
        rows = list(pair_rows(n, h))
        check.check(f'pointwise unit failure {n},{h}', rows[-1][3] == wanted > rows[0][3] + h)


def cycle_frequency(n: int, multiplier: int, offset: int) -> Fraction:
    seen, path, x = {}, [], n
    for _ in range(200):
        if x in seen:
            cycle = path[seen[x]:]
            return Fraction(sum(v & 1 for v in cycle), len(cycle))
        seen[x] = len(path)
        path.append(x)
        x = step(x, multiplier, offset)
    raise ValueError('Control trajectory did not close within its declared limit.')


def controls(check: Checker) -> None:
    for multiplier, offset, cycle in (
        (3, -1, (1,)), (3, -1, (5, 7, 10)),
        (5, 1, (1, 3, 8, 4, 2)), (5, 1, (13, 33, 83, 208, 104, 52, 26)),
    ):
        check.check(f'exact control cycle {cycle}',
                    all(step(x, multiplier, offset) == cycle[(i + 1) % len(cycle)]
                        for i, x in enumerate(cycle)))
    frequencies = [cycle_frequency(n, 3, -1) for n in range(4, 9)]
    check.check('3x-1 annular frequency coefficient',
                frequencies == [1, Fraction(2, 3), 1, Fraction(2, 3), 1]
                and sum((a - b) ** 2 for a, b in zip(frequencies, frequencies[1:])) / 4
                == Fraction(1, 9))
    gap = cycle_frequency(12, 5, 1) - cycle_frequency(13, 5, 1)
    check.check('5x+1 fixed-edge coefficient', gap == Fraction(-1, 35) and gap**2 / 8 == Fraction(1, 9800))
    for multiplier, offset, n, failure in ((3, -1, 4, 26), (5, 1, 8, 10)):
        states = [(x, x + 1, 0) for x in range(n, 2 * n)]
        initial = sum(energy(x, y, d) for x, y, d in states)
        first = None
        for h in range(failure + 1):
            q = sum(energy(x, y, d) for x, y, d in states)
            if q > initial + n * h and first is None:
                first = h
            states = [(step(x, multiplier, offset), step(y, multiplier, offset),
                       d + (x & 1) - (y & 1)) for x, y, d in states]
        check.check(f'control first unit failure {multiplier},{offset}', first == failure)


def main() -> int:
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    for function in (return_certificate, discount_signs, shadows_and_blocks,
                     inverse_returns, annular_calibration, controls):
        function(check)
        print('Completed:', function.__name__)
    print('Finite exact certificates only; asymptotic deductions require the written proofs.')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
