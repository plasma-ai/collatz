"""Complete integer evidence for L1132 and the rotation-counting controls.

Full domain: all primitive words at (5,3) and (8,5); the complete two-block
families at (8,5) and (23,14); and the complete three-block family at (16,10).
Also checks the five specified affine integer cycles and two rational cycles.
No quick mode or external inputs. Uses integers, Fraction and tools.Checker,
writes nothing, and normally takes seconds or less. From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/evidence/main.py
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations
import json

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def check(ok, label):
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def rotations(word):
    return tuple(word[i:] + word[:i] for i in range(len(word)))


def numerator(word, multiplier=3):
    odd = [j for j, bit in enumerate(word) if bit]
    return sum(multiplier ** (len(odd) - 1 - i) * 2**j for i, j in enumerate(odd))


def family(n, k, blocks=None):
    if blocks == 2:
        words = set()
        for a in range(1, k):
            for b in range(1, n - k):
                word = (1,) * a + (0,) * b + (1,) * (k - a) + (0,) * (n - k - b)
                orbit = rotations(word)
                if len(set(orbit)) == n:
                    words.update(orbit)
    else:
        words = set()
        for odd in combinations(range(n), k):
            word = tuple(int(j in odd) for j in range(n))
            actual_blocks = sum(word[j] and not word[(j + 1) % n] for j in range(n))
            if blocks is not None and actual_blocks != blocks:
                continue
            if len(set(rotations(word))) == n:
                words.add(word)
    for word in words:
        check(sum(word) == k and len(word) == n, "cell")
        check(word[1:] + word[:1] in words, "rotation closure")
        if blocks is not None:
            check(sum(word[j] and not word[(j + 1) % n] for j in range(n)) == blocks, "block count")
    return words


def moments(words, n, k):
    delta = 2**n - 3**k
    check(delta > 0, "positive cell")
    hist = Counter()
    for word in words:
        rho = numerator(word)
        shifted = numerator(word[1:] + word[:1])
        check(2 * shifted == 3 ** word[0] * rho + word[0] * delta, "rotation identity")
        hist[rho % delta] += 1
    mass = sum(hist.values())
    e2 = sum(value**2 for value in hist.values())
    convolution = Counter()
    for r, hr in hist.items():
        for s, hs in hist.items():
            convolution[(r + s) % delta] += hr * hs
    check(sum(convolution.values()) == mass**2, "convolution mass")
    e4 = sum(value**2 for value in convolution.values())
    q2, q4 = delta * e2 - mass**2, delta * e4 - mass**4
    check(q2 >= 0 and q4 >= 0, "moment nonnegativity")
    check(hist[0] % n == 0, "zero fiber is rotation invariant")
    return {
        "n": n, "k": k, "delta": delta,
        "mass": mass, "e2": e2, "e4": e4,
        "nonzero_q2": q2, "nonzero_q4": q4,
        "zero_count": hist[0],
        "histogram": [hist[i] for i in range(delta)] if delta <= 13 else None,
    }


def certified_above_period(row):
    threshold = row["n"] * row["delta"] - row["mass"]
    if threshold < 0:
        return True
    if threshold == 0:
        return row["nonzero_q2"] > 0
    return row["nonzero_q4"] > 0 and row["nonzero_q2"]**3 > threshold**2 * row["nonzero_q4"]


def certified_below_period(row):
    threshold = row["n"] * row["delta"] - row["mass"]
    return threshold > 0 and (row["delta"] - 1) * row["nonzero_q2"] < threshold**2


def check_necklaces(words, multiplier=3, offset=1):
    seen = set()
    for word in words:
        key = min(rotations(word))
        if key in seen:
            continue
        seen.add(key)
        n, k = len(word), sum(word)
        delta = 2**n - multiplier**k
        modulus = abs(delta)
        check(modulus > 0, "nonzero conductor")
        check(0 < k < n, "both parities")
        check(len(set(rotations(word))) == n, "primitive necklace")
        residues = [offset * numerator(w, multiplier) % modulus for w in rotations(word)]
        hist = Counter(residues)
        energy = sum(v * v for v in hist.values())
        integral = residues[0] == 0
        check((energy == n * n) == integral, "energy equality iff integral closure")
        check((set(residues) == {0}) == integral, "integrality propagates")
        if not integral:
            check(energy <= (n - 1) ** 2 + 1, "nonflat energy ceiling")
    return len(seen)


def literal_cycle(start, multiplier, offset):
    x = start
    states, word = [], []
    while x not in states:
        check(len(states) < 100, "finite explicit control")
        states.append(x)
        bit = x % 2
        word.append(bit)
        x = (multiplier * x + offset) // 2 if bit else x // 2
    check(x == start, "control returns to its start")
    n, k = len(word), sum(word)
    delta = 2**n - multiplier**k
    check(delta * start == offset * numerator(tuple(word), multiplier), "integer control closure")
    check_necklaces({tuple(word)}, multiplier, offset)
    return {"multiplier": multiplier, "offset": offset, "start": start,
            "period": n, "odd_steps": k, "delta": delta}


def run():
    rows = []
    small_words = family(5, 3)
    small = moments(small_words, 5, 3)
    check((small["mass"], small["e2"], small["e4"]) == (10, 28, 2116), "small cell moments")
    check(certified_below_period(small), "rotation magnitude certificate exists")
    check_necklaces(small_words)
    rows.append(small)

    all_words = family(8, 5)
    all_row = moments(all_words, 8, 5)
    check(all_row["histogram"] == [0, 3, 4, 7, 4, 3, 7, 5, 3, 4, 4, 6, 6], "eight-step full histogram")
    check((all_row["mass"], all_row["e2"], all_row["e4"]) == (56, 286, 760574), "eight-step moments")
    check(certified_above_period(all_row), "full-family Fourier bound fails")
    check(all_row["e2"] - all_row["mass"] >= 8 * 7, "centered collision repair also fails")
    check_necklaces(all_words)
    rows.append(all_row)

    two_words_small = family(8, 5, blocks=2)
    two_small = moments(two_words_small, 8, 5)
    check((two_small["mass"], two_small["e2"]) == (32, 100), "two-block small energy")
    check(certified_below_period(two_small), "small two-block Fourier certificate")
    check(two_small["e2"] - two_small["mass"] >= 8 * 7, "centered collision bound is not uniform at two blocks")
    rows.append(two_small)

    two_words = family(23, 14, blocks=2)
    two = moments(two_words, 23, 14)
    check(two["mass"] == 23 * 13 * 8 // 2 == 1196, "complete two-block mass")
    check((two["delta"], two["e2"], two["e4"]) == (3605639, 1196, 3748364), "two-block large moments")
    check(certified_above_period(two), "two-block Fourier bound fails")
    check(two["e2"] - two["mass"] < 23 * 22, "centered collision certificate works here")
    check_necklaces(two_words)
    rows.append(two)

    three_words = family(16, 10, blocks=3)
    three = moments(three_words, 16, 10)
    check(three["mass"] == 16 * 36 * 10 // 3 == 1920, "complete three-block mass")
    check((three["delta"], three["e2"], three["e4"]) == (6487, 2496, 2109190712), "three-block moments")
    check(certified_above_period(three), "blockwise union: Fourier certificate fails")
    check(three["e2"] - three["mass"] == 576 >= 16 * 15, "blockwise union: centered collision certificate fails")
    check_necklaces(three_words)
    rows.append(three)

    for word, initial in [(tuple(map(int, "11100")), Fraction(19, 5)),
                          (tuple(map(int, "11010")), Fraction(23, 5))]:
        x = initial
        for bit in word:
            check(x.denominator % 2 == 1 and x.numerator % 2 == bit, "literal rational parity")
            x = (3 * x + 1) / 2 if bit else x / 2
        check(x == initial, "rational control closes")

    controls = [literal_cycle(1, 3, 1), literal_cycle(5, 3, -1),
                literal_cycle(17, 3, -1), literal_cycle(13, 5, 1),
                literal_cycle(17, 5, 1)]
    print(json.dumps({"fixtures": rows, "controls": controls}, indent=2))


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    try:
        run()
    except ValueError as error:
        checker.check("construction failed", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
