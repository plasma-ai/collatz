"""Replay exact degree-four subsequence obstruction inputs, without a solver.

Checks positive rational covariance identities and the scalar contradiction,
plus finite counting and actual-numeral interfaces. The universal coefficient
argument is in the written proof. Default runtime is a few seconds.
"""

from fractions import Fraction
from itertools import combinations, product
import json
from math import comb
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
WORDS = [""] + ["".join(w) for k in range(1, 5) for w in product("01", repeat=k)]


def counts(n):
    """Count scattered words after the actual leading one, by prefix updates."""
    if type(n) is not int or n < 1:
        raise ValueError("a numeral must be a positive integer")
    values = dict.fromkeys(WORDS, 0)
    values[""] = 1
    for bit in bin(n)[3:]:
        # Descending word lengths keep all prefix values at the previous digit.
        for w in reversed(WORDS[1:]):
            if w[-1] == bit:
                values[w] += values[w[:-1]]
    return values


def ending_zero_basis(depth):
    return [""] + [w for w in WORDS if w.endswith("0") and len(w) <= depth]


def validate_certificate(checker, data):
    checker.check("covariance depths", set(data["vector"]) == {"2", "3"})
    for depth, expected_size in ((1, 2), (2, 8), (3, 29)):
        if depth == 1:
            record = dict(basis=ending_zero_basis(1), starts=[4, 5], weights=["1", "1/2"])
        else:
            record = data["vector"][str(depth)]
        basis = ending_zero_basis(depth)
        starts = record["starts"]
        weights = [Fraction(w) for w in record["weights"]]
        valid = (
            record["basis"] == basis
            and len(starts) == len(weights) == expected_size
            and len(set(starts)) == expected_size
            and all(type(n) is int and n > 0 for n in starts)
            and all(w > 0 for w in weights)
        )
        checker.check(f"depth {depth} input domain", valid)
        if not valid:
            raise ValueError("invalid covariance input")
        size = len(basis)
        matrix = [[Fraction(0) for _ in basis] for _ in basis]
        for n, weight in zip(starts, weights):
            a, b = counts(n), counts(3 * n + 2)
            for i, u in enumerate(basis):
                for j, v in enumerate(basis):
                    matrix[i][j] += weight * (b[u] * b[v] - a[u] * a[v])
        expected = [[int(i == j and len(basis[i]) == depth) for j in range(size)]
                    for i in range(size)]
        checker.check(f"depth {depth} full rational covariance", matrix == expected)
        if depth > 1:
            checker.check(f"depth {depth} recorded diagonal",
                          [Fraction(x) for x in record["diagonal"]] ==
                          [expected[i][i] for i in range(size)])

    record = data["scalar"]
    basis = ending_zero_basis(4)[1:]
    starts = record["starts"]
    weights = [Fraction(w) for w in record["weights"]]
    valid = (
        record["basis"] == basis
        and len(starts) == len(weights) == 16
        and len(set(starts)) == 16
        and all(type(n) is int and n > 0 for n in starts)
        and all(w > 0 for w in weights)
    )
    checker.check("scalar input domain", valid)
    if not valid:
        raise ValueError("invalid scalar input")
    moment = dict.fromkeys(basis, Fraction(0))
    rhs = Fraction(0)
    for n, weight in zip(starts, weights):
        a, b = counts(n), counts(3 * n + 2)
        for w in basis:
            moment[w] += weight * (b[w] - a[w])
        rhs += weight * (1 - b["1"] + a["1"])
    checker.check("all fifteen scalar feature balances", all(x == 0 for x in moment.values()))
    checker.check("strict scalar contradiction", rhs == -1)


def interfaces(checker):
    direct_ok = True
    for length in range(9):
        for bits in product("01", repeat=length):
            word = "".join(bits)
            expected = dict.fromkeys(WORDS, 0)
            for size in range(min(length, 4) + 1):
                for positions in combinations(range(length), size):
                    expected["".join(word[i] for i in positions)] += 1
            direct_ok = direct_ok and counts(int("1" + word, 2)) == expected
    checker.check("counts against explicit position subsets through length eight", direct_ok)

    split_ok = edge_ok = recurrence_ok = True
    for p in range(1, 65):
        before = counts(p)
        after_one = counts(2 * p + 1)
        for w in WORDS:
            expected = before[w] + (before[w[:-1]] if w.endswith("1") else 0)
            recurrence_ok = recurrence_ok and after_one[w] == expected
        for k in range(6):
            state = (p + 1) * (1 << k) - 1
            after = counts(state)
            for w in WORDS:
                expected = sum(comb(k, j) * before[w[:len(w)-j]]
                               for j in range(min(k, len(w)) + 1)
                               if j == 0 or w.endswith("1" * j))
                split_ok = split_ok and after[w] == expected
            source = (p + 1) * (1 << (k + 1)) - 1
            target = (3 * p + 3) * (1 << k) - 1
            edge_ok = edge_ok and source >= 3 and (3 * source + 1) // 2 == target
    checker.check("one-digit subsequence recurrence", recurrence_ok)
    checker.check("binomial suffix decomposition on finite actual numerals", split_ok)
    checker.check("native odd suffix transport", edge_ok)

    # The proof uses growing finite segments, never a divergent orbit.
    segments_ok = True
    for k in range(2, 33):
        value = (1 << k) - 1
        for _ in range(k):
            segments_ok = segments_ok and value >= 3 and value % 2 == 1
            value = (3 * value + 1) // 2
        segments_ok = segments_ok and value == 3**k - 1
    checker.check("finite all-ones odd segments", segments_ok)

    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [1, 3, 8, 4, 2])]
    controls_ok = True
    for multiplier, offset, cycle in cycles:
        for n, expected in zip(cycle, cycle[1:] + cycle[:1]):
            actual = n // 2 if n % 2 == 0 else (multiplier * n + offset) // 2
            controls_ok = controls_ok and actual == expected
    checker.check("bounded control cycles close and admit a constant weak value", controls_ok)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.parse_args()
    checker = Checker(quiet=True)
    try:
        data = json.loads((HERE / "assets" / "certificates.json").read_text())
        validate_certificate(checker, data)
        interfaces(checker)
    except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError) as error:
        checker.check("execution", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
