"""Exact finite stress tests for the focused L5330 reading.

Standard library only. Run with PYTHONPATH unset and python -I -S.
The finite tests support the report's attacks, not its universal proof.
All obligations use explicit exceptions and remain active under python -O.
"""

import argparse
import sys
from fractions import Fraction as Q
from pathlib import Path


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def isolated():
    checkout = Path.cwd().resolve()
    for item in sys.path:
        require(bool(item), "empty import path")
        location = Path(item).resolve()
        require(
            location != checkout
            and checkout not in location.parents
            and ".worktrees" not in location.parts,
            "checkout present in sys.path",
        )
    require(sys.flags.isolated and sys.flags.no_site, "use python -I -S")


def matrix(rows):
    return tuple(tuple(Q(x) for x in row) for row in rows)


def eye(d):
    return matrix([[int(i == j) for j in range(d)] for i in range(d)])


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(r, s)) for r, s in zip(a, b))


def scale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def mul(a, b):
    columns = tuple(zip(*b))
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in columns) for row in a)


def power(a, n):
    result = eye(len(a))
    while n:
        if n & 1:
            result = mul(result, a)
        a = mul(a, a)
        n //= 2
    return result


def mv(a, x):
    return tuple(sum(u * v for u, v in zip(row, x)) for row in a)


def outer(x, y):
    return matrix([[u * v for v in y] for u in x])


def tensor(a, b):
    return matrix([[x * y for x in row_a for y in row_b] for row_a in a for row_b in b])


def rank(a):
    rows = [list(row) for row in a]
    lead = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(lead, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[lead], rows[pivot] = rows[pivot], rows[lead]
        divisor = rows[lead][column]
        rows[lead] = [x / divisor for x in rows[lead]]
        for i in range(len(rows)):
            if i != lead:
                factor = rows[i][column]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[lead])]
        lead += 1
        if lead == len(rows):
            break
    return lead


def join(a, b):
    return tuple(r + s for r, s in zip(a, b))


def invariant(image, operator):
    return rank(join(image, mul(operator, image))) == rank(image)


def irreducible(a):
    d = len(a)
    for start in range(d):
        reached = {start}
        for _ in range(d):
            reached |= {j for i in tuple(reached) for j in range(d) if a[i][j] > 0}
        if len(reached) != d:
            return False
    return True


def carries(f, t, b):
    b0, b1, b2 = b
    return (
        mul(b0, f) == mul(f, b0),
        mul(b0, t) == mul(f, b1),
        mul(b1, f) == mul(f, b2),
        mul(b1, t) == mul(t, b0),
        mul(b2, f) == mul(t, b1),
        mul(b2, t) == mul(t, b2),
    )


def binary_products(f, t, maximum):
    products = {1: eye(len(f))}
    for n in range(2, maximum + 1):
        products[n] = mul(products[n // 2], t if n % 2 else f)
    return products


def permutation(q, multiplier, shift=0):
    return matrix([[int(i == (multiplier * j + shift) % q) for j in range(q)] for i in range(q)])


def order_two(q):
    if q == 1:
        return 1
    residue, exponent = 2 % q, 1
    while residue != 1:
        residue = 2 * residue % q
        exponent += 1
    return exponent


def phase_case(q, mutate=False):
    u = permutation(q, 1, 1)
    f = scale(2, permutation(q, pow(2, -1, q)))
    b0 = permutation(q, pow(3, -1, q))
    t = mul(f, u)
    b = tuple(mul(b0, power(u, c)) for c in range(3))
    if mutate:
        t = f
    require(all(carries(f, t, b)), "phase tuple: a carry equality failed")
    require(irreducible(add(f, t)), "phase tuple is jointly reducible")
    require(not irreducible(f), "phase stress case must have reducible F")
    require(power(u, q) == eye(q) and u != eye(q), "missing nontrivial phase")
    require(mul(u, f) == mul(f, power(u, 2)), "binary conjugacy")
    require(mul(u, b0) == mul(b0, power(u, 3)), "ternary conjugacy")
    vector = tuple(Q(i + 1) for i in range(q))
    products = binary_products(f, t, 255)
    for n, product in products.items():
        length = n.bit_length() - 1
        canonical = mul(power(f, length), power(u, n - 2**length))
        require(product == canonical, "canonical normal form")
        phase = (pow(pow(2, length, q), -1, q) * n - 1) % q
        reordered = mul(power(u, phase), power(f, length))
        require(product == reordered, "reordered finite phase")
        # alpha=e_0 has all but one coordinate zero.
        require(mv(product, vector)[0] > 0, "unobservable phase value")
    require(mv(products[3], vector)[0] != mv(f, vector)[0], "phase-dropping negative control")
    return len(products)


def nilpotent_profile():
    f = matrix([[Q(3, 2), Q(1, 2)], [Q(1, 2), Q(3, 2)]])
    nmat = matrix([[Q(1, 8), Q(1, 8)], [-Q(1, 8), -Q(1, 8)]])
    u = add(eye(2), nmat)
    t = mul(f, u)
    b0 = matrix([[2, 1], [1, 2]])
    b = tuple(mul(b0, power(u, c)) for c in range(3))
    require(all(carries(f, t, b)), "nilpotent tuple carries")
    require(power(nmat, 2) == scale(0, eye(2)), "N is not square-zero")
    vector = (Q(2), Q(1))
    projector = scale(Q(1, 2), matrix([[1, 1], [1, 1]]))
    products = binary_products(f, t, 511)
    for integer, product in products.items():
        length = integer.bit_length() - 1
        x = Q(integer, 2**length)
        exponential = add(eye(2), scale(x - 1, nmat))
        require(product == mul(exponential, power(f, length)), "nonconstant polynomial word profile")
        limit_value = mv(mul(exponential, projector), vector)[0]
        actual = mv(product, vector)[0] / 2**length
        require(actual - limit_value == Q(1, 2 ** (length + 1)), "exact profile remainder")
    return len(products)


def hidden_peripheral():
    f = matrix([[2, 1], [0, 2]])
    t = matrix([[0, 2], [2, 0]])
    c = matrix([[0, Q(1, 2)], [0, 0]])
    one = (Q(1), Q(1))
    require(irreducible(add(f, t)) and not irreducible(f), "hidden-mode graph hypotheses")
    require(mv(c, one)[1] == 0, "alpha=e_1 must miss C u")
    require(mv(mul(t, c), one)[1] == 1, "fixed prefix must expose C u")
    for length in range(1, 33):
        normalized = scale(Q(1, length * 2**length), power(f, length))
        require(normalized == add(c, scale(Q(1, length), eye(2))), "Jordan L normalization")
        # The total length of prefix 1 followed by L zeros is L+1.
        observed = mv(mul(t, power(f, length)), one)[1]
        require(Q(observed, (length + 1) * 2 ** (length + 1)) == Q(length + 2, 2 * (length + 1)), "prefix length shift")
    # Removing joint irreducibility really can hide the leading mode forever.
    diagonal = matrix([[2, 0], [0, 4]])
    invisible = matrix([[0, 0], [0, 1]])
    require(not irreducible(add(diagonal, diagonal)), "reducible negative control")
    for product in binary_products(diagonal, diagonal, 31).values():
        require(mv(mul(product, invisible), one)[0] == 0, "hidden mode should remain hidden")


def stable_images():
    one = (Q(1), Q(1), Q(1))
    p = scale(Q(1, 3), outer(one, one))
    nmat = scale(Q(1, 12), outer((1, -1, 0), (1, 1, -2)))
    require(power(nmat, 2) == scale(0, eye(3)), "nilpotent image fixture")
    for digit_invertible in (True, False):
        if digit_invertible:
            f = t = add(scale(2, eye(3)), p)
            b = (add(p, nmat),) * 3
            generator = b[0]
        else:
            f = t = add(scale(2, p), nmat)
            b = (eye(3),) * 3
            generator = f
        operators = (f, t, *b)
        require(all(carries(f, t, b)), "stable-image exact carries")
        require(irreducible(add(f, t)), "stable-image irreducibility")
        require(all(x >= 0 for a in operators for row in a for x in row), "nonnegative stable fixture")
        image_ranks = []
        for k in range(1, 4):
            image = power(generator, k)
            image_ranks.append(rank(image))
            require(all(invariant(image, a) for a in operators), "one of five invariances fails")
            require(all(x > 0 for x in mv(image, one)), "positive image vector missing")
            if k >= 2:
                require(all(rank(mul(a, image)) == rank(image) for a in operators), "stable restriction is singular")
        require(image_ranks == [2, 1, 1], "fixture must test repeated restriction")


def moving_image_boundary():
    u, x, v = (Q(3, 4), Q(5, 4)), (Q(5, 4), Q(3, 4)), (Q(1, 2), Q(1, 2))
    fr, tr = scale(2, outer(u, v)), scale(2, outer(x, v))
    br = (outer(u, v), eye(2), outer(x, v))
    fa = matrix([[Q(3, 2), Q(1, 2)], [Q(1, 2), Q(3, 2)]])
    ta = matrix([[Q(13, 8), Q(5, 8)], [Q(3, 8), Q(11, 8)]])
    ba = (
        matrix([[2, 1], [1, 2]]),
        matrix([[Q(17, 8), Q(9, 8)], [Q(7, 8), Q(15, 8)]]),
        matrix([[Q(9, 4), Q(5, 4)], [Q(3, 4), Q(7, 4)]]),
    )
    f, t = tensor(fr, fa), tensor(tr, ta)
    b = tuple(tensor(first, second) for first, second in zip(br, ba))
    require(all(carries(f, t, b)), "boundary carries")
    require([rank(a) for a in (f, t, *b)] == [2, 2, 2, 4, 2], "boundary ranks")
    require(rank(join(f, t)) == 4, "digit images do not have zero intersection")
    require(all(value > 0 for a in (f, t) for row in a for value in row), "boundary positive digits")
    require(min(sum(row) for a in (f, t) for row in a) == Q(21, 8), "boundary row-growth minimum")
    require(all(v1 <= v2 for r1, r2 in zip(b[2], t) for v1, v2 in zip(r1, r2)), "boundary B2 <= T")
    require(any(a > c for a, c in zip(power(f, 2)[0], b[1][0])), "initial B1 must fail for alpha=e_0")
    require(all(sum(col) == 4 for a in (f, t) for col in zip(*a)), "common left eigenrow")


def odd_step(n, a, c):
    return (a * n + c) // 2 if n % 2 else n // 2


def crt_prefixes():
    count = 0
    for a, c, moduli in ((3, 1, (1, 5, 7)), (3, -1, (1, 5, 7)), (5, 1, (1, 3, 7, 9))):
        for q in moduli:
            p = order_two(q)
            for k in range(1, 9):
                two_k = 2**k
                affine_sum = sum(a ** (k - 1 - i) * 2**i for i in range(k))
                odd_class = (-c * affine_sum * pow(a**k, -1, two_k)) % two_k
                if a == 3:
                    require(odd_class == (-c) % two_k, "three-map odd congruence")
                for j in range(p):
                    length = k + 16 + ((j - k - 16) % p)
                    for r in range(q):
                        adjustment = ((r - odd_class) * pow(two_k, -1, q)) % q if q > 1 else 0
                        residue, modulus = odd_class + two_k * adjustment, two_k * q
                        for x in (Q(4, 3), Q(3, 2), Q(7, 4)):
                            target = x * 2**length
                            quotient = (target - residue) / modulus
                            offset = -(-quotient.numerator // quotient.denominator)
                            n = residue + modulus * offset
                            require(n.bit_length() - 1 == length and length % p == j, "binary phase realization")
                            require(n % q == r and n % two_k == odd_class, "CRT realization")
                            require(0 <= n - target < modulus, "mantissa mesh bound")
                            endpoint, new_r = n, r
                            for _ in range(k):
                                require(endpoint >= 2 and endpoint % 2 == 1, "not an allowed finite odd step")
                                endpoint = odd_step(endpoint, a, c)
                                new_r = ((a * new_r + c) * pow(2, -1, q)) % q if q > 1 else 0
                            require(two_k * endpoint == a**k * n + c * affine_sum, "finite affine endpoint")
                            require(endpoint % q == new_r, "endpoint residue phase")
                            count += 1
    require(count == 3984, "CRT coverage")
    for a, c, cycle in ((3, 1, (1, 2)), (3, -1, (5, 7, 10)), (5, 1, (1, 3, 8, 4, 2))):
        require(tuple(odd_step(n, a, c) for n in cycle) == cycle[1:] + cycle[:1], "bounded cycle control")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mutate-phase", action="store_true", help="deliberately corrupt the order-five tuple; must fail")
    options = parser.parse_args()
    isolated()
    phase_words = phase_case(5, options.mutate_phase) + phase_case(7)
    polynomial_words = nilpotent_profile()
    hidden_peripheral()
    stable_images()
    moving_image_boundary()
    prefixes = crt_prefixes()
    print(f"PASS: {phase_words} phase words; {polynomial_words} polynomial words; {prefixes} CRT/prefix cases")
    print("PASS: hidden peripheral mode, repeated stable images, no-core boundary, bounded cycle controls")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
