"""Full weighted kernels, native counterexamples and exact source prices.

All finite domains and seeds are declared on the owning evidence page.
No finite word is treated as an infinite positive orbit.
"""
import math
import random
from fractions import Fraction as F

from flint import fmpz_mat

from . import windows as w
from .held import actual

P, Q, R = 243, 128, 115
RHO = F(P, Q)


def emit(**row):
    w.emit(**row)


def matrix(word, t, n):
    return [[word[i + h] for i in range(n + 1)] for h in range(t)]


def good(word, m):
    determinant = int(fmpz_mat(matrix(word, m, m - 1)).det())
    w.need(determinant != 0, "nonzero full Hankel minor")
    return determinant


def native(word):
    ys = w.realize(word)
    original, remainder = divmod(36 * ys[0] - 251, R)
    w.need(not remainder and original > 0 and original % 2, "positive ordinary original")
    conductors, _ = actual(original, 2 * len(word))
    expected = [(k, 1) for bit in word for k in ((2, 3) if bit else (3, 2))]
    w.need(conductors == expected, "every complete native conductor and replay length")
    return ys, original


def weighted_basis(rows):
    basis = w.kernel(rows)
    n = len(rows[0]) - 1
    weights = [P**i * Q**(n - i) for i in range(n + 1)]
    embedded = fmpz_mat([[a * b for a, b in zip(row, weights)] for row in basis])
    reduced, transform = embedded.lll(transform=True)
    w.need(reduced == transform * embedded and abs(int(transform.det())) == 1,
           "unimodular reduction of the full weighted kernel")
    result = (transform * fmpz_mat(basis)).tolist()
    result = [[int(c) for c in row] for row in result]
    w.need(fmpz_mat(result).hnf() == fmpz_mat(basis).hnf(), "entire integer span retained")
    return result


def consumer(word, m, t, basis):
    """Check whole-span nonvanishing, certificates and all original coefficients."""
    n = 2 * m - t - 1
    good(word, m)
    rows = matrix(word, t, n)
    w.need(len(basis) == n + 1 - t and fmpz_mat(basis).rank() == n + 1 - t,
           "full rational spanning family")
    ys, original = native(word)
    carries = [Q**i * ys[i] - P**i * ys[0] for i in range(n + 1)]
    w.need(all(0 <= c < P**i for i, c in enumerate(carries)), "complete bounded carries")
    costs, values = [], []
    for row in basis:
        w.need(len(row) == n + 1, "full relation width")
        w.need(all(sum(a * b for a, b in zip(row, r)) == 0 for r in rows),
               "every digit constraint")
        cost = sum((abs(c) * RHO**i for i, c in enumerate(row)), F(0))
        value = sum(c * ys[i] for i, c in enumerate(row))
        w.need(value % Q**t == 0 and abs(value) < (ys[0] + 1) * cost,
               "integral divisibility and strict real envelope")
        a = sum(c * P**i * Q**(n - i) for i, c in enumerate(row))
        b = sum(c * carries[i] * Q**(n - i) for i, c in enumerate(row))
        ga, gb = R * a, 251 * a + 36 * b
        w.need(a * ys[0] + b == Q**n * value and
               ga * original + gb == 36 * Q**n * value,
               "full pullback to the unchanged original")
        w.need((ga * original + gb) % (4 * Q**(n + t)) == 0 and
               abs(ga) + abs(gb) <= 402 * Q**n * cost,
               "full original certificate and coefficient price")
        costs.append(cost)
        values.append(value)
    bound = max(costs)
    w.need(any(values), "whole kernel cannot be source-zero")
    w.need((ys[0] + 1) * bound > Q**t, "finite source-height consumer")
    return bound, original


def basis_examples():
    rng = random.Random(8188)
    records = []
    for m in (8, 16, 32, 48, 64):
        first = [rng.randrange(2) for _ in range(2 * m)]
        period = [rng.randrange(2) for _ in range(m // 2 + 1)]
        defect = [period[i % len(period)] for i in range(2 * m)]
        defect[m - 1] ^= 1
        for name, word in (("random", first), ("period_with_defect", defect)):
            t, n = 2 * m // 3, 2 * m - 2 * m // 3 - 1
            basis = weighted_basis(matrix(word, t, n))
            bound, original = consumer(word, m, t, basis)
            records.append({"m": m, "family": name, "cost": str(bound),
                            "original_bits": original.bit_length()})
    w.need(len(records) == 10, "all ten full-basis examples")
    emit(part="weighted_examples", rows=records)


def column_index(rows):
    rank = len(rows)
    image = [r for r in fmpz_mat(rows).transpose().hnf().tolist() if any(r)]
    w.need(len(image) == rank, "full column-image rank")
    return abs(int(fmpz_mat(image).det()))


def index_witness():
    m, t, n = 96, 64, 127
    word = [0] * 6 + [1]
    while len(word) < 2 * m - 1:
        word.append((word[-7] + word[-6]) % 2)
    word[-1] ^= 1
    determinant = good(word, m)
    w.need(determinant == 10592609178465023788972894651662937077172724812533058240512,
           "literal good order-96 determinant")
    rows = matrix(word, t, n)
    before, after = column_index([r[:-1] for r in rows]), column_index(rows)
    w.need(before == 2**94 and after == 2**91, "both exact column-image indices")
    basis = weighted_basis(rows)
    w.need(math.gcd(*(row[-1] for row in basis)) == 8 and any(r[-1] for r in rows),
           "sharp last-coordinate ideal and nonzero last column")
    bound, original = consumer(word, m, t, basis)
    w.need(bound > 8 * RHO**n and original.bit_length() == 1339,
           "strict exact cost inequality on the native witness")
    emit(part="coordinate_ideal", m=m, t=t, n=n, prefix_index=str(before),
         image_index=str(after), coordinate_ideal=8, native_bursts=2 * len(word))


def shift_witness():
    word, m = [0, 0, 1, 1, 0, 1, 0], 4
    w.need(good(word, m) == 3, "small good minor")
    p, q = [-2, 1, -1, 1, 0], [1, -1, 0, 0, 1]
    top = matrix(word, 3, 4)
    w.need(fmpz_mat([p, q]).hnf() == fmpz_mat(w.kernel(top)).hnf(),
           "full terminal integer basis")
    shifts = [p + [0], [0] + p, q + [0], [0] + q]
    low = matrix(word, 2, 5)
    w.need(all(sum(a * b for a, b in zip(c, r)) == 0 for c in shifts for r in low),
           "all shifted equations")
    free = (0, 2, 3, 4)
    w.need([[r[i] for i in (1, 5)] for r in low] == [[0, 1], [1, 0]],
           "unimodular complementary pivot block")
    index = abs(int(fmpz_mat([[r[i] for i in free] for r in shifts]).det()))
    w.need(index == 3 and all(r[0] == 0 for r in low), "shift index and unit-vector membership")
    w.need([-shifts[0][i] - shifts[1][i] + shifts[2][i] for i in range(6)] == [3, 0, 0, 0, 0, 0],
           "threefold unit-vector representation")
    _, original = consumer(word, m, 2, shifts)
    w.need(original == 14257861169085607, "unchanged small native original")
    emit(part="shift_index", word="0011010", index=index, native_bursts=14)


def triangular_examples():
    rng = random.Random(8192)
    constant = F(59049, 11561)
    fib = [0, 1]
    for _ in range(260):
        fib.append(fib[-1] + fib[-2])
    records = []
    for m in (4, 8, 16, 32, 64, 128):
        for name in ("random", "fibonacci_extremal", "ones"):
            tail = ([rng.randrange(2) for _ in range(m - 1)] if name == "random" else
                    [int(i % 2 == 1) for i in range(1, m)] if name == "fibonacci_extremal" else
                    [1] * (m - 1))
            word = [0] * (m - 1) + [1] + tail
            w.need(abs(good(word, m)) == 1, "unit-antidiagonal full minor")
            t, n = 2 * m // 3, 2 * m - 2 * m // 3 - 1
            inverse = [1]
            for j in range(1, t):
                inverse.append(-sum(tail[k - 1] * inverse[j - k] for k in range(1, j + 1)))
                w.need(abs(inverse[-1]) <= fib[j], "reciprocal Fibonacci bound")
                if name == "fibonacci_extremal":
                    w.need(abs(inverse[-1]) == fib[j], "extremal reciprocal equality")
            free = list(range(m - t)) + list(range(m, n + 1))
            basis = []
            for j in free:
                row = [0] * (n + 1)
                row[j] = 1
                for h in range(t):
                    row[m - 1 - h] = -sum(inverse[k] * word[j + h - k] for k in range(h + 1))
                basis.append(row)
            w.need([[r[j] for j in free] for r in basis] ==
                   [[int(i == j) for j in range(len(free))] for i in range(len(free))],
                   "full integer free-coordinate parametrization")
            bound, _ = consumer(word, m, t, basis)
            w.need(bound <= constant * RHO**n, "exact universal triangular cost")
            records.append({"m": m, "family": name, "cost_ratio": str(bound / RHO**n)})
    w.need(len(records) == 18, "all eighteen triangular cases")
    emit(part="triangular", constant=str(constant), rows=records)


def selection_and_controls():
    word = [1, 0, 0, 1, 1, 1]
    _, original = native(word)
    w.need(original == 9470829204571, "literal native floor witness")
    V = (original + 1) // 4
    floor, remainder = divmod(2**42, V)
    w.need((V, floor, remainder) == (2367707301143, 1, 2030339209961), "floor image row")
    w.need((floor + 1) * V + remainder - V == 2**42 and
           floor + 1 + abs(remainder - V) == 337368091184 < floor + remainder,
           "same fiber, strictly smaller full coefficient height")
    det = int(fmpz_mat([[34 + 9 * word[1 + i + j] for j in range(3)] for i in range(3)]).det())
    w.need(det == -3483, "native odd-good increment minor")
    tested = 0
    for value in range(1, 80, 2):
        for beta in range(1, 11):
            target = 2**beta
            a, r = divmod(target, value)
            exact = min(a + r, a + 1 + value - r)
            brute = min(abs(s) + abs(target - s * value) for s in range(-3, target + 4))
            w.need(exact == brute, "exact fixed-fiber floor/ceiling formula")
            tested += 1
    w.need(tested == 400, "complete fixed-fiber test domain")
    x, orbit = 5, []
    for _ in range(3):
        orbit.append(x)
        x = (3 * x - 1) // 2 if x % 2 else x // 2
    w.need(x == 5 and orbit == [5, 7, 10], "actual signed cycle with multiplier 9/8")
    for b in (7, 14, 28, 56):
        y, z = 2176, 2176 + R * 2**b
        w.need(y % R == z % R == 106 and y % Q == z % Q == 0 and (z - y) % 2**b == 0,
               "same original coset, current guard and truncated state")
        w.need((P * z // Q - P * y // Q) % 2**b != 0, "next truncated states differ")
    for J in (1, 2, 3):
        modulus = Q**J
        inv = pow(P, -1, modulus)
        digits = [(-R * inv * pow(Q * inv, k, modulus)) % modulus for k in range(J)]
        residues = {sum(digits[k] for k in range(J) if bits >> k & 1) % modulus
                    for bits in range(2**J)}
        w.need(len(residues) == 2**J and not any(1 <= r <= 2**J for r in residues),
               "exact separated residues and small empty interval")
        for k in range(J):
            h = 2**(7 * (J - k) - 1)
            w.need(h * digits[k] % modulus == modulus // 2, "exact zero Fourier factor")
        if J <= 2:
            zeros = sum(any(h * d % modulus == modulus // 2 for d in digits) for h in range(modulus))
            w.need(zeros == (modulus - 1) // (Q - 1), "complete exact zero-frequency count")
    emit(part="selection_controls", fiber_cases=tested, native_bursts=12,
         low_bit_cases=4, fourier_orders=[1, 2, 3])


def run():
    basis_examples()
    index_witness()
    shift_witness()
    triangular_examples()
    selection_and_controls()
    return "full weighted kernels, native index witnesses and exact finite controls"
