"""Test ordering of exact first-crossing carries and ordinary guards."""

import itertools
import json
from fractions import Fraction

from util.checks import require, save
from util.first_tests import admissible_counts, affine, crossing


def words(k):
    n = (3**k).bit_length()
    for positions in itertools.combinations(range(n - 1), k):
        if positions[0] != 0:
            continue
        bits = [0] * n
        for i in positions:
            bits[i] = 1
        a = 1
        for i, bit in enumerate(bits[:-1], 1):
            a *= 3 if bit else 1
            if a < 2**i:
                break
        else:
            yield bits


def carry_envelope(k):
    return sum((3 ** (k - 1 - j) * 2 ** ((3**j).bit_length() - 1) for j in range(k)))


def main():
    counts = admissible_counts(20)
    rows, order_failures, extremizer_failures = ([], [], [])
    for k in range(1, 13):
        n = (3**k).bit_length()
        a, b, d = (3**k, 2**n, 2**n - 3**k)
        inverse = pow(a, -1, b)
        data = {}
        for bits in words(k):
            aa, bb, c = affine(bits)
            require((aa, bb) == (a, b), "(aa, bb) == (a, b)")
            guard = -c * inverse % b
            require(guard > 0, "guard > 0")
            actual, y, _, _, _ = crossing(guard)
            require(actual == bits, "actual == bits")
            data[tuple(bits)] = (c, guard, y)
        require(len(data) == counts[n], "len(data) == counts[n]")
        require(
            max((c for c, _, _ in data.values())) == carry_envelope(k),
            "max((c for c, _, _ in data.values())) == carry_envelope(k)",
        )
        max_word, maximum = max(data.items(), key=lambda item: item[1][0])
        min_word, minimum = min(data.items(), key=lambda item: item[1][1])
        row = {
            "N": n,
            "K": k,
            "count": len(data),
            "envelope": maximum[0],
            "envelope_bound": maximum[0] // d,
            "max_carry_word": "".join(map(str, max_word)),
            "max_carry_guard": maximum[1],
            "min_guard_word": "".join(map(str, min_word)),
            "min_guard": minimum[1],
        }
        rows.append(row)
        if maximum[1] != minimum[1]:
            extremizer_failures.append(row)
        for word, old in data.items():
            for i in range(n - 1):
                if word[i : i + 2] != (1, 0):
                    continue
                nxt = word[:i] + (0, 1) + word[i + 2 :]
                if nxt not in data:
                    continue
                new = data[nxt]
                require(new[0] > old[0], "new[0] > old[0]")
                j = sum(word[:i])
                require(
                    (new[1] - old[1] + 2**i * pow(3 ** (j + 1), -1, b)) % b == 0,
                    "(new[1] - old[1] + 2 ** i * pow(3 ** (j + 1), -1, b)) % b == 0",
                )
                if new[1] > old[1] and len(order_failures) < 3:
                    order_failures.append(
                        {
                            "before": "".join(map(str, word)),
                            "after": "".join(map(str, nxt)),
                            "before_data": old,
                            "after_data": new,
                        }
                    )
    envelope_survivors = []
    for source in (27, 47, 63):
        word, y, a, b, c = crossing(source)
        k = sum(word)
        bound = carry_envelope(k) // (b - a)
        if source <= bound:
            envelope_survivors.append(
                {
                    "x": source,
                    "N": len(word),
                    "K": k,
                    "y": y,
                    "envelope_bound": bound,
                    "actual_fixed": str(Fraction(c, b - a)),
                }
            )
    out = {
        "rows": rows,
        "first_extremizer_failure": extremizer_failures[0],
        "order_failures": order_failures,
        "envelope_survivors": envelope_survivors,
    }
    save("carry_repair_test.json", json.dumps(out, indent=2) + "\n")
