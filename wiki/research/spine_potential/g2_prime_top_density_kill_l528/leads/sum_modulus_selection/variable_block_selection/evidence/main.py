"""Check the finite arithmetic supporting L774 and L775.

Domain: binary 222/322 macro prefixes, quadratic event schedules, and
the weighted Padé polynomials at x=512/729. Arithmetic is exact Python
integers and fractions; tools.Checker supplies the exit protocol.
Run from the repository root with uv run --no-sync python <this path>.
The default is the full check; --quick uses the reduced ranges on the
evidence page. Expected runtime is seconds, with one thread and no
output files. The only input asset is assets/four_events.json.

The checks compare literal shortcut cylinders with weighted telescopes,
test formal coefficient cancellation and denominator clearing, evaluate
2-adic remainders with a certified omitted tail, and check finite prefix
integer forms. Wrong sign, index, endpoint, Padé exponent, clearing,
and affine-constant controls must fail the corresponding identities.
Infinite irrationality and collision bounds rely on the written proofs.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser

X = Fraction(512, 729)
T = Fraction(2, 3)
C = Fraction(217, 128)


def valuation(value: int | Fraction) -> int:
    """Return the finite 2-adic valuation, refusing zero."""
    value = Fraction(value)
    if not value:
        raise ValueError('zero has no finite valuation')
    num, den = abs(value.numerator), value.denominator
    return (num & -num).bit_length() - (den & -den).bit_length()


def residue(value: int | Fraction, precision: int) -> int:
    """Reduce an odd-denominator rational modulo 2**precision."""
    value = Fraction(value)
    modulus = 1 << precision
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def depths(eta: list[int] | tuple[int, ...]) -> list[int]:
    """Expand each binary macro symbol into its three depths."""
    return [d for bit in eta for d in (2 + bit, 2, 2)]


def parity_word(ds: list[int]) -> list[int]:
    """Expand each depth into odd steps followed by one even step."""
    return [bit for d in ds for bit in [1] * d + [0]]


def cylinder(word: list[int]) -> int:
    """Invert the literal shortcut carry, without using the macro maps."""
    carry = 0
    odds = 0
    for j, bit in enumerate(word):
        carry = 3**bit * carry + bit * (1 << j)
        odds += bit
    modulus = 1 << len(word)
    return -carry * pow(3**odds, -1, modulus) % modulus


def literal_run(seed: int, word: list[int]) -> tuple[bool, int]:
    """Check prescribed parities by iterating the actual shortcut map."""
    value = seed
    for bit in word:
        if value % 2 != bit:
            return False, value
        value = (3 * value + 1) // 2 if bit else value // 2
    return True, value


def compose(ds: list[int]) -> tuple[Fraction, Fraction]:
    """Compose individual depth maps in the order given."""
    slope, offset = Fraction(1), Fraction(0)
    for d in ds:
        factor = Fraction(3**d, 2 ** (d + 1))
        slope, offset = factor * slope, factor * offset + Fraction(1, 2)
    return slope, offset


def sums(eta: list[int] | tuple[int, ...]) -> tuple[Fraction, Fraction, int]:
    """Compute the cumulative sum and its event derivative independently."""
    psi, events = Fraction(0), Fraction(0)
    count = 0
    for j, bit in enumerate(eta):
        if bit:
            events += X ** (j + 1) * T**count
        count += bit
        psi += X ** (j + 1) * T**count
    return psi, events, count


def event(m: int, a: int, h: int, k: int) -> int:
    """Return the zero-based position of event number k, starting at one."""
    return h + m * k * (k - 1) // 2 + a * (k - 1)


def source(m: int, a: int, h: int, length: int) -> list[int]:
    """Generate a finite binary prefix of a quadratic event schedule."""
    eta = [0] * length
    k = 1
    while (j := event(m, a, h, k)) < length:
        eta[j] = 1
        k += 1
    return eta


def gaussian(n: int, q: Fraction) -> list[Fraction]:
    """Build Gaussian binomial row n by its finite recurrence."""
    row = [Fraction(1)]
    for r in range(1, n + 1):
        row = [
            (row[k] if k < r else Fraction(0))
            + (q ** (r - k) * row[k - 1] if k else Fraction(0))
            for k in range(r + 1)
        ]
    return row


def convolution(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    """Multiply coefficient lists, truncating to the length of right."""
    return [
        sum(
            (left[k] * right[j - k] for k in range(min(j, len(left) - 1) + 1)),
            Fraction(0),
        )
        for j in range(len(right))
    ]


@dataclass(frozen=True)
class Pair:
    """Store one exact weighted Padé pair and its claimed bounds."""

    q: Fraction
    u: Fraction
    denominator: int
    degree_bound: int
    valuation: int
    q_coeff: list[Fraction]
    p_coeff: list[Fraction]
    convolution: list[Fraction]


@lru_cache(maxsize=128)
def pair(m: int, p: int, n: int) -> Pair:
    """Construct the rational pair by Gaussian recurrence and convolution."""
    q, u = X**m, T * X**p
    qs = [(-1) ** k * b * q ** (k * n) * u**k for k, b in enumerate(gaussian(n, q))]
    fs = [q ** (j * (j - 1) // 2) * u**j for j in range(2 * n + 5)]
    conv = convolution(qs, fs)
    degree_bound = m * n * n + p * n
    return Pair(
        q,
        u,
        3**n * 729**degree_bound,
        degree_bound,
        9 * m * n * (3 * n + 1) // 2 + (1 + 9 * p) * (2 * n + 1),
        qs,
        conv[: n + 1],
        conv,
    )


def integer_coefficients(values: list[Fraction], denominator: int) -> list[int]:
    """Clear coefficients exactly, failing if any denominator remains."""
    cleared = [denominator * value for value in values]
    if any(value.denominator != 1 for value in cleared):
        raise ValueError('the proposed denominator does not clear the coefficients')
    return [value.numerator for value in cleared]


def series_mod(m: int, p: int, precision: int) -> tuple[int, int]:
    """Sum F_w(1) with the first omitted valuation at least precision.

    Its term valuations are 9m*j(j-1)/2+(1+9p)j and increase
    strictly; the caller checks the cutoff inequality explicitly.
    """
    modulus = 1 << precision
    q, u = residue(X**m, precision), residue(T * X**p, precision)
    total, term, q_power, j = 0, 1, 1, 0
    while 9 * m * j * (j - 1) // 2 + (1 + 9 * p) * j < precision:
        total = (total + term) % modulus
        term = term * u * q_power % modulus
        q_power = q_power * q % modulus
        j += 1
    return total, j


def check_prefixes(checker: Checker, quick: bool) -> None:
    """Compare all short macro prefixes with literal shortcut cylinders."""
    count = 0
    realizers = 0
    bound = 4 if quick else 7
    for bit in (0, 1):
        slope, offset = compose([2 + bit, 2, 2])
        checker.check(
            f'macro {bit} slope and translation',
            slope == 1 / (X * T**bit) and offset == C,
        )
    for length in range(1, bound + 1):
        for eta in product((0, 1), repeat=length):
            tag = f'eta={eta}'
            ds = depths(eta)
            word = parity_word(ds)
            psi, events, count_ones = sums(eta)
            clock = 9 * length + count_ones
            checker.check(
                f'clocks {tag}',
                len(word) == clock and sum(word) == 6 * length + count_ones,
            )
            checker.check(
                f'finite summation by parts {tag}',
                (1 - X) * psi
                == X + (T - 1) * events - X ** (length + 1) * T**count_ones,
            )
            anchor = cylinder(word) + 1
            checker.check(
                f'literal cylinder {tag}',
                residue(-C * psi, clock) == anchor % (1 << clock),
            )
            slope, offset = compose(ds)
            for lift in (0, 1, 3):
                z = anchor + lift * (1 << clock)
                matches, endpoint = literal_run(z - 1, word)
                checker.check(
                    f'literal realizer lift={lift} {tag}',
                    matches and endpoint + 1 == slope * z + offset,
                )
                checker.check(
                    f'endpoint telescope lift={lift} {tag}',
                    z == X**length * T**count_ones * (endpoint + 1) - C * psi,
                )
                realizers += 1
            count += 1
    checker.check('binary prefix coverage', count == (30 if quick else 254))
    checker.check('literal realizer coverage', realizers == 3 * count)
    for bit, fixed_point in ((0, Fraction(-4)), (1, Fraction(-1736, 1163))):
        eta = [bit] * 12
        checker.check(
            f'constant-source rational control {bit}',
            residue(fixed_point - 1, len(parity_word(depths(eta))))
            == cylinder(parity_word(depths(eta))),
        )
    print(
        f'Checked {count} binary prefixes and {realizers} positive literal realizers.'
    )


def check_schedules(checker: Checker, quick: bool) -> list[tuple[int, int, int]]:
    """Check event reductions and matching windows on a finite source grid."""
    triples = list(
        product(
            (1, 2) if quick else (1, 2, 3),
            (0, 1) if quick else (0, 1, 3),
            (0, 1) if quick else (0, 1, 2),
        )
    )
    for m, a, h in triples:
        tag = f'm={m},a={a},h={h}'
        event_count = 8
        length = event(m, a, h, event_count + 1)
        eta = source(m, a, h, length)
        js = [j for j, bit in enumerate(eta) if bit]
        expected_js = [event(m, a, h, k) for k in range(1, event_count + 1)]
        checker.check(
            f'event positions {tag}', js == expected_js and sum(eta) == event_count
        )
        checker.check(
            f'exclusive event counts {tag}',
            all(sum(eta[:j]) == k for k, j in enumerate(js)),
        )
        checker.check(
            f'increasing gaps {tag}',
            all(js[k] - js[k - 1] == m * k + a for k in range(1, len(js))),
        )
        psi, events, sn = sums(eta)
        q, u = X**m, T * X ** (m + a)
        theta = sum(
            (q ** (ell * (ell - 1) // 2) * u**ell for ell in range(event_count)),
            Fraction(0),
        )
        checker.check(
            f'exact finite event reduction {tag}', events == X ** (h + 1) * theta
        )
        clock = 9 * length + sn
        tail_seed = clock + 2
        tail_theta = (
            9 * m * event_count * (event_count - 1) // 2
            + (1 + 9 * (m + a)) * event_count
        )
        precision = 300
        checker.check(
            f'certified event tails {tag}',
            tail_seed >= precision and tail_theta + 9 * h + 2 >= precision,
        )
        seed_formula = -4 + Fraction(4, 3) * X**h * theta
        word = parity_word(depths(eta))
        anchor = cylinder(word) + 1
        checker.check(
            f'event seed versus literal cylinder {tag}',
            residue(seed_formula, precision) == anchor % (1 << precision),
        )
        checker.check(
            f'event seed versus cumulative weights {tag}',
            residue(seed_formula + C * psi, precision) == 0,
        )
        ds = depths(eta)
        single_event = True
        comparisons = 0
        for lag in range(1, len(ds)):
            event_hits = 0
            for i in range(len(ds) - lag):
                event_hits = (
                    event_hits + int(ds[i + lag] == 3) if ds[i] == ds[i + lag] else 0
                )
                single_event = single_event and event_hits <= 1
                comparisons += 1
        checker.check(
            f'finite collision structural lemma {tag}',
            single_event and comparisons == len(ds) * (len(ds) - 1) // 2,
        )
    checker.check('schedule grid coverage', len(triples) == (8 if quick else 27))
    print(
        f'Checked {len(triples)} literal event schedules modulo 2^300 and their finite collision intervals.'
    )
    return triples


def check_pairs(checker: Checker, quick: bool) -> None:
    """Check order, clearing, norms, and evaluated nonzero remainders."""
    grid = set(
        product(
            (1, 2) if quick else (1, 2, 3),
            (0, 1) if quick else (0, 1, 3),
            (1, 2, 3) if quick else (1, 2, 3, 4, 6, 8),
        )
    )
    grid.update((1, 0, n) for n in range(1, 7 if quick else 25))
    for m, a, n in sorted(grid):
        p = m + a
        obj = pair(m, p, n)
        tag = f'm={m},p={p},n={n}'
        checker.check(
            f'order window {tag}',
            all(value == 0 for value in obj.convolution[n + 1 : 2 * n + 1]),
        )
        for ell in range(n, 2 * n + 5):
            value = obj.q ** (ell * (ell - 1) // 2) * obj.u**ell
            for i in range(n):
                value *= 1 - obj.q ** (n + 1 - ell + i)
            checker.check(
                f'product coefficient ell={ell} {tag}', obj.convolution[ell] == value
            )
        qhat = integer_coefficients(obj.q_coeff, obj.denominator)
        phat = integer_coefficients(obj.p_coeff, obj.denominator)
        checker.check(
            f'cleared polynomial degrees {tag}',
            len(qhat) == n + 1 and len(phat) == n + 1 and qhat[-1] != 0,
        )
        checker.check(
            f'coefficient norms {tag}',
            sum(map(abs, qhat)) < 1024 * obj.denominator
            and sum(map(abs, phat)) < 2048 * obj.denominator,
        )
        checker.check(
            f'odd denominator and evaluation {tag}',
            obj.denominator % 2 == 1 and sum(qhat) % 2 == 1,
        )
        first = obj.convolution[2 * n + 1]
        checker.check(
            f'leading coefficient valuation {tag}',
            first != 0 and valuation(first) == obj.valuation,
        )
        for ell in range(2 * n + 1, 2 * n + 4):
            expected = (
                9 * m * (ell * (ell - 1) // 2 - n * ell + (3 * n * n + n) // 2)
                + (1 + 9 * p) * ell
            )
            checker.check(
                f'later coefficient valuation ell={ell} {tag}',
                valuation(obj.convolution[ell]) == expected,
            )
            checker.check(
                f'strict valuation increment ell={ell} {tag}',
                valuation(obj.convolution[ell + 1]) - valuation(obj.convolution[ell])
                == 9 * m * (ell - n) + 1 + 9 * p,
            )
        precision = obj.valuation + 8
        theta, cutoff = series_mod(m, p, precision)
        checker.check(
            f'certified omitted series tail {tag}',
            9 * m * cutoff * (cutoff - 1) // 2 + (1 + 9 * p) * cutoff >= precision,
        )
        remainder = (sum(qhat) * theta - sum(phat)) % (1 << precision)
        checker.check(
            f'evaluated remainder valuation {tag}',
            remainder != 0 and valuation(remainder) == obj.valuation,
        )
        checker.check(
            f'evaluated remainder leading term {tag}',
            remainder == residue(obj.denominator * first, precision),
        )
        margin = (
            Fraction(7 * m, 2) * n * n + (Fraction(9 * m, 2) + 8 * p) * n + 9 * p + 1
        )
        checker.check(
            f'exact height margin {tag}',
            obj.denominator < 1 << (10 * obj.degree_bound + 2 * n)
            and obj.valuation - (10 * obj.degree_bound + 2 * n) == margin,
        )
    checker.check('Pade parameter coverage', len(grid) == (15 if quick else 72))
    print(
        f'Checked {len(grid)} weighted Pade pairs, including remainders modulo 2^(V_n+8).'
    )


def check_finite_forms(
    checker: Checker, triples: list[tuple[int, int, int]], quick: bool
) -> None:
    """Check integer forms on finite realizers and prescribed departures."""
    count = 0
    for m, a, h in triples:
        for n in (1, 2) if quick else (1, 2, 3, 4, 6):
            obj = pair(m, m + a, n)
            expected = obj.valuation + 9 * h + 2
            length = expected // 9 + 1
            eta = source(m, a, h, length)
            word = parity_word(depths(eta))
            checker.check('finite-prefix strict precision', len(word) > expected)
            base = cylinder(word) + 1
            iq = sum(integer_coefficients(obj.q_coeff, obj.denominator))
            ip = sum(integer_coefficients(obj.p_coeff, obj.denominator))
            for lift in (0, 1):
                z = base + lift * (1 << len(word))
                matches, _ = literal_run(z - 1, word)
                aa, bb = 3 * 729**h * (z + 4), 4 * 512**h
                form = aa * iq - bb * ip
                rhs = (1024 * aa + 2048 * bb) * obj.denominator
                tag = f'm={m},a={a},h={h},n={n},lift={lift}'
                checker.check(
                    f'finite-prefix integer form {tag}',
                    matches and form != 0 and valuation(form) == expected,
                )
                checker.check(
                    f'finite-prefix height inequality {tag}',
                    (1 << expected) <= abs(form) < rhs,
                )
                count += 1
    checker.check('finite-prefix form coverage', count == (32 if quick else 270))
    starts = [*range(1, 33 if quick else 129), 2**32 + 4, 2**128 + 8]
    for z in starts:
        n = 1
        while True:
            obj = pair(1, 1, n)
            if 1 << (obj.valuation + 2) >= (3072 * z + 20480) * obj.denominator:
                break
            n += 1
        length = (obj.valuation + 2) // 9 + 1
        ds = depths(source(1, 0, 0, length))
        value = z
        disagrees = False
        for d in ds:
            if valuation(value) != d:
                disagrees = True
                break
            value = (3**d * (value // 2**d) + 1) // 2
        checker.check(f'effective prescribed-prefix departure z={z}', disagrees)
    print(
        f'Checked {count} finite-prefix integer forms and {len(starts)} effective departure bounds.'
    )


def check_witness_and_controls(checker: Checker) -> None:
    """Recompute the retained witness and falsify eight mutated relations."""
    data = json.loads(
        (Path(__file__).parent / 'assets' / 'four_events.json').read_text()
    )
    eta = data['eta']
    checker.check(
        'literal witness parameters',
        data['parameters'] == {'m': 1, 'a': 0, 'h': 0} and data['pade_degree'] == 1,
    )
    checker.check(
        'literal event witness',
        [j for j, bit in enumerate(eta) if bit] == data['events'] == [0, 1, 3, 6]
        and eta == source(1, 0, 0, 7),
    )
    ds = depths(eta)
    word = parity_word(ds)
    checker.check(
        'literal depth and parity witness',
        ds == data['depths'] and ''.join(map(str, word)) == data['parity'],
    )
    checker.check(
        'literal witness clocks',
        len(word) == data['clock'] == 67 and sum(word) == data['odd_steps'] == 46,
    )
    checker.check(
        'literal cylinder witness',
        cylinder(word) == data['shortcut_residue']
        and cylinder(word) + 1 == data['anchor_residue'],
    )
    obj = pair(1, 1, 1)
    checker.check(
        'literal integer Pade witness',
        obj.denominator == data['clearing_factor']
        and integer_coefficients(obj.q_coeff, obj.denominator) == data['integer_q']
        and integer_coefficients(obj.p_coeff, obj.denominator) == data['integer_p'],
    )
    checker.check(
        'literal remainder witness',
        obj.convolution[3] == Fraction(*data['first_remainder_coefficient'])
        and valuation(obj.convolution[3]) == data['first_remainder_valuation'] == 48,
    )
    wrong_q = [Fraction(1), -(obj.q**2) * obj.u]
    fs = [obj.q ** (j * (j - 1) // 2) * obj.u**j for j in range(4)]
    wrong_conv = convolution(wrong_q, fs)
    checker.check(
        'wrong Pade exponent is falsified',
        obj.convolution[2] == 0
        and wrong_conv[2] != 0
        and wrong_conv[2] == Fraction(*data['wrong_exponent_degree_two']),
    )
    missing_three = 729**2 * obj.q_coeff[1]
    checker.check(
        'missing denominator factor is falsified',
        missing_three == Fraction(*data['missing_three_coefficient'])
        and missing_three.denominator == 3,
    )
    sign_value = (-1) ** eta[3] + (-1) ** eta[2]
    weighted_value = T ** sum(eta[:3]) + T ** sum(eta[:2])
    checker.check(
        'unchanged sign relation is falsified',
        sign_value == data['old_sign_degree_three'] == 0
        and weighted_value == Fraction(*data['weighted_degree_three']) != 0,
    )
    psi, events, sn = sums(eta)
    wrong_index = sum(
        (X ** (j + 1) * T ** sum(eta[:j]) for j in range(len(eta))), Fraction(0)
    )
    checker.check('inclusive/exclusive mutation is falsified', wrong_index != psi)
    checker.check(
        'omitted endpoint mutation is falsified', (1 - X) * psi != X + (T - 1) * events
    )
    clock = 9 * len(eta) + sn
    checker.check(
        'wrong deposit sign is falsified',
        residue(C * psi, clock) != data['anchor_residue'],
    )
    z = cylinder(parity_word(depths(source(1, 0, 0, 6)))) + 1
    iq, ip = sum(data['integer_q']), sum(data['integer_p'])
    checker.check(
        'wrong affine constant is falsified',
        valuation(3 * (z + 3) * iq - 4 * ip) != obj.valuation + 2,
    )
    h = 1
    length = event(1, 0, h, 9)
    h_anchor = cylinder(parity_word(depths(source(1, 0, h, length)))) + 1
    theta = sum((X ** (j * (j - 1) // 2) * (T * X) ** j for j in range(8)), Fraction(0))
    checker.check(
        'omitted initial shift is falsified',
        residue(-4 + Fraction(4, 3) * theta, 300) != h_anchor % (1 << 300),
    )
    print(
        'Checked the retained four-event witness and eight mathematical failure controls.'
    )


def main() -> int:
    """Run the selected finite coverage and return its failure status."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    check_prefixes(checker, args.quick)
    triples = check_schedules(checker, args.quick)
    check_pairs(checker, args.quick)
    check_finite_forms(checker, triples, args.quick)
    check_witness_and_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
