"""Machine evidence for L367 (RC-0 statement).

Verifies, in exact integer and rational arithmetic throughout, the
machine-checkable spine of the claim:

1. Theorem E (chart equivalence), exhaustively over all parity words
   up to length 12 (--quick) / 16 (full): every divisibility hit
   realizes its word, the only positive T-cycle found is {1, 2},
   parity forcing, the power identity, the concatenation laws, and
   the rotation-transport identity.
2. Twin-map sign receipts: the same machinery on T'(n) = (3n - 1)/2
   finds exactly the three known twin cycles; twin minima are
   1 mod 4; the 17-cycle sits at (N, K) = (11, 7) with Delta = -139,
   rho = 2363 = 17 x 139, gcd 139, halving necklace not balanced.
3. The mod-4 pin (both signs), the word-sum floor with its unique
   equality case, and the K = 2 size kill.
4. The Christoffel-end material: balanced <-> Christoffel necklace
   census in range, the coprimality law swept over all rotations of
   all coprime-slope Christoffel words (q <= 24 quick / 60 full),
   the unique divisibility hit (2, 1), and the elementary closures
   of 2^p - 3^q = +-1 (mod-8, factorization, 2-adic, mod-16 routes
   plus exhaustive sweep p <= 300 quick / 2000 full).
5. Lemma S ingredients: the product identity on every found cycle
   (both signs) and the integer certificate log2(10/3) < 1.737 < 2.
6. The R* certificate by directed rational log enclosures (safe
   side throughout): the continued-fraction ladder q_19..q_23 of
   log2(3), R* = q_21 + q_22, n_min(R*) = 114,208,327,604,
   delta(R*) = 7.9505338e-12 to the printed digits, live at floor
   2^71 (ratio 0.5417), dead at 2^72 - 1 (ratio 1.0835) and at
   2^74 - 1 (ratio 4.3339), and the (C5) floor arithmetic.
7. Print-level consistency of the m = 92 window factor (0.617
   bits), inheriting the corner floor print certified on L371.

Runtime: ~0.2 s with --quick; the default full run (word length 16,
Christoffel slopes q <= 60, power sweep p <= 2000) takes ~1-2 s.
"""

import itertools
import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser, log2_enclosure

R_STAR = 72_057_431_991
N_MIN_R = 114_208_327_604
Q_LADDER = {
    19: 397_573_379,
    20: 6_189_245_291,
    21: 6_586_818_670,
    22: 65_470_613_321,
    23: 137_528_045_312,
}
X_STAR = 17_233_559_145_553_948_757_361
F_CELL_PRINT = 11_235_001_691 * 10**12  # certified print, L371 evidence


# ------ word helpers (claim-local)


def rho(word):
    """Bohm-Sontacchi numerator of a parity word in T-normalization."""
    ones_after = 0
    total = 0
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            total += 3**ones_after * 2**i
            ones_after += 1
    return total


def t_orbit_word(x, steps, sign):
    """Run x through `steps` shortcut steps of T (sign +1) or T' (-1)."""
    word = []
    for _ in range(steps):
        if x % 2:
            word.append(1)
            x = (3 * x + sign) // 2
        else:
            word.append(0)
            x //= 2
    return tuple(word), x


def cycles_up_to(top, sign):
    """All (sign-)cycles realized by words of length <= top, as frozensets."""
    found = set()
    hits = 0
    for length in range(1, top + 1):
        for word in itertools.product((0, 1), repeat=length):
            k = sum(word)
            if k == 0:
                continue
            denominator = (2**length - 3**k) * sign
            if denominator < 1 or rho(word) % denominator:
                continue
            x = rho(word) // denominator
            hits += 1
            orbit, back = t_orbit_word(x, length, sign)
            if orbit != word or back != x:
                return None, hits
            elements = set()
            y = x
            while y not in elements:
                elements.add(y)
                y = (3 * y + sign) // 2 if y % 2 else y // 2
            found.add(frozenset(elements))
    return found, hits


def is_primitive(word):
    """True if the cyclic word has exact period len(word)."""
    n = len(word)
    return all(
        n % d != 0 or word != word[d:] + word[:d]
        for d in range(1, n)
    )


def is_balanced(letters):
    """1-balanced test for a cyclic word of positive integer letters."""
    n = len(letters)
    doubled = letters + letters
    for size in range(1, n):
        sums = [sum(doubled[i:i + size]) for i in range(n)]
        if max(sums) - min(sums) > 1:
            return False
    return True


def christoffel(p, q):
    """Halving-letter Christoffel word of slope p/q (q letters, sum p)."""
    return tuple((i + 1) * p // q - i * p // q for i in range(q))


def parity_of_halving(letters):
    """Parity word: cyclic concatenation of the blocks 1 0^(a_i - 1)."""
    word = []
    for a in letters:
        word.append(1)
        word.extend([0] * (a - 1))
    return tuple(word)


# ------ legs


def leg_equivalence(checker, quick):
    """Theorem E exhaustive + power/concatenation/transport identities."""
    top = 12 if quick else 16
    found, hits = cycles_up_to(top, 1)
    checker.check(
        f'Theorem E: all {hits} divisibility hits realize their words'
        f' (N <= {top})',
        found is not None,
    )
    checker.check(
        f'Theorem E: the only positive T-cycle through N <= {top} is'
        ' {1, 2}',
        found == {frozenset({1, 2})},
    )
    parity = all(
        rho(word) % 2 == word[0]
        for length in range(1, 11)
        for word in itertools.product((0, 1), repeat=length)
        if sum(word)
    )
    checker.check('parity forcing rho(w) == w_0 (mod 2), N <= 10', parity)
    power = all(
        rho(word * reps) * (2 ** len(word) - 3 ** sum(word))
        == rho(word) * (2 ** (len(word) * reps) - 3 ** (sum(word) * reps))
        for length in range(1, 9)
        for word in itertools.product((0, 1), repeat=length)
        for reps in (2, 3)
    )
    checker.check('power identity rho(u^L) Delta(u) = rho(u) Delta(u^L)', power)
    cap = 10 if quick else 12
    transport = True
    for total in range(2, cap + 1):
        for cut in range(1, total):
            for word in itertools.product((0, 1), repeat=total):
                u, v = word[:cut], word[cut:]
                uv, vu = u + v, v + u
                delta = 2**total - 3 ** sum(word)
                if 2**cut * rho(vu) != 3 ** sum(u) * rho(uv) + delta * rho(u):
                    transport = False
    checker.check(
        f'rotation transport identity, all splits of all words N <= {cap}',
        transport,
    )


def leg_twin(checker, quick):
    """Sign receipts: the twin map realizes exactly its known cycles."""
    top = 11 if quick else 14
    found, hits = cycles_up_to(top, -1)
    known = {frozenset({1}), frozenset({5, 7, 10})}
    seventeen = set()
    y = 17
    while y not in seventeen:
        seventeen.add(y)
        y = (3 * y - 1) // 2 if y % 2 else y // 2
    if top >= 11:
        known.add(frozenset(seventeen))
    checker.check(
        f'twin map realizes exactly the known cycles through N <= {top}'
        f' ({hits} hits)',
        found == known,
    )
    checker.check(
        'twin minima are 1 (mod 4)',
        all(min(cycle) % 4 == 1 for cycle in known),
    )
    word, _ = t_orbit_word(17, 11, -1)
    halving = []
    for letter in word:
        if letter:
            halving.append(1)
        else:
            halving[-1] += 1
    checker.check(
        'twin 17-cycle: (N, K) = (11, 7), Delta = -139,'
        ' rho = 2363 = 17 x 139, gcd 139, necklace unbalanced',
        sum(word) == 7
        and 2**11 - 3**7 == -139
        and rho(word) == 2363 == 17 * 139
        and math.gcd(rho(word), 139) == 139
        and not is_balanced(tuple(halving)),
    )


def leg_pin_floor_k2(checker, quick):
    """(U2) mod-4 pin both signs, (U3) word-sum floor, (U5) K = 2 kill."""
    top = 20_000 if quick else 100_000
    pin = all(
        (3 * x + 1) // 4 < x for x in range(5, top, 4)
    )
    twin_pin = all(
        (3 * x - 1) // 4 < x for x in range(7, top, 4)
    )
    checker.check(
        f'mod-4 pin: x = 1 (mod 4), 1 < x < {top} descends in two'
        ' T-steps; x = 3 (mod 4) likewise under the twin map',
        pin and twin_pin,
    )
    cap = 10 if quick else 13
    floor_ok = True
    equality_ok = True
    for length in range(2, cap + 1):
        for word in itertools.product((0, 1), repeat=length):
            k = sum(word)
            if k == 0 or k == length:
                continue
            bound = 3**k - 2**k
            for i in range(length):
                rotation = word[i:] + word[:i]
                value = rho(rotation)
                if value < bound:
                    floor_ok = False
                circuit = (1,) * k + (0,) * (length - k)
                if value == bound and rotation != circuit:
                    equality_ok = False
    checker.check(
        f'word-sum floor rho >= 3^K - 2^K at every rotation, N <= {cap},'
        ' equality only at the circuit word',
        floor_ok and equality_ok,
    )
    cap = 24 if quick else 40
    hits = []
    for length in range(2, cap + 1):
        delta = 2**length - 3**2
        if delta < 1:
            continue
        for t in range(1, length):
            word = tuple(
                1 if i in (0, t) else 0 for i in range(length)
            )
            if rho(word) % delta == 0:
                hits.append((length, t, is_primitive(word)))
    checker.check(
        f'K = 2: unique divisibility hit through N <= {cap} is the'
        ' doubled trivial word (non-primitive)',
        hits == [(4, 2, False)],
    )
    checker.check(
        'K = 2 size bound: 3 + 2^(N-1) < 2^N - 9 for 5 <= N <= 64',
        all(3 + 2 ** (n - 1) < 2**n - 9 for n in range(5, 65)),
    )


def leg_christoffel(checker, quick):
    """(U4) material: balanced census, coprimality sweep, unique hit."""
    cap = 12 if quick else 16
    cells = {}
    for q in range(1, cap + 1):
        for p in range(q, 2 * q + 1):
            if p <= cap and math.gcd(p, q) == 1:
                word = christoffel(p, q)
                canon = min(word[i:] + word[:i] for i in range(q))
                cells[(p, q)] = canon
    census = {}
    for q in range(1, cap + 1):
        for letters in itertools.product((1, 2), repeat=q):
            p = sum(letters)
            if p > cap or not q <= p <= 2 * q:
                continue
            canon = min(letters[i:] + letters[:i] for i in range(q))
            if letters != canon or not is_primitive(letters):
                continue
            if is_balanced(letters):
                census[(p, q)] = canon
    checker.check(
        f'balanced <-> Christoffel: primitive balanced {{1,2}}-necklaces'
        f' with sum <= {cap} are exactly the coprime-cell Christoffel'
        f' classes ({len(census)} necklaces)',
        census == cells,
    )
    top = 24 if quick else 60
    violations = 0
    hits = []
    rotations = 0
    for q in range(1, top + 1):
        for p in range(q, 2 * q + 1):
            if math.gcd(p, q) != 1:
                continue
            word = parity_of_halving(christoffel(p, q))
            d = 2**p - 3**q
            if d == 0:
                continue
            for i in range(p):
                rotation = word[i:] + word[:i]
                value = rho(rotation)
                rotations += 1
                if math.gcd(value, abs(d)) != 1:
                    violations += 1
                if d >= 1 and value % d == 0:
                    hits.append((p, q))
    checker.check(
        f'coprimality law: gcd(rho, |2^p - 3^q|) = 1 at all {rotations}'
        f' rotations of all coprime Christoffel words q <= {top}',
        violations == 0,
    )
    checker.check(
        'unique divisibility hit on the balanced family is (p, q) ='
        ' (2, 1), the trivial cycle',
        sorted(set(hits)) == [(2, 1)],
    )


def leg_d_equals_1(checker, quick):
    """The elementary closures of 2^p - 3^q = +-1."""
    top = 300 if quick else 2000
    plus, minus = [], []
    for p in range(1, top + 1):
        q = round(p / math.log2(3))
        for shift in (q - 1, q, q + 1):
            if shift >= 1:
                value = 2**p - 3**shift
                if value == 1:
                    plus.append((p, shift))
                if value == -1:
                    minus.append((p, shift))
    checker.check(
        f'2^p - 3^q = 1 only at (2, 1); = -1 only at (1, 1), (3, 2)'
        f' (exhaustive p <= {top})',
        plus == [(2, 1)] and minus == [(1, 1), (3, 2)],
    )
    checker.check(
        'mod-8 route: 3^q mod 8 in {1, 3}, never 7',
        all(pow(3, q, 8) in (1, 3) for q in range(1, 200)),
    )
    checker.check(
        'factorization route: gcd(2^B - 1, 2^B + 1) = 1, and B = 1 is'
        ' the only B <= 200 with both halves powers of 3',
        all(math.gcd(2**b - 1, 2**b + 1) == 1 for b in range(1, 201))
        and [
            b for b in range(1, 201)
            if _is_power_of_3(2**b - 1) and _is_power_of_3(2**b + 1)
        ] == [1],
    )
    checker.check(
        '2-adic route: v_2(3^q + 1) <= 2 for q <= 1000',
        all((3**q + 1) % 8 in (2, 4) for q in range(1, 1001)),
    )
    checker.check(
        'mod-16 twin route: ord(3 mod 16) = 4, and 4 | q forces'
        ' 5 | 3^q - 1',
        [pow(3, e, 16) for e in (1, 2, 3, 4)] == [3, 9, 11, 1]
        and all((3 ** (4 * j) - 1) % 5 == 0 for j in range(1, 50)),
    )


def _is_power_of_3(n):
    while n % 3 == 0:
        n //= 3
    return n == 1


def leg_slope(checker):
    """Lemma S ingredients: product identity on found cycles, envelope."""
    trivial = Fraction(2**2) == Fraction(3) * (1 + Fraction(1, 3))
    twin_1 = Fraction(2) == Fraction(3) * (1 - Fraction(1, 3))
    twin_5 = Fraction(2**3) == Fraction(9) * (1 - Fraction(1, 15)) * (
        1 - Fraction(1, 21)
    )
    orbit = []
    y = 17
    for _ in range(11):
        orbit.append(y)
        y = (3 * y - 1) // 2 if y % 2 else y // 2
    product = Fraction(1)
    for element in orbit:
        if element % 2:
            product *= 1 - Fraction(1, 3 * element)
    twin_17 = Fraction(2**11) == Fraction(3**7) * product
    checker.check(
        'product identity exact on {1,2}, {1}, {5,7,10}, and the'
        ' twin 17-cycle',
        trivial and twin_1 and twin_5 and twin_17,
    )
    checker.check(
        'slope envelope certificate: 10^1000 < 3^1000 x 2^1737'
        ' (log2(10/3) < 1.737 < 2)',
        10**1000 < 3**1000 * 2**1737,
    )


def leg_roi(checker):
    """The R* certificate by exact rational enclosures, safe side."""
    theta_lo, theta_hi = log2_enclosure(3, 200)
    lo_terms = _continued_fraction(theta_lo, 30)
    hi_terms = _continued_fraction(theta_hi, 30)
    common = []
    for a, b in zip(lo_terms, hi_terms):
        if a != b:
            break
        common.append(a)
    convergents = _convergents(common)
    checker.check(
        'CF ladder of log2(3) certified: q_19..q_23 and a_22 = 9',
        len(convergents) > 23
        and all(convergents[i][1] == Q_LADDER[i] for i in Q_LADDER)
        and common[22] == 9,
    )
    checker.check(
        'R* = q_21 + q_22 and q_23 = R* + q_22',
        R_STAR == Q_LADDER[21] + Q_LADDER[22]
        and Q_LADDER[23] == R_STAR + Q_LADDER[22],
    )
    lo_ceil = -((-R_STAR * theta_lo.numerator) // theta_lo.denominator)
    hi_ceil = -((-R_STAR * theta_hi.numerator) // theta_hi.denominator)
    checker.check(
        f'n_min(R*) = {N_MIN_R} certified by enclosure',
        lo_ceil == hi_ceil == N_MIN_R,
    )
    margin_lo = N_MIN_R - R_STAR * theta_hi
    margin_hi = N_MIN_R - R_STAR * theta_lo
    checker.check(
        'delta(R*) = 7.9505338e-12 to the printed digits',
        Fraction(79505337, 10**19) < margin_lo
        and margin_hi < Fraction(79505339, 10**19),
    )
    floors = {
        2**71: (Fraction(54, 100), Fraction(55, 100), 'live'),
        2**72 - 1: (Fraction(1083, 1000), Fraction(1084, 1000), 'dead'),
        2**74 - 1: (Fraction(4333, 1000), Fraction(4334, 1000), 'dead'),
    }
    for floor, (ratio_lo, ratio_hi, expected) in floors.items():
        base_lo, base_hi = log2_enclosure(3 * floor, 200)
        top_lo, top_hi = log2_enclosure(3 * floor + 1, 200)
        eps_lo, eps_hi = top_lo - base_hi, top_hi - base_lo
        if expected == 'dead':
            verdict = margin_lo > R_STAR * eps_hi
        else:
            verdict = margin_hi < R_STAR * eps_lo
        ratio_ok = (
            margin_lo / (R_STAR * eps_hi) > ratio_lo
            and margin_hi / (R_STAR * eps_lo) < ratio_hi
        )
        label = (
            f'2^{floor.bit_length() - 1}'
            if floor == 1 << (floor.bit_length() - 1)
            else f'2^{floor.bit_length()} - 1'
        )
        checker.check(
            f'R* {expected} at floor {label} with ratio in'
            f' [{float(ratio_lo)}, {float(ratio_hi)}], safe side',
            verdict and ratio_ok,
        )
    checker.check(
        '(C5) arithmetic: K >= R* gives N >= 114,208,327,604 and'
        ' N + K >= 186,265,759,595',
        N_MIN_R + R_STAR == 186_265_759_595,
    )
    ratio = Fraction(X_STAR, F_CELL_PRINT)
    checker.check(
        'window factor print: X*/F_cell = 1.5339 = 0.617 bits'
        ' (print-level; F_cell certified on L371)',
        Fraction(15339, 10000) < ratio < Fraction(15340, 10000)
        and _bits_check(ratio),
    )


def _bits_check(ratio):
    """0.617 <= log2(ratio) <= 0.618 by integer power comparison."""
    lower = ratio**1000 > Fraction(2) ** 617
    upper = ratio**1000 < Fraction(2) ** 618
    return lower and upper


def _continued_fraction(value, terms):
    """Continued-fraction expansion of a positive Fraction."""
    result = []
    n, d = value.numerator, value.denominator
    while d and len(result) < terms:
        a, r = divmod(n, d)
        result.append(a)
        n, d = d, r
    return result


def _convergents(terms):
    """(p_i, q_i) convergent pairs of a partial-quotient list."""
    pairs = []
    p0, q0, p1, q1 = 1, 0, terms[0], 1
    pairs.append((p1, q1))
    for a in terms[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        pairs.append((p1, q1))
    return pairs


def main():
    parser = evidence_parser(
        'Verify L367: the RC-0 statement -- Theorem E exhaustively, the'
        ' twin sign receipts, the mod-4 pin, word-sum floor and K = 2'
        ' kill, the Christoffel-end exclusion material, the elementary'
        ' D = +-1 closures, the slope envelope, and the R* certificate'
        ' by exact rational enclosures.'
    )
    arguments = parser.parse_args()
    checker = Checker()
    print('L367 rc0_statement evidence' + (' (--quick)' if arguments.quick else ''))
    leg_equivalence(checker, arguments.quick)
    leg_twin(checker, arguments.quick)
    leg_pin_floor_k2(checker, arguments.quick)
    leg_christoffel(checker, arguments.quick)
    leg_d_equals_1(checker, arguments.quick)
    leg_slope(checker)
    leg_roi(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
