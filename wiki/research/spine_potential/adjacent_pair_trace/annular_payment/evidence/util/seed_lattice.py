"""Exact diagnostics for a proposed fixed-seed congruence payment.

The infinite statements are proved in seed_arithmetic.md. These tests check the
prefix convention, the dependent adjacent endpoint constraint, and a short
polynomial that vanishes at the actual positive seed. No rate is tested.
"""

from fractions import Fraction
import math


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def prefix(n, h, offset=1):
    x, a, b = n, 0, 0
    for t in range(h):
        if x % 2:
            b = 3 * b + offset * 2**t
            a += 1
            x = (3 * x + offset) // 2
        else:
            x //= 2
    require(2**h * x == 3**a * n + b, "prefix identity")
    return x, a, b


def evaluate(coefficients, n):
    return sum(c * n**j for j, c in enumerate(coefficients))


def certificates():
    records = []
    for n in (1, 2, 7, 18, 27, 54, 97):
        for h in (1, 4, 12, 40, 80):
            x, a, b = prefix(n, h)
            y, k, c = prefix(n + 1, h)
            modulus = 2**h
            root_x = -b * pow(3**a, -1, modulus) % modulus
            root_y = -(3**k + c) * pow(3**k, -1, modulus) % modulus
            require(root_x == root_y == n % modulus, "same adjacent seed root")
            require((3**k * b - 3**a * (3**k + c)) % modulus == 0,
                    "adjacent determinant is already divisible")
            for degree in (1, 2, 5):
                # Kernel-of-evaluation basis: modulus and x^j-r^j.
                basis = [[modulus] + [0] * degree]
                for j in range(1, degree + 1):
                    row = [-pow(root_x, j)] + [0] * degree
                    row[j] = 1
                    basis.append(row)
                require(all(evaluate(row, root_x) % modulus == 0 for row in basis),
                        "polynomial lattice basis")
                require(evaluate([-n, 1] + [0] * (degree - 1), n) == 0,
                        "short exact-root polynomial")
                # The triangular displayed basis has determinant modulus,
                # irrespective of degree. It is not a product over endpoints.
            records.append({"seed": n, "horizon": h, "root": root_x,
                            "endpoint_x": x, "endpoint_y": y,
                            "lattice_index": modulus})

    # An explicit high-precision positive integer root survives arbitrary rank.
    n, h, degree = 7, 80, 4
    bound = 100
    height_factor = sum(n**j for j in range(degree + 1))
    require(bound * height_factor < 2**h, "strict evaluation size threshold")
    short_kernel = []
    for j in range(degree):
        coefficients = [0] * (degree + 1)
        coefficients[j], coefficients[j + 1] = -n, 1
        require(evaluate(coefficients, n) == 0, "rank-four root sublattice")
        short_kernel.append(coefficients)

    product_checks = 0
    product_indices = {}
    q = 2**h
    for power in (1, 2, 3):
        determinant = 1
        for j in range(degree + 1):
            scale = q**max(power - j, 0)
            coefficients = [scale * math.comb(j, ell) * (-n)**(j - ell)
                            for ell in range(j + 1)]
            determinant *= scale
            for lift in (-2, -1, 0, 1, 2):
                require(evaluate(coefficients, n + q * lift) % q**power == 0,
                        "power ideal divisibility on the entire residue cell")
                product_checks += 1
        require(determinant == q**(power * (power + 1) // 2),
                "power ideal triangular determinant")
        product_indices[str(power)] = str(determinant)

    # Same-prefix checks can be made on a rational lattice. Clearing a fixed
    # denominator must not be mistaken for selecting normalized integer input.
    rational_checks = []
    for numerator in (2, 7, 19):
        x, a, b = prefix(numerator, 20, offset=5)
        value = Fraction(numerator, 5)
        normalized_endpoint = Fraction(x, 5)
        require(2**20 * normalized_endpoint == 3**a * value + Fraction(b, 5),
                "normalized rational prefix")
        rational_checks.append(str(value))

    return {"prefix_checks": len(records), "degree_checks": 105,
                      "same_root_example": {"seed": n, "horizon": h,
                                            "degree": degree, "bound": bound,
                                            "short_root_basis": short_kernel,
                                            "height_factor": height_factor},
                      "rational_controls": rational_checks,
                      "product_lift_checks": product_checks,
                      "power_ideal_indices": product_indices,
                      "last_prefix": records[-1]}
