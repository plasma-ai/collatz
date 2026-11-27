"""Exact dyadic polynomial and word arithmetic for the retained finite tests."""

from functools import lru_cache
from itertools import combinations, product
from math import gcd

from flint import fmpq, fmpq_poly

from tools import Checker

checker = Checker(quiet=True)
X = fmpq_poly([0, 1])


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def oddpart(value):
    value = abs(int(value))
    while value and value % 2 == 0:
        value //= 2
    return value


def dyadic(poly):
    return all(oddpart(c.q) == 1 for c in poly)


def modulus(k):
    return X**k - 2


def norm(poly, mod):
    require(dyadic(poly), 'norm input is dyadic')
    value = mod.resultant(poly)
    require(oddpart(value.q) == 1, 'determinant has dyadic denominator')
    return value


def odd_norm(poly, k):
    return oddpart(norm(poly, modulus(k)).p)


def data(word, multiplier=3, offset=1):
    rho, power = 0, 1
    for exponent in word:
        require(exponent >= 1, 'positive word exponent')
        rho = multiplier * rho + offset * power
        power <<= exponent
    return rho, power - multiplier ** len(word)


def original_p(word):
    k = len(word)
    coefficients = [0] * k
    prefix = 0
    for j, exponent in enumerate(word):
        coefficients[k - 1 - j] = 2**prefix
        prefix += exponent
    return fmpq_poly(coefficients)


def word_f(word):
    k, a = len(word), sum(word)
    require(gcd(k, a) == 1, 'coprime alpha coordinates')
    coefficients = [fmpq(0)] * k
    prefix = 0
    for j, exponent in enumerate(word):
        q, r = divmod(k * prefix - a * j, k)
        coefficients[r] += fmpq(2) ** q
        prefix += exponent
    return fmpq_poly(coefficients)


def p_in_alpha(word):
    k, a = len(word), sum(word)
    mod = modulus(k)
    value = fmpq_poly([])
    z = X**a % mod
    for c in reversed(list(original_p(word))):
        value = (value * z + c) % mod
    return value


def raised_word(k, a, places):
    prefixes = [a * j // k for j in range(k + 1)]
    for j in places:
        if not 1 <= j < k:
            raise ValueError('prefix outside 1,...,K-1')
        prefixes[j] += 1
    word = [v - u for u, v in zip(prefixes, prefixes[1:])]
    return word if min(word) >= 1 else None


def run_words(k, a):
    for start in range(1, k):
        for length in range(1, k - start + 1):
            word = raised_word(k, a, range(start, start + length))
            if word is not None:
                yield start, length, word


def coordinates(word):
    rho, delta = data(word)
    nums = [rho]
    for e in word[:-1]:
        nxt = 3 * nums[-1] + delta
        require(nxt % (1 << e) == 0, 'rotation numerator integral')
        nums.append(nxt >> e)
    require(3 * nums[-1] + delta == nums[0] << word[-1], 'rotation closes')
    result = {f'x{j}': n for j, n in enumerate(nums)}
    k = len(word)
    for start in range(k):
        if word[(start - 1) % k] == 1:
            continue
        block_length = 1
        while word[(start + block_length - 1) % k] == 1:
            block_length += 1
            require(block_length <= k, 'block terminates')
        value = nums[start] + delta
        require(value % (1 << block_length) == 0, 'block numerator integral')
        result[f'a{start}:{block_length}'] = value >> block_length
    require(all(n % 2 for n in result.values()), 'all extended numerators odd')
    return delta, result


def check_residual(record):
    delta, coords = coordinates(record['word'])
    terms = record['residual']
    names = [name for name, _ in terms]
    require(len(names) == len(set(names)) == 3, 'three distinct coordinates')
    require(all(s in (-1, 1) for _, s in terms), 'signed unit coefficients')
    numerator = sum(s * coords[name] for name, s in terms)
    require(numerator == record['residual_numerator'], 'saved exact residual')
    require(numerator % 2 and 0 < abs(numerator) < delta, 'strict signed certificate')


@lru_cache(maxsize=None)
def divisors(k, trinomial_bound=0):
    candidates = []
    for a in range(1, k):
        for sign in (-1, 1):
            candidates.append(X**a + sign)
    for a, b in combinations(range(1, trinomial_bound), 2):
        for sa, sb in product((-1, 1), repeat=2):
            candidates.append(1 + sa * X**a + sb * X**b)
    mod = modulus(k)
    result = []
    for pi in candidates:
        n = odd_norm(pi, k)
        if n <= 1:
            continue
        divisor, inverse, _ = pi.xgcd(mod)
        require(divisor.degree() == 0, 'candidate regular in the field')
        result.append((pi, n, (inverse / divisor[0]) % mod))
    return result


def strip(poly, k, delta, candidates, *, first=False, limit=40):
    mod = modulus(k)
    current = odd_norm(poly, k)
    for _ in range(limit):
        if current < abs(delta) and not first:
            break
        best = None
        for _, n, inverse in candidates:
            if current % n or gcd(n, abs(delta)) != 1:
                continue
            quotient = poly * inverse % mod
            if dyadic(quotient) and (best is None or n > best[0]):
                best = n, quotient
                if first:
                    break
        if best is None:
            break
        n, poly = best
        current //= n
    require(odd_norm(poly, k) == current, 'stripped norm recomputed')
    return current


def best_strip(poly, k, delta, candidates):
    """Exhaust every product of the finite divisors by strict norm descent."""
    mod = modulus(k)
    initial = odd_norm(poly, k)
    require(initial > 0, 'division search starts with regular element')
    possible = [
        (n, inv) for _, n, inv in candidates if initial % n == 0 and gcd(n, delta) == 1
    ]
    cache = {}

    def visit(value, current):
        key = tuple(str(value[j]) for j in range(k))
        if key in cache:
            return cache[key]
        best = current
        for n, inverse in possible:
            if current % n:
                continue
            quotient = value * inverse % mod
            if dyadic(quotient):
                best = min(best, visit(quotient, current // n))
        cache[key] = best
        return best

    return visit(poly, initial)
