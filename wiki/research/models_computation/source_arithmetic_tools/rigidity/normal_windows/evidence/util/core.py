"""Exact words, saturated kernels and norms for the normal-window evidence."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import fmpz_mat, fmpz_poly

BASE = Path(__file__).resolve().parents[1]
SHARED = BASE.parents[1] / 'useful_rows/evidence/util/common.py'
SPEC = spec_from_file_location('normal_window_shared', SHARED)
COMMON = module_from_spec(SPEC)
SPEC.loader.exec_module(COMMON)
require = COMMON.require
realized = COMMON.realized
full_pair = COMMON.full_pair
content_and_cycles = COMMON.content_and_cycles
NATIVE = ((9, 8, (1, 5, 2)), (243, 128, (115, 251, 36)),
          (2187, 2048, (139, 2363, 128)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def rows(matrix):
    return [[int(matrix[i, j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows())]


def kernel(columns):
    """Integral row kernel via unimodular HNF on [columns | identity]."""
    n, k = len(columns), len(columns[0])
    matrix = fmpz_mat([list(row)+[int(i == j) for j in range(n)]
                       for i, row in enumerate(columns)])
    h = matrix.hnf()
    result = [[int(h[i, k+j]) for j in range(n)] for i in range(n)
              if not any(h[i, j] for j in range(k))]
    result = [row for row in result if any(row)]
    return fmpz_mat(result).lll() if result else fmpz_mat(0, n)


def hankel(word, n, k, shift=0):
    return [[word[shift+r+i] for i in range(k)] for r in range(n)]


def basis(word, n, k, shift=0):
    result = rows(kernel(hankel(word, n, k, shift)))
    require(len(result) == n-k, 'normal full kernel dimension')
    for row in result:
        require(all(dot(row, word[shift+i:shift+i+n]) == 0 for i in range(k)),
                'exact digit contacts')
    return result


def rank2(packed_rows):
    pivots = {}
    for value in packed_rows:
        while value:
            pivot = value.bit_length()-1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def mod2rank(matrix):
    return rank2([sum((x % 2) << i for i, x in enumerate(row)) for row in matrix])


def det_odd(word, n, shift=0):
    return mod2rank(hankel(word, n, n, shift)) == n


def next_normal(word, wanted, shift=0):
    n = wanted
    while shift+2*n-1 <= len(word):
        if det_odd(word, n, shift):
            return n
        n += 1
    raise ValueError('no tested normal order before the retained endpoint')


def word(family, length):
    if family == 'quadratic':
        z = [1, 1]
    elif family == 'positive_quartic':
        z = [1, 1, 1, 1]
    elif family == 'signed_quartic':
        z = [100, 0, 0, 0]
    elif family == 'q2':
        z = [1]
    else:
        raise ValueError(family)
    digits = []
    for n in range(length):
        digit = z[n+1] % 2 if family == 'quadratic' else z[n] % 2
        digits.append(digit)
        if family == 'quadratic':
            numerator = 2*z[n]+z[n+1]+digit
        elif family == 'positive_quartic':
            numerator = 2*z[n+1]+z[n]+digit
        elif family == 'signed_quartic':
            numerator = 2*z[n+3]-z[n]+digit
        else:
            numerator = 3*z[n]+digit
        require(numerator % 2 == 0, 'fixed integer-state recurrence')
        z.append(numerator//2)
    return digits, z


def norm(family, state):
    if family == 'quadratic':
        a, b = state
        return 2*b*b-a*b-2*a*a
    if family == 'positive_quartic':
        beta = fmpz_poly([-2, 0, 0, 2, 1])
        value = fmpz_poly([2*state[1], 2*state[2], 2*state[3], state[0]])
        divisor = 8
    elif family == 'signed_quartic':
        beta = fmpz_poly([2, -2, 0, 0, 1])
        value = fmpz_poly([2*state[3], -state[0], -state[1], -state[2]])
        divisor = 2
    else:
        raise ValueError(family)
    raw = int(beta.resultant(value))
    require(raw % divisor == 0, 'integer normalized algebraic norm')
    return raw//divisor


def valuation(value):
    value = Fraction(value)
    if not value:
        return float('inf')
    a, b = abs(value.numerator), value.denominator
    return (a & -a).bit_length()-(b & -b).bit_length()


def finish():
    return COMMON.checker.finish()
