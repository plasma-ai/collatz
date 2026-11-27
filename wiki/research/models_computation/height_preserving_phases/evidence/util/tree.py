"""Original-law diagnostics for height-preserving tree phase averaging.

All residue arithmetic and omitted probability masses are exact. Complex
values are floating diagnostics, not certified Fourier inequalities.
"""

import cmath
from fractions import Fraction
from itertools import product
import math


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


def offset(word, modulus):
    total, value = 0, 0
    for j, a in enumerate(word):
        total += a
        value += 3**j * pow(pow(2, total, modulus), -1, modulus)
    return value % modulus


def tree_words(word):
    if len(word) == 1:
        return [word]
    half = len(word) // 2
    result = []
    for left in tree_words(word[:half]):
        for right in tree_words(word[half:]):
            result.extend((left + right, right + left))
    return result


def positive_tree_partition(word, frequency, modulus):
    """Literal recursion and the positive orientation expansion.

    Return the complex tree average and every product of local kappa
    factors for the independent uniform choices at internal nodes.
    Repeated orientation outcomes are deliberately retained.
    """
    roots = [cmath.exp(-2j * math.pi * k / modulus) for k in range(modulus)]
    cache = {}

    def visit(block, eta):
        key = (block, eta)
        if key in cache:
            return cache[key]
        if len(block) == 1:
            answer = (roots[eta * offset(block, modulus) % modulus], [1.0])
            cache[key] = answer
            return answer
        half = len(block) // 2
        u, v = block[:half], block[half:]
        lu = 3**half * pow(pow(2, sum(u), modulus), -1, modulus) % modulus
        lv = 3**half * pow(pow(2, sum(v), modulus), -1, modulus) % modulus
        zu, pu = visit(u, eta)
        zv_shift, pv_shift = visit(v, eta * lu % modulus)
        zv, pv = visit(v, eta)
        zu_shift, pu_shift = visit(u, eta * lv % modulus)
        a, b = zu * zv_shift, zv * zu_shift
        z = (a + b) / 2
        denominator = 2 * (abs(a)**2 + abs(b)**2)
        kappa = abs(a + b)**2 / denominator if denominator else 1.0
        require(-1e-15 <= kappa <= 1 + 1e-14, "nonnegative node survival factor")
        products = [kappa * left * right for left in pu for right in pv_shift]
        products += [kappa * left * right for left in pv for right in pu_shift]
        require(abs(sum(products) / len(products) - abs(z)**2) < 2e-13,
                "positive orientation expansion")
        answer = (z, products)
        cache[key] = answer
        return answer

    z, products = visit(word, frequency % modulus)
    direct = sum(roots[frequency * offset(w, modulus) % modulus]
                 for w in tree_words(word)) / 2**(len(word) - 1)
    require(len(products) == 2**(len(word) - 1), "all orientation choices")
    require(abs(z - direct) < 2e-13, "recursive average versus literal permutation group")
    return {"word": word, "frequency": frequency, "modulus": modulus,
            "squared_modulus": abs(z)**2,
            "positive_partition": sum(products) / len(products),
            "orientation_count": len(products)}


def original_law_four(cutoff=32):
    modulus = 81
    frequencies = [k for k in range(1, modulus) if k % 3]
    roots = [cmath.exp(-2j * math.pi * k / modulus) for k in range(modulus)]
    stats = {xi: [0.0] * 5 for xi in frequencies}
    mass = Fraction(0)
    count = 0
    worst_identity_error = 0.0
    for total in range(4, cutoff + 1):
        weight_exact = Fraction(1, 2**total)
        weight = float(weight_exact)
        for word in compositions(total, 4):
            count += 1
            mass += weight_exact
            u, v = word[:2], word[2:]
            yu = [offset(u, modulus), offset(u[::-1], modulus)]
            yv = [offset(v, modulus), offset(v[::-1], modulus)]
            lu = 9 * pow(pow(2, sum(u), modulus), -1, modulus) % modulus
            lv = 9 * pow(pow(2, sum(v), modulus), -1, modulus) % modulus
            # Direct order averages for both orientations of the top node.
            phases_a = [(x + lu * y) % modulus for x in yu for y in yv]
            phases_b = [(y + lv * x) % modulus for y in yv for x in yu]
            require(offset(word, modulus) == phases_a[0], "affine concatenation")
            if total <= 8:
                require(sorted(offset(w, modulus) for w in tree_words(word))
                        == sorted(phases_a + phases_b), "literal tree group average")
            for xi in frequencies:
                a = sum(roots[xi * s % modulus] for s in phases_a) / 4
                b = sum(roots[xi * s % modulus] for s in phases_b) / 4
                z = (a + b) / 2
                loss = abs(a - b) ** 2 / 4
                baseline = (abs(a) ** 2 + abs(b) ** 2) / 2
                worst_identity_error = max(worst_identity_error,
                                           abs(abs(z) ** 2 - baseline + loss))
                row = stats[xi]
                row[0] += weight * abs(a)
                row[1] += weight * abs(z)
                row[2] += weight * baseline
                row[3] += weight * abs(z) ** 2
                row[4] += weight * loss
    tail = sum(Fraction(math.comb(cutoff, j), 2**cutoff) for j in range(4))
    require(mass + tail == 1, "exact original geometric mass plus tail")
    require(count == math.comb(cutoff, 4), "complete composition enumeration")
    require(worst_identity_error < 3e-14, "squared-modulus identity")
    require(all(abs(row[2] - row[3] - row[4]) < 2e-12 for row in stats.values()),
            "averaged squared-modulus identity")
    result = []
    for xi, row in stats.items():
        result.append(dict(zip(["xi", "pair_u", "tree_u", "baseline_v", "tree_v",
                                "interference_loss", "loss_fraction"],
                               [xi, *row, row[4] / row[2]])))
    return {"n": 4, "cutoff": cutoff, "tuples": count,
            "tail_exact": str(tail), "tail_decimal": float(tail),
            "max_pair": max(result, key=lambda row: row["pair_u"]),
            "max_tree": max(result, key=lambda row: row["tree_u"]),
            "min_loss_fraction": min(result, key=lambda row: row["loss_fraction"]),
            "max_identity_error": worst_identity_error, "rows": result}


def fixed_pair_resonance():
    result = []
    cutoff = 36
    tail = 1 - (1 - Fraction(1, 2**cutoff)) ** 2
    for k in (2, 4, 6, 8, 10, 12, 16, 20):
        modulus = 3**k
        xi = pow(2, k, modulus)
        value = 0.0
        for a, b in product(range(1, cutoff + 1), repeat=2):
            delta = (pow(pow(2, a, modulus), -1, modulus)
                     - pow(pow(2, b, modulus), -1, modulus)) % modulus
            angle = math.pi * ((xi * delta) % modulus) / modulus
            value += 2.0 ** (-a - b) * abs(math.cos(angle))
        lower_formula = 1 - 2.0 ** (1 - k) - math.pi**2 / 8 * (4 / 9)**k
        require(value + float(tail) + 1e-12 >= lower_formula, "resonance lower bound")
        result.append({"conductor_exponent": k, "frequency": xi,
                       "truncated_expectation": value, "tail": str(tail),
                       "analytic_lower_bound": lower_formula})
    return result


def certificates():
    four = original_law_four()
    result = {"original_law_four": four, "fixed_pair_resonance": fixed_pair_resonance(),
              "positive_partition_checks": [
                  positive_tree_partition(word, xi, 3**len(word))
                  for word in ((1, 1), (1, 2), (1, 2, 3, 2),
                               (1, 3, 2, 4, 1, 2, 3, 1), (2,) * 8)
                  for xi in (1, 2, 5, 16)],
              "scope": "Exact residues and probability tails; floating Fourier diagnostics."}
    return result
