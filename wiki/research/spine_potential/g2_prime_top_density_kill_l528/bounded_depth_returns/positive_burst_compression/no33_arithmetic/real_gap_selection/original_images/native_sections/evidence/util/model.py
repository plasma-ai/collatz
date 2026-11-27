"""Exact complete profile model; finite checks use no floating-point decisions."""

from fractions import Fraction
from math import gcd, inf, prod

from flint import fmpq_mat, fmpz_mat


def require(condition, message):
    if not condition:
        raise ValueError(message)


def word(n, label):
    bits = [0] * (9 * n + 2)
    if label.startswith('mask'):
        mask = int(label[4:])
        for j in range(3 * n - 1):
            bits[6 * n + 1 + j] = (mask >> j) & 1
    elif label == 'ones':
        bits[6 * n + 1:9 * n] = [1] * (3 * n - 1)
    elif label in ('left', 'right', 'near_right'):
        pos = {'left': 6 * n + 1, 'right': 9 * n - 1, 'near_right': 9 * n - 2}[label]
        bits[pos] = 1
    elif label == 'struct':
        bits[6 * n + 1:9 * n] = map(int, '0' * (n - 2) + '1' * (2 * n - 1) + '01')
    elif label == 'expensive':
        require(n == 10, 'the expensive fixture has n=10')
        bits[61:90] = map(int, '11000001000111111111111110011')
    elif label == 'TM':
        bits = [j.bit_count() % 2 for j in range(9 * n + 2)]
    else:
        require(label == 'zero', 'unknown word label')
    return list(bits)


def cumulative(n, bits):
    require(n >= 2 and len(bits) >= 9 * n, 'insufficient complete prefix')
    require(all(bit in (0, 1) for bit in bits), 'nonbinary prefix')
    result = [0]
    for bit in bits:
        result.append(result[-1] + bit)
    return result


def profiles(n):
    lower = [n * n - k * k // 4 for k in range(2 * n + 1)]
    upper = [(4 * n * n + 4 * n * k - 3 * k * k) // 4 for k in range(2 * n + 1)]
    return lower, upper


def row(n, bits, i, base=3):
    sums = cumulative(n, bits)
    lower, upper = profiles(n)
    phi = [(i - k) * (i - k - 1) // 2 + sums[8 * n + i - k] - sums[8 * n]
           for k in range(2 * n + 1)]
    lo = min(lower[k] + phi[k] for k in range(2 * n + 1))
    hi = max(upper[k] + phi[k] for k in range(2 * n + 1))
    return [8 ** (lower[k] + phi[k] - lo) * (base * base) ** (hi - upper[k] - phi[k])
            for k in range(2 * n + 1)]


def matrix(n, bits, base=3):
    return fmpz_mat([row(n, bits, i, base) for i in range(1, n + 1)])


def subcolumns(mat, cols):
    return fmpz_mat([[mat[i, k] for k in cols] for i in range(mat.nrows())])


def index(mat):
    hermite = mat.transpose().hnf()
    active = [[hermite[i, j] for j in range(hermite.ncols())]
              for i in range(hermite.nrows()) if any(hermite[i, j] for j in range(hermite.ncols()))]
    require(len(active) == mat.nrows(), 'full column image must have full row rank')
    return abs(int(fmpz_mat(active).det()))


def kernel(mat):
    hermite, transform = mat.transpose().hnf(transform=True)
    return fmpz_mat([[transform[i, j] for j in range(mat.ncols())]
                     for i in range(hermite.nrows()) if not any(hermite[i, j] for j in range(hermite.ncols()))])


def endpoint(n, bits, base=3):
    mat = matrix(n, bits, base)
    full = index(mat)
    deleted = index(subcolumns(mat, range(1, 2 * n + 1)))
    require(deleted % full == 0, 'endpoint index quotient is integral')
    return deleted // full


def valuation(value, prime):
    value = int(value)
    if not value:
        return inf
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def delta(n, bits, vec, base=3):
    terms = [a * v for a, v in zip(row(n, bits, 0, base), vec)]
    require(any(terms), 'cancellation depth needs a nonzero row')
    total = sum(terms)
    return inf if not total else valuation(total, base) - min(valuation(t, base) for t in terms)


def norm(n, vec, base=3):
    lower, upper = profiles(n)
    return max(Fraction(abs(vec[k]), (base * base) ** (upper[k] - lower[k])) for k in range(2 * n + 1))


def tail(n, vec, base=3):
    lower, upper = profiles(n)
    q, z = Fraction(8, base * base), Fraction(128, base ** 5)
    return sum(Fraction(abs(vec[k]), (base * base) ** (upper[k] - lower[k]))
               * q ** (8 * n * k - k * k // 4) * z ** k for k in range(1, 2 * n + 1))


def originals(n, bits, vec, base=3):
    sums = cumulative(n, bits)
    lower, upper = profiles(n)
    q, z = Fraction(8, base * base), Fraction(128, base ** 5)
    partial, total = [], Fraction(0)
    for j in range(8 * n + 1):
        total += q ** (j * (j - 1) // 2 + sums[j]) * z ** j
        partial.append(total)
    terms = [Fraction(8 ** lower[k] * vec[k], (base * base) ** upper[k])
             * (q ** (8 * n) * z) ** k for k in range(2 * n + 1)]
    factor = base ** (68 * n * n + 46 * n)
    first = sum(terms[k] * partial[8 * n - k] for k in range(2 * n + 1)) * factor
    second = sum(terms) * factor
    require(first.denominator == second.denominator == 1, 'full original denominator not cleared')
    return first.numerator, second.numerator


def in_kernel(n, bits, vec, base=3):
    require(len(vec) == 2 * n + 1, 'wrong row length')
    require(matrix(n, bits, base) * fmpz_mat([[v] for v in vec]) == fmpz_mat(n, 1),
            'row misses an imposed equation')


def price(n, vec, base=3, pin=129):
    bound = 5 * (1 + pin) * norm(n, vec, base) * base ** (68 * n * n + 46 * n)
    bound *= Fraction(8, base * base) ** (n * n)
    precision = 120 * n * n + 75 * n + 7 + 3 * n * (n - 1) // 2
    return bound, 2 ** precision


def exponents(n, bits):
    sums = cumulative(n, bits)
    return [[(k - 2 * a - 1) ** 2 // 4 + sums[9 * n - 3 * a] - sums[9 * n - a - k]
             for k in range(2 * n + 1)] for a in range(n + 1)]


def restore(n, bits, polynomials, base=3, weighted=True):
    lower, upper = profiles(n)
    weights = [upper[k] - lower[k] for k in range(2 * n + 1)]
    degree = max(len(p) - 1 - (weights[k] if weighted else 0)
                 for k, p in enumerate(polynomials) if p)
    vec = []
    for k, pol in enumerate(polynomials):
        value = Fraction(0)
        for coeff in reversed(pol):
            value = value * Fraction(base * base, 8) + coeff
        value *= Fraction(8) ** (degree + weights[k])
        require(value.denominator == 1, 'polynomial clearing missed a denominator')
        vec.append(value.numerator)
    common = gcd(*vec)
    require(common > 0, 'zero polynomial evaluation')
    primitive = [v // common for v in vec]
    in_kernel(n, bits, primitive, base)
    mass = max(sum(map(abs, p)) for p in polynomials)
    require(norm(n, vec, base) <= mass * Fraction(base * base) ** degree, 'weighted price inequality')
    return primitive, degree, mass


def matching_columns(n, bits):
    groups = {}
    for k in range(1, 2 * n + 1):
        groups.setdefault(tuple(bits[8 * n + 1 - k:9 * n - k]), []).append(k)
    return max(groups.values(), key=len)


def repeated_section(n, bits, base=3):
    cols = matching_columns(n, bits)
    require(len(cols) >= n, 'repeated-window hypothesis fails')
    cols = cols[:n]
    mat = matrix(n, bits, base)
    block = fmpq_mat(subcolumns(mat, cols))
    solution = block.solve(fmpq_mat([[-mat[i, 0]] for i in range(n)]))
    m = n * (n - 1) // 2
    product = prod((base * base) ** j - 8 ** j for j in range(1, 2 * n + 1))
    head = 8 ** (m + n) * (base * base) ** (m + 3 * n) * product
    vec = [0] * (2 * n + 1)
    vec[0] = head
    for j, col in enumerate(cols):
        value = solution[j, 0] * head
        require(value.denominator == 1, 'complete repeated-window denominator')
        vec[col] = int(value)
    in_kernel(n, bits, vec, base)
    # Check every inverse column, including all nonnative multiplicities.
    inverse = block.inv()
    for i in range(n):
        for j in range(n):
            den = int(inverse[i, j].denominator)
            for prime in (2, base):
                while den % prime == 0:
                    den //= prime
            require(product % den == 0, 'nonnative inverse denominator')
    return vec
