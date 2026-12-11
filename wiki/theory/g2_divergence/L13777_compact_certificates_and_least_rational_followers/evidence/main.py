#!/usr/bin/env python3
"""Check the compact certificates and height bounds of L13777.

Run from the repository root with

.venv/bin/python -O wiki/theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/evidence/main.py

Use --quick for the smaller exhaustive ranges. Both modes take seconds, use
integers and fractions, read no files and write none. They check window
centers, both minima in Theorem R, the first useful height bounds, the finite
modulus estimates in the inverse proof, a compact certificate, a finite
binary/octal denominator comparison and the orbit of 8. The infinite
statements and the equivalence are proved on the proof page.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from random import Random

from tools.core.harness import Checker, evidence_parser


def deposit(word: tuple[int, ...]) -> int:
    """A(v e) = 9 A(v) + 8^len(v) e."""
    total, weight = 0, 1
    for digit in word:
        total = 9 * total + weight * digit
        weight *= 8
    return total


def least_start(word: tuple[int, ...]) -> int:
    """Return the least nonnegative integer entrance for the whole word."""
    modulus = 8 ** len(word)
    return deposit(word) * pow(9, -len(word), modulus) % modulus


def orbit(start: int, length: int) -> tuple[tuple[int, ...], list[int]]:
    """Read the octal digits and all states, including the final state."""
    states, digits = [start], []
    for _ in range(length):
        value = states[-1]
        digits.append(value % 8)
        states.append(value + value // 8)
    return tuple(digits), states


def check_windows(quick: bool) -> str:
    """Compare two full-tape lifts with separately enumerated window minima."""
    # Enumerate the starts themselves, independently of the modular deposits.
    centers = {}
    for h in (1, 2):
        for start in range(8 ** (2 * h)):
            window, states = orbit(start, 2 * h)
            center = states[h]
            if window in centers or not 0 <= center < 72**h:
                return f'window {window}, center {center}'
            if (8**h * center + deposit(window[:h])) % 9**h:
                return f'past congruence on {window}'
            if (9**h * center - deposit(window[h:])) % 8**h:
                return f'future congruence on {window}'
            centers[window] = center
    for alphabet, length in ((2, 6 if quick else 8), (8, 3 if quick else 4)):
        for word in product(range(alphabet), repeat=length):
            first = least_start(word)
            for start in (first, first + 8**length):
                digits, states = orbit(start, length)
                if digits != word:
                    return f'wrong word from {start}'
                for h in (1, 2):
                    for j in range(length - 2 * h + 1):
                        center = centers[word[j : j + 2 * h]]
                        actual = states[j + h]
                        if actual < center or actual % 72**h != center:
                            return f'{word}, j={j}, h={h}, {actual} against {center}'
    return ''


def cone_minimum(residue: int, modulus: int) -> tuple[int, int]:
    """Try every multiplier until the entrance in [-2G,G] exists."""
    for mult in range(1, modulus + 1):
        y = residue * mult % modulus
        if y <= mult:
            return mult, y
        if y - modulus >= -2 * mult:
            return mult, y - modulus
    raise ArithmeticError('the multiple of the modulus was missed')


def exterior_minimum(residue: int, modulus: int) -> tuple[int, int]:
    """Search every positive q and numerator that could improve the incumbent."""
    witness = (1, residue if residue >= 2 else residue - modulus)
    best = abs(witness[1])
    q = 1
    while q < best:
        r = q * residue % modulus
        # Other representatives have magnitude at least modulus >= best.
        for y in (r, r - modulus):
            height = max(q, abs(y))
            if height < best and (y < -2 * q or y > q):
                witness, best = (q, y), height
        q += 1
    return witness


def best_certified_height(residue: int, modulus: int) -> Fraction:
    """Enumerate every multiplier capable of improving the bound from (D,D)."""
    num, den = 2, 1
    for g in range(1, modulus + 1):
        if (modulus + g) * den <= num * g:
            break
        # Largest numerator at this multiplier with the prescribed residue and P <= g.
        y = g - ((1 - residue) * g % modulus)
        if y >= -2 * g and (modulus + y) * den > num * g:
            num, den = modulus + y, g
    return Fraction(num, den)


def check_theorem_r(quick: bool) -> str:
    """Test both gain bounds against the exact exterior minimum on every word."""
    for alphabet, limit in ((2, 4 if quick else 6), (8, 2 if quick else 3)):
        count = 0
        for length in range(1, limit + 1):
            modulus = 8**length
            for word in product(range(alphabet), repeat=length):
                residue = least_start(word)
                mult, y0 = cone_minimum(residue, modulus)
                q, y = exterior_minimum(residue, modulus)
                nu = max(q, abs(y))
                if not mult * nu <= modulus <= 3 * mult * nu:
                    return f'{word}, G={mult}, nu={nu}'
                if not -2 * mult <= y0 <= mult or -2 * q <= y <= q:
                    return f'wrong cone for {word}'
                if residue == 0 and (mult, nu) != (1, modulus):
                    return f'constant tape {word}, G={mult}, nu={nu}'
                if residue == 1 and (mult, nu) != (1, modulus - (modulus - 1) // 3):
                    return f'constant tape {word}, G={mult}, nu={nu}'
                for g, numerator in ((mult, y0), (q, y)):
                    for digit in word:
                        numerator, remainder = divmod(9 * numerator - g * digit, 8)
                        if remainder:
                            return f'nonintegral path on {word}, multiplier {g}'
                first = residue if residue >= 2 else modulus + residue
                bound = best_certified_height(residue, modulus)
                if not Fraction(nu, 3) <= bound <= min(first, 3 * nu):
                    return (
                        f'{word}, best certified bound {bound}, nu={nu}, start={first}'
                    )
                count += 1
        print(
            f'    Theorem R on all {count} nonempty words over {alphabet} digits through length {limit}'
        )
    return ''


def check_thresholds() -> str:
    """Find the first d where each explicit lower bound exceeds eight."""
    first: list[int | None] = [None, None, None]
    # The numerator 8^(2h) is constant between these left endpoints.
    # Every factor of the denominator is nondecreasing within that interval.
    for d in range(40, 14041, 40):
        n, h = d + 1, d // 40
        m, later = (d + 1) // 2, (3 * n + 3) // 4
        # If 1+floor(2^(d/16)) <= budget then 2^d < budget^16.
        budget = (8 ** (2 * h + m) - 1) // (256 * n * n * 9**m)
        # For a single frequency the displayed bound exceeds 8 iff r <= cap.
        cap = (8 ** (2 * h + later) - 1) // (128 * n * 9**later)
        flags = (budget**16 > 1 << d, cap >= 1, (cap + 1) ** 50 > 1 << d)
        for i, passes in enumerate(flags):
            if passes and first[i] is None:
                first[i] = d
    if first != [14040, 760, 7880]:
        return f'first thresholds {first}'
    if not (9**6 > 2 * 8**6 and 9**100 < 2**17 * 8**100 and 72**25 > 2**154):
        return 'growth-rate comparisons'
    return ''


def check_small_orders() -> str:
    """Certify the exceptional character estimates by rational inequalities."""
    if [9**s - 8**s for s in (1, 2, 3, 4)] != [1, 17, 7 * 31, 5 * 17 * 29]:
        return 'factorizations at orders at most four'
    for p, s in ((5, 4), (7, 3), (17, 2), (29, 4), (31, 3)):
        step = 9 * pow(8, -1, p) % p
        residues = {pow(step, i, p) for i in range(s)}
        if len(residues) != s or pow(step, s, p) != 1:
            return f'order at {p}'
        if p == 17:
            points = sorted(Fraction((4 * v) % p, p) for v in residues)
            regular = [Fraction(1, 4), Fraction(3, 4)]
        elif p == 31:
            points = sorted(Fraction((2 * v) % p, p) for v in residues)
            regular = [Fraction(10, 31) + Fraction(i, 3) for i in (-1, 0, 1)]
        else:
            if Fraction(p - s, s * (p - 1)) > Fraction(9, 40):
                return f'averaged character bound at {p}'
            continue
        # A regular polygon has mean zero. In turns, 8 bounds 2*pi.
        if 8 * sum(abs(x - y) for x, y in zip(points, regular, strict=True)) * 3 >= s:
            return f'character mean not certified below 1/3 at {p}'
    bound = Fraction(9, 40)
    if bound + (1 - bound) * Fraction(3, 20) ** 2 >= Fraction(1, 4):
        return 'mean-square threshold'
    return ''


def check_certificate() -> str:
    """Reconstruct and follow the compact sum of three periodic tracks."""
    primes = (379, 383, 419)
    squares = [{j * j % p for j in range(p)} for p in primes]
    initial = Fraction(0)
    for k, p in enumerate(primes):
        period = tuple(int(i % 3 == k and i // 3 in squares[k]) for i in range(3 * p))
        initial += Fraction(deposit(period), 9 ** (3 * p) - 8 ** (3 * p))
    g, y = initial.denominator, initial.numerator
    length = 262144 + 2 * (262144 // 40)
    if g.bit_length() != 11216 or g % 2 != 1 or not 0 < y < g:
        return 'reduced periodic entrance'
    for i in range(length):
        track = i % 3
        digit = int((i // 3) % primes[track] in squares[track])
        y, remainder = divmod(9 * y - g * digit, 8)
        if remainder or not 0 <= y <= g:
            return f'certificate fails at step {i + 1}'
    gain_floor = (8**length // g).bit_length() - 1
    if (length, gain_floor) != (275250, 814534):
        return f'length {length}, floor-log gain {gain_floor}'
    return ''


def least_bounded_multiplier(word: tuple[int, ...], top: int) -> int:
    """First mediant in the closed terminal interval, with either parity."""
    length = len(word)
    modulus = 9**length
    r = -deposit(word) * pow(8, -length, modulus) % modulus
    if r <= top:
        return 1
    left, left_den, right, right_den = 0, 1, 1, 1
    while True:
        num, den = left + right, left_den + right_den
        value = num * modulus
        if value < (r - top) * den:
            left, left_den = num, den
        elif value > r * den:
            right, right_den = num, den
        else:
            return den


def check_fair_samples(quick: bool) -> str:
    """Compare exact least terminal multipliers with 3^L on fixed samples."""
    for length in (45, 90) if quick else (45, 90, 180, 315):
        for top in (1, 7):
            for seed in range(1, 4):
                rng = Random(7000 + 10 * length + seed)
                word = tuple(rng.randrange(top + 1) for _ in range(length))
                least = least_bounded_multiplier(word, top)
                if not 3**length < 16 * least < 256 * 3**length:
                    return f'length {length}, top {top}, seed {seed}, G={least}'
    return ''


def check_orbit_of_eight() -> str:
    """Verify the large coefficients and the obstruction to gain above eight."""
    d = 20000
    n, h = d + 1, d // 40
    word, states = orbit(8, d + 2 * h)
    modulus = 72**h
    if word[:2] != (0, 1) or cone_minimum(least_start(word[:2]), 64) != (7, -8):
        return 'the signed entrance on the first two digits differs'
    k = 1 + modulus // (16 * n * states[h + (d + 1) // 2])
    if (k - 1) ** 15 > 1 << d or k <= 2 * n * (1 + (1 << (d // 16))):
        return 'the band calculation did not force many large coefficients'
    if 16 * n * (1 << (d // 50)) * states[h + (3 * n + 3) // 4] > modulus:
        return 'the initial frequencies were not all certified large'
    # The exact lower bound (8^m + P_0)/G attains 8 on this prefix.
    length = 32
    last = states[length]
    g = (9**length + last - 1) // last
    if g % 2 == 0:
        g += 1
    y = g * last - 9**length
    if not 0 <= y <= 7 * g:
        return 'control endpoint outside the compact interval'
    for digit in reversed(word[:length]):
        y, remainder = divmod(8 * y + g * digit, 9)
        if remainder or not 0 <= y <= 7 * g:
            return 'control is not a compact lift'
    if 8 * g - y != 8**length:
        return 'control failed to attain the bound 8'
    # Independently decide the failure of gain > 8 for every interval in
    # the first six digits by its least bounded multiplier (including evens).
    for end in range(1, 7):
        for a in range(end):
            least = least_bounded_multiplier(word[a:end], 7)
            if 8**end > 8 * least * 9**a:
                return f'interval [{a},{end}) certifies a gain above 8'
    return ''


def main(argv: list[str] | None = None) -> int:
    """Run every check and propagate the harness exit status."""
    args = evidence_parser(
        'Check window followers and rational certificates for L13777.'
    ).parse_args(argv)
    checker = Checker()
    print(f'L13777 {"quick" if args.quick else "full"} checks in exact arithmetic')
    checks = (
        (
            'Least window centers and their nonnegative integer lifts',
            lambda: check_windows(args.quick),
        ),
        (
            'Theorem R by exhaustive enumeration of both minima',
            lambda: check_theorem_r(args.quick),
        ),
        ('First height thresholds are 14040, 760, 7880', check_thresholds),
        ('Small prime orders and the inverse frequency bounds', check_small_orders),
        (
            '11216-bit compact denominator on 275250 digits, floor-log gain 814534',
            check_certificate,
        ),
        (
            'Least bounded multipliers on fair binary and octal samples',
            lambda: check_fair_samples(args.quick),
        ),
        (
            'Orbit of 8: no interval in its first six digits has gain above 8; the corrected bound 8 is attained',
            check_orbit_of_eight,
        ),
    )
    for label, check in checks:
        failure = check()
        checker.check(label, not failure, failure)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
