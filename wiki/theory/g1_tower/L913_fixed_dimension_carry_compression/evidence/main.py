#!/usr/bin/env python3
"""Exact finite checks of L913's carry compression; no infinite-orbit census.

Run from the repository root with uv run --no-sync python <this path>.
Default and --quick use the same bounded domain and take about a second:
729 depth lists in {2,3,5}^6, their two least positive lifts, four fixed
longer schedules, and the retained positive seeds 111 and the staircase.
Arithmetic is integer or Fraction arithmetic. The script checks actual
shortcut-map prefixes against independently constructed compressed equations,
exact valuations/content, nondegeneracy, and scope mutations. It does not
verify Evertse's theorem, find its exceptional set, or prove a demand law.
No output files or cached verdicts are used.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd, prod
import sys

from tools.core.harness import Checker, evidence_parser


def valuation(n, p):
    n = abs(n)
    if n == 0:
        raise ValueError("zero valuation argument")
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def prime_to_six(n):
    n = abs(n)
    return n // (2 ** valuation(n, 2) * 3 ** valuation(n, 3))


def shortcut(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def shape(depths):
    k = len(depths) - 1
    total_d = sum(depths[:-1])
    a = [0]
    for d in depths[1:]:
        a.append(a[-1] + d + 1)
    removed = 0
    terms = []
    for i in range(k):
        removed += depths[i]
        terms.append(2 ** a[i] * 3 ** (total_d - removed))
    return total_d, a, terms


def realize(depths, lift=0):
    """Positive integer prefix; the final bank is required odd as well."""
    total_d, a, terms = shape(depths)
    modulus = 2 ** (a[-1] + 1)
    m0 = (2 ** a[-1] - sum(terms)) * pow(3, -total_d, modulus) % modulus
    m0 += lift * modulus
    if m0 == 0:
        raise ValueError("odd initial residue expected")
    seed = 2 ** depths[0] * m0 - 1
    x, banks = seed, []
    for i, expected_d in enumerate(depths):
        actual_d = valuation(x + 1, 2)
        if actual_d != expected_d:
            raise RuntimeError(("wrong actual depth", depths, i, actual_d))
        banks.append((x + 1) >> actual_d)
        if i + 1 < len(depths):
            for _ in range(actual_d):
                if not x & 1:
                    raise RuntimeError("run ended early")
                x = shortcut(x)
            if x & 1 or valuation(x, 2) != 1:
                raise RuntimeError("gap not one")
            x = shortcut(x)
    return seed, banks


def compressed(depths, banks, h):
    total_d, a, terms = shape(depths)
    k = len(depths) - 1
    if not 1 <= h < k:
        raise ValueError("need a nonempty bulk and at least one final monomial")
    suffix_d = sum(depths[k - h:k])
    bulk = sum(terms[:k - h])
    coordinates = [2 ** a[-1] * banks[-1], -3 ** total_d * banks[0], -bulk]
    coordinates += [-t for t in terms[k - h:]]
    return total_d, suffix_d, bulk, coordinates


def check_prefix(depths, banks, h):
    total_d, suffix_d, bulk, z = compressed(depths, banks, h)
    exponent = total_d - depths[0] - suffix_d
    b = bulk // 3 ** suffix_d
    height = max(map(abs, z))
    content = prod(map(prime_to_six, z))
    # Direct subset test is separate from the one-positive-term proof.
    no_subsum = all(sum(z[i] for i in range(len(z)) if mask >> i & 1) != 0
                    for mask in range(1, (1 << len(z)) - 1))
    facts = {
        "equation": sum(z) == 0,
        "coordinate_count": len(z) == h + 3,
        "primitive": gcd(*z) == 1,
        "nondegenerate": no_subsum,
        "bulk_valuations": valuation(bulk, 2) == 0 and valuation(bulk, 3) == suffix_d,
        "bulk_part": gcd(b, 6) == 1 and prime_to_six(bulk) == b,
        "bulk_bounds": 3 ** exponent <= b < 9 * 3 ** exponent,
        "content_bound": content < 9 * banks[0] * banks[-1] * 3 ** exponent,
        "height_bound": height >= banks[0] * 3 ** total_d,
    }
    _, _, terms = shape(depths)
    facts["bounded_error"] = Fraction(sum(terms), 3 ** total_d * banks[0]) < Fraction(9, 3 ** depths[0] * banks[0]) <= 1
    return facts, b, exponent


def check_partition(depths, banks, cuts):
    total_d, a, terms = shape(depths)
    groups = [sum(terms[left:right]) for left, right in zip(cuts, cuts[1:])]
    z = [2 ** a[-1] * banks[-1], -3 ** total_d * banks[0]] + [-g for g in groups]
    divisor = gcd(*z)
    stripped = [prime_to_six(g) for g in groups]
    exponents = [sum(depths[left + 1:right]) for left, right in zip(cuts, cuts[1:])]
    remaining_depth = total_d - sum(depths[left] for left in cuts[:-1])
    content = prod(map(prime_to_six, z))
    endpoints = prime_to_six(banks[0]) * banks[-1]
    normalized = [value // divisor for value in z]
    facts = {
        "partition_group_bounds": all(3 ** e <= b < 9 * 3 ** e
                                      for b, e in zip(stripped, exponents)),
        "partition_divisor": gcd(divisor, 6) == 1 and prime_to_six(banks[0]) % divisor == 0,
        "partition_content": (endpoints * 3 ** remaining_depth <= content
                              < 9 ** len(groups) * endpoints * 3 ** remaining_depth),
        "partition_normalization": (sum(normalized) == 0 and gcd(*normalized) == 1
                                    and content == divisor ** len(z) * prod(map(prime_to_six, normalized))),
    }
    return facts, divisor


def main():
    parser = evidence_parser(__doc__.splitlines()[0])
    parser.parse_args()
    checker = Checker()
    aggregate = {}
    first_bad = None
    count = 0
    wrong_one = False
    wrong_precision = False
    lists = list(product((2, 3, 5), repeat=6))
    staircase = [3]
    for _ in range(8):
        staircase.append((3 ** staircase[-1] - 1).bit_length())
    geometric = [4]
    for _ in range(10):
        geometric.append((3 * geometric[-1] + 1) // 2)
    lists += [tuple([2] * 14), tuple(range(2, 19)), tuple(staircase), tuple(geometric)]
    for depths in lists:
        for lift in (0, 1):
            _, banks = realize(depths, lift)
            k = len(depths) - 1
            for cuts in ([0, k], [0, 1, k], [0, k // 2, k], list(range(k + 1))):
                facts, _ = check_partition(depths, banks, cuts)
                for name, passed in facts.items():
                    aggregate[name] = aggregate.get(name, True) and passed
                    if not passed and first_bad is None:
                        first_bad = (depths, lift, cuts, name)
            for h in (1, 2):
                facts, b, exponent = check_prefix(depths, banks, h)
                for name, passed in facts.items():
                    aggregate[name] = aggregate.get(name, True) and passed
                    if not passed and first_bad is None:
                        first_bad = (depths, lift, h, name)
                wrong_one |= b >= 3 ** exponent and b != 3 ** exponent
                _, suffix_d, bulk, _ = compressed(depths, banks, h)
                wrong_precision |= bulk % 3 ** (suffix_d + 1) != 0
                count += 1
    checker.check("finite domain: 733 prescribed depth lists, two lifts and two fixed tails",
                  count == 733 * 4, str(count))
    for name, passed in aggregate.items():
        checker.check(name, passed, str(first_bad))
    checker.check("mutation: replacing the geometric-series factor 9 by 1 fails", wrong_one)
    checker.check("mutation: an extra factor of 3 cannot be stripped from the bulk", wrong_precision)
    partition_seed, partition_banks = realize([2, 2, 2], lift=1)
    partition_facts, divisor = check_partition([2, 2, 2], partition_banks, [0, 2])
    checker.check("partition normalization is necessary: seed 1019 gives gcd 17",
                  partition_seed == 1019 and divisor == 17 and all(partition_facts.values()))

    # A genuine finite admissible tuple, so the product-height test is not empty.
    depths, banks = [4, 2, 6], [7, 71, 5]
    # Recompute the banks from the actual orbit of 111, not from the bridge.
    x, actual = 111, []
    for i, d in enumerate(depths):
        actual.append((x + 1) >> valuation(x + 1, 2))
        if i < 2:
            for _ in range(d + 1):
                x = shortcut(x)
    checker.check("seed 111: exact gap-one banks", actual == banks, str(actual))
    facts, _, _ = check_prefix(depths, actual, 1)
    checker.check("seed 111: compressed equation and all finite content obligations", all(facts.values()))
    total_d, suffix_d, _, z = compressed(depths, actual, 1)
    content, height = prod(map(prime_to_six, z)), max(map(abs, z))
    checker.check("seed 111: eta=1/80 margin and source condition (12) both hold",
                  actual[-1] ** 80 <= 3 ** (80 * suffix_d - total_d)
                  and content ** 80 < (9 * actual[0]) ** 80 * height ** 79)
    checker.check("scope mutation: seed 111 does not have the final pd source required by clause (d)",
                  3 * depths[-1] > 5 * depths[-2] + 2)

    seed, staircase_banks = realize(staircase)
    expected_seed = 843393050505139948110705631655527276322471540324082955203111147248413205183188461869233908154316855146894093671
    checker.check("near-critical finite completion retains the recorded positive seed", seed == expected_seed)
    checker.check("near-critical completion: shrinking banks need not give canonical landings",
                  all(staircase_banks[i + 1] > 3 ** staircase[i]
                      and staircase_banks[i + 1] < staircase_banks[i]
                      for i in range(len(staircase) - 1)))
    # Every prefix is realized, even for geometrically growing depths; (e)
    # concerns one fixed seed on an infinite tail, not these changing seeds.
    prefixes = [realize(geometric[:length])[0] for length in (4, 6, 8, 10)]
    checker.check("nonvacuity: finite geometric prefixes have positive integer realizers",
                  all(n > 0 for n in prefixes))

    # Exact rational enclosure, using 19/12 < alpha < 8/5, of the escape
    # statistic. This tests that the new asymptotic criterion does not fire.
    for h in (1, 2, 8):
        k = 1000
        total_d = k * (k + 3) // 2
        suffix_d = h * (2 * k - h + 3) // 2
        upper = Fraction(k + 2 + k, total_d) + Fraction(8 * suffix_d, 5 * total_d)
        checker.check(f"escape: h={h} statistic is below 1/10 at k=1000",
                      upper < Fraction(1, 10), str(upper))
    checker.check("geometric-depth corollary: rho=3/2 admits h=1 with a strict margin",
                  Fraction(3, 2) ** 2 > Fraction(8, 5))
    checker.check("constant certificate for clause (d)", 3 ** 12 > 2 ** 19 and 3 ** 5 < 2 ** 8)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
