"""Exact witnesses, controls, and bounded first tests of further mechanisms."""

from fractions import Fraction
from itertools import product
from math import gcd

from .common import affine, core, cycle, require, zero_equation

CONTROLS = [
    (3, 1, [1]),
    (3, -1, [5, 7]),
    (3, -1, [17, 25, 37, 55, 41, 61, 91]),
    (5, 1, [13, 33, 83]),
    (5, 1, [17, 43, 27]),
    (3, 59, [217, 355, 281, 451, 353, 559]),
]
OFFSET_FIVE = [
    187,
    283,
    427,
    643,
    967,
    1453,
    1091,
    1639,
    2461,
    1847,
    2773,
    2081,
    781,
    587,
    883,
    1327,
    1993,
]


def literal_rows(multiplier, offset, values):
    """Check positive odd integer values and their exact successor exponents."""
    require(all(n > 0 and n % 2 for n in values), "control is not positive odd")
    exponents = []
    for i, value in enumerate(values):
        target = multiplier * value + offset
        require(target > 0 and target % 2 == 0, "invalid control row")
        exponent = (target & -target).bit_length() - 1
        require(
            target >> exponent == values[(i + 1) % len(values)],
            "control does not close",
        )
        exponents.append(exponent)
    return exponents


def controls():
    for multiplier, offset, values in CONTROLS:
        exponents = literal_rows(multiplier, offset, values)
        print("control", multiplier, offset, values, exponents, flush=True)
    # General-offset nonintegrality does not imply a subunit core certificate.
    n, q = [125, 275], 7
    require(3 * n[0] + 25 * q == 2 * n[1], "offset-25 first row")
    require(3 * n[1] + 25 * q == 8 * n[0], "offset-25 second row")
    require(gcd(*n) == 25 and gcd(25, 6 * q) == 1, "offset-25 module")
    offset59 = CONTROLS[-1][2]
    require(gcd(*offset59) == 1, "offset-59 module is not Z")


def adaptive_prefix(word, values, denominator):
    require(len(word) == 15601 and sum(word) == 24727, "wrong retained word")
    require(min(values) == values[0] > denominator, "wrong minimum")
    require(len(set(values)) == len(word), "word is not primitive")
    q = denominator // gcd(denominator, values[0])
    require(q.bit_length() == 24712, "wrong reduced denominator")
    r = 1
    while 4**r * denominator <= 4 * (values[0] + denominator) * 3**r:
        r += 1
    require(r <= len(word), "prefix exceeds the cycle")
    modulus = 2 ** (r - 1)
    require(sum(values[:r]) < modulus * denominator, "prefix sum inequality")
    a, _, s = affine(word, r)
    h = sum(x * 2 ** (s[-1] - t) for x, t in zip(a, s))
    require(q > h, "large-denominator alternative failed")
    require((r, s[-1], h.bit_length()) == (44, 53, 71), "prefix parameters")
    coefficients = {15600: 1, 25: 1, 20: 1, 0: -1, 11: -1, 29: -1}
    value = sum(c * values[j] for j, c in coefficients.items())
    require(value != 0 and core(value) < denominator, "six-value repair failed")
    require(
        1352 * denominator < 10**6 * core(value) < 1353 * denominator,
        "six-value core interval failed",
    )
    bottom = set(sorted(range(len(values)), key=values.__getitem__)[:40])
    require(set(coefficients) <= bottom, "six-value ranks exceed forty")
    moved = {(j + 1) % len(word): c * 2 ** word[j] for j, c in coefficients.items()}
    require(set(moved) <= set(range(r)), "transport exceeds the short prefix")
    require(
        sum(c * values[j] for j, c in moved.items()) == 3 * value,
        "transport equation failed",
    )
    require(sum(map(abs, moved.values())) == 44, "transported coefficient mass")
    # This affine-one test uses complete valuations, not capped residues.
    for offset in range(-40, 41):
        for n in values:
            x = n + offset * denominator
            require(x == 0 or core(x) >= denominator, "affine-one detector found")
    print(
        "prefix r,S,M,q-bits,H-bits",
        r,
        s[-1],
        modulus,
        q.bit_length(),
        h.bit_length(),
        flush=True,
    )
    print(
        "six-value core lies in (0.001352,0.001353); transported form",
        moved,
        flush=True,
    )


def exact_zeros():
    word = [1] * 4 + [2] * 6
    values, denominator = cycle(word)
    require(denominator == 6487 and len(set(values)) == 10, "dense zero cycle")
    c = [-1, 1, -1, -1, 1, -1, 0, 1, 1, 0]
    u, v = zero_equation(word, c)
    require((u, v) == (-1996, 31156), "dense zero slope equation")
    require(sum(n * t for n, t in zip(values, c)) == 0, "dense zero identity")
    require(u * values[0] + v * denominator == 0, "dense zero affine identity")
    require(
        len(values) * max(values) < 864 * denominator and 864 < 2**10,
        "dense zero scale condition",
    )
    require(sum(values) < 512 * denominator, "dense zero subset-sum range")
    require(Fraction(values[0], denominator) == Fraction(7789, 499), "dense q")
    require(core(u) == 499, "zero coefficient has a prime beyond two and three")
    x, transient, exponents = 27, [], []
    for _ in range(17):
        transient.append(x)
        z = 3 * x + 1
        e = (z & -z).bit_length() - 1
        exponents.append(e)
        x = z >> e
    require(min(transient) == 27 and max(exponents[:16]) <= 2, "27 prefix")
    require(sum(transient) < 2**16 and 4**17 > 4 * 28 * 3**17, "integer prefix density")
    c = [1, -1, 0, 0, 0, -1, 0, 1]
    require(sum(t * n for t, n in zip(c, transient)) == 0, "27 zero identity")
    require(zero_equation(exponents, c) == (-13, 351), "27 zero slope equation")
    print("exact zeros: rational q=499, U=-1996; integer transient U=-13", flush=True)


def first_tests():
    """Finite tests only; these do not claim a uniform zero-branch theorem."""
    literal_rows(3, 5, OFFSET_FIVE)
    sums = {0}
    for value in OFFSET_FIVE:
        sums |= {s + value for s in sums}
    ordered = sorted(sums)
    longest, start, length, best_start = 1, ordered[0], 1, ordered[0]
    for previous, current in zip(ordered, ordered[1:]):
        if current == previous + 1:
            length += 1
        else:
            length, start = 1, current
        if length > longest:
            longest, best_start = length, start
    require(
        (len(sums), longest, best_start) == (14934, 7648, 6888),
        "subset-sum count or longest progression differs from the recorded result",
    )
    print(
        "subset sums: distinct, longest unit-step progression, endpoints",
        len(sums),
        longest,
        (best_start, best_start + longest - 1),
        flush=True,
    )
    cuts = 0
    for values in [v for _, _, v in CONTROLS] + [OFFSET_FIVE]:
        for threshold in sorted(values)[:-1]:
            below = [n <= threshold for n in values]
            up = sum(
                below[i] and not below[(i + 1) % len(values)]
                for i in range(len(values))
            )
            down = sum(
                not below[i] and below[(i + 1) % len(values)]
                for i in range(len(values))
            )
            require(up == down, "closed cut flow is unbalanced")
            cuts += 1
    require(cuts == 32, "threshold-cut range differs from the recorded result")
    print("threshold cuts: all balanced", cuts, flush=True)
    # Test the specific shifted-gcd repair in a bounded binary-word family.
    checked = {2: 0, 3: 0, 4: 0}
    best, witness = Fraction(0), None
    for delta in checked:
        for k in range(2, 13):
            for letters in product((1, 1 + delta), repeat=k):
                if sum(letters) <= k or (1 << sum(letters)) <= 3**k:
                    continue
                if letters != min(letters[j:] + letters[:j] for j in range(k)):
                    continue
                values, denominator = cycle(list(letters))
                if min(values) <= denominator or len(set(values)) != k:
                    continue
                common = gcd(denominator, values[0])
                q = denominator // common
                n = [v // common for v in values]
                require(all(gcd(v, q) == 1 for v in n), "common reduced form")
                shifted = gcd(*(v + q for v in n))
                ratio = Fraction(shifted, 2 * q)
                checked[delta] += 1
                if ratio > best:
                    best, witness = ratio, (delta, letters, q, shifted)
    require(checked == {2: 95, 3: 12, 4: 7}, "shifted-gcd census count")
    require(best == Fraction(3, 5), "shifted-gcd maximum differs from the record")
    require(witness == (2, (1, 1, 3), 5, 6), "shifted-gcd extremal witness")
    print(
        "shifted-gcd census counts",
        checked,
        "maximum G/(2q)",
        str(best),
        "witness",
        witness,
        flush=True,
    )
    return len(sums), longest, best_start, cuts, checked, best, witness
