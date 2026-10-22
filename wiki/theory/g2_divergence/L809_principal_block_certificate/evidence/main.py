"""Check a complete qualifying principal window with first discrepancy 256.

Input is assets/pulse_window.json: 128 literal prime periods and one phase.
The driver reconstructs every sign, G, the entire recurrence interval, the
actual F_23 jump, both ranks, the complete principal rational space and its
short integral spanning family. It scans BOTH signs and ALL comparison
intervals, and checks the two-term 2-adic replacement. The moment-rank and
suffix-interval reductions are proved on the supporting proof pages.

Arithmetic: integers and exact prime-field polynomials, standard Python,
python-flint with one thread, and tools.Checker/evidence_parser. There are
no private external inputs or file writes. Default and --quick have the
same complete coverage; expected runtime is about ten seconds. Run from
the repository root, with PYTHONPATH set to that root, using uv run --no-sync python -O <this file>.
Peak memory is below 1 GiB on the retained input.

This is author evidence for ONE supplied level. It does not establish an
all-level or unbounded-level guard, an infinite short-S0 supplier, a value
irrationality theorem for the whole class, or independent verification.
"""

from __future__ import annotations

import gc
import json
import math
import random
import resource
import sys
import time
from pathlib import Path

from flint import ctx, fmpz_poly, nmod_mat, nmod_poly
from util.signed_score import brute, scan

from tools import Checker, evidence_parser

ctx.threads = 1
INPUT = Path(__file__).resolve().parent / 'assets/pulse_window.json'


def require(condition: bool, message: str) -> None:
    """Keep every mathematical obligation active under Python -O."""
    if not condition:
        raise ArithmeticError(message)


def is_prime(number: int) -> bool:
    """Trial division is complete on the small literal periods."""
    return number >= 2 and all(
        number % divisor for divisor in range(2, math.isqrt(number) + 1)
    )


def periodic_value(periods: list[int], phase: int, index: int) -> int:
    """Integer continuation; it need not remain in the sign alphabet."""
    return 1 - 2 * sum((index - phase) % period == 0 for period in periods)


def moment_cofactor(periods: list[int], prime: int, phase: int) -> int:
    """Return det(H_(r-1))/det(H_r) using verified polynomial inverses.

    For each Q_l=1+...+X^(l-1), form C_l=product_(m!=l) Q_m mod Q_l.
    Its inverse is checked by multiplication, not trusted from xgcd.
    The formula is the leading coefficient of the CRT inverse of the
    reversed proper numerator of the difference sequence. Its derivation
    also proves H_r invertible from the nonzero distinct pole weights.
    """
    require(is_prime(prime), 'prime field')
    require(len(set(periods)) == len(periods), 'distinct periods')
    require(
        all(is_prime(period) and period != prime for period in periods),
        'separable pairwise coprime period factors',
    )
    total = 0
    for period in periods:
        modulus = nmod_poly([1] * period, prime)
        product = nmod_poly([1], prime)
        for other in periods:
            if other != period:
                # X^period=1 and Q_period=0 in this quotient.
                residue = nmod_poly([1] * (other % period), prime)
                product = product * residue % modulus
        gcd, inverse, _ = product.xgcd(modulus)
        require(
            gcd == 1 and product * inverse % modulus == 1,
            'checked inverse for every cyclotomic factor',
        )
        square = inverse * inverse % modulus
        left = (period - 2 - phase) % period
        right = (period - 1 - phase) % period
        total += int(square[left]) - int(square[right])
    return -pow(2, -1, prime) * total % prime


def moment_controls() -> None:
    """Compare the residue certificate with actual dense moment inverses."""
    for periods in ([7, 11], [7, 11, 13], [3, 7, 11]):
        order = sum(period - 1 for period in periods)
        for prime in (5, 23):
            for phase in (3 * order + 1, 3 * order + 2, 3 * order + 8):
                differences = [
                    periodic_value(periods, phase, j + 2)
                    - periodic_value(periods, phase, j + 1)
                    for j in range(2 * order - 1)
                ]
                matrix = nmod_mat(
                    [[differences[i + j] for j in range(order)] for i in range(order)],
                    prime,
                )
                require(matrix.det() != 0, 'dense complete moment rank')
                actual = int(matrix.inv()[order - 1, order - 1])
                proposed = moment_cofactor(periods, prime, phase)
                require(actual == proposed, 'dense inverse cofactor identity')
                minor = nmod_mat(
                    [
                        [differences[i + j] for j in range(order - 1)]
                        for i in range(order - 1)
                    ],
                    prime,
                )
                require(
                    int(minor.det()) == proposed * int(matrix.det()) % prime,
                    'adjacent moment determinant identity',
                )


def score_controls() -> None:
    """Exhaustive small words and deterministic longer direct comparisons."""
    for size in range(2, 9):
        for word in range(1 << size):
            signs = [1 if word >> k & 1 else -1 for k in range(size)]
            require(
                scan(signs)[0]['bound'] == brute(signs),
                'complete signed score on every small binary word',
            )
    generator = random.Random(192)
    for size in (15, 31, 96):
        for _ in range(10):
            signs = [generator.choice((-1, 1)) for _ in range(size)]
            require(
                scan(signs)[0]['bound'] == brute(signs),
                'complete signed score on longer literal controls',
            )


def rational_polynomials(
    periods: list[int], phase: int
) -> tuple[fmpz_poly, fmpz_poly, fmpz_poly]:
    """Build C and the numerator by exact sliding sums with linear memory.

    Multiplication by 1+...+X^(l-1) is a running window sum. Maintaining
    C and S=sum X^t C/Q simultaneously avoids large-integer FFT scratch.
    """
    coefficients, partial = [1], [0]
    for period in periods:
        offset = phase % period
        old_size = len(coefficients)
        size = old_size + period - 1
        following_c, following_s = [0] * size, [0] * size
        running_c = running_s = 0
        for index in range(size):
            if index < old_size:
                running_c += coefficients[index]
                running_s += partial[index]
            if 0 <= index - period < old_size:
                running_c -= coefficients[index - period]
                running_s -= partial[index - period]
            following_c[index] = running_c
            following_s[index] = running_s + (
                coefficients[index - offset] if 0 <= index - offset < old_size else 0
            )
        coefficients, partial = following_c, following_s
    connection = fmpz_poly(coefficients)
    factor = fmpz_poly(
        [coefficients[0]]
        + [coefficients[j] - coefficients[j - 1] for j in range(1, len(coefficients))]
        + [-coefficients[-1]]
    )
    numerator = fmpz_poly([c - 2 * s for c, s in zip(coefficients, partial)])
    return connection, factor, numerator


def check_convolution(
    factor: fmpz_poly, signs: list[int], numerator: fmpz_poly, phase: int, weight: int
) -> tuple[int, int, int, int]:
    """Prove every integer convolution coefficient by bounded CRT checking.

    The target agrees with P below N and has two explicitly recomputed
    coefficients at N,N+1. Every difference coefficient has absolute value
    at most W+max(H(P),|e0|,|e1|). Distinct verified prime moduli whose
    product exceeds twice that bound therefore certify exact equality.
    """
    coefficients = [int(value) for value in factor.coeffs()]
    delta = sum(value * signs[phase - k] for k, value in enumerate(coefficients))
    next_delta = sum(
        value * signs[phase + 1 - k] for k, value in enumerate(coefficients)
    )
    target_height = max(
        max(abs(int(value)) for value in numerator.coeffs()),
        abs(delta),
        abs(next_delta),
    )
    bound = weight + target_height
    modulus, count, candidate = 1, 0, 2**31 - 1
    while modulus <= 2 * bound:
        while not is_prime(candidate):
            candidate -= 2
        field_factor = nmod_poly(factor, candidate)
        field_source = nmod_poly(signs, candidate)
        product = (field_factor * field_source).truncate(phase + 2)
        target = nmod_poly(numerator, candidate) + nmod_poly(
            [delta, next_delta], candidate
        ).left_shift(phase)
        require(
            product == target,
            'all prefix convolution coefficients modulo a verified prime',
        )
        modulus *= candidate
        count += 1
        candidate -= 2
    require(
        modulus > 2 * bound, 'CRT uniqueness exceeds the full integer coefficient bound'
    )
    return delta, next_delta, count, modulus.bit_length()


def main() -> int:
    """Reconstruct and check the entire retained mathematical witness."""
    evidence_parser(__doc__).parse_args()
    sys.stdout.reconfigure(line_buffering=True)
    checker = Checker()
    started = time.monotonic()
    try:
        moment_controls()
        score_controls()
        checker.check(
            'dense moment identities and exhaustive signed-score controls', True
        )

        record = json.loads(INPUT.read_text())
        periods = record['periods']
        r, phase, prime = record['r'], record['N'], record['prime']
        require(
            len(periods) == 128 and periods == sorted(set(periods)),
            '128 ordered distinct periods',
        )
        require(
            all(is_prime(period) and period > 2 for period in periods),
            'all literal periods are odd primes',
        )
        require(r == sum(period - 1 for period in periods), 'exact order')
        require(phase == 3 * r + 1, 'first tested index follows the whole window')
        require(periods[0] * periods[1] > phase, 'no two pulses coincide before N')
        require((record['a_N'], record['a_next']) == (1, 1), 'actual repaired signs')
        signs = [1] * (phase + 2)
        for period in periods:
            for index in range(phase - period, -1, -period):
                require(signs[index] == 1, 'literal pulse sets are disjoint')
                signs[index] = -1
        require(all(value in (-1, 1) for value in signs), 'same literal sign source')
        require(
            periodic_value(periods, phase, phase) == -255,
            'integer continuation leaves the alphabet',
        )
        require(
            periodic_value(periods, phase, phase + 1) == 1,
            'next integer continuation coefficient',
        )
        checker.check(
            'one complete sign prefix and the exact simultaneous pulse event', True
        )

        connection, factor, numerator = rational_polynomials(periods, phase)
        require(
            connection.degree() == r and factor.degree() == r + 1, 'principal degree'
        )
        require(
            factor.content() == 1 and factor[0] == 1 and factor(1) == 0,
            'primitive generator, same-prime constant unit and sum zero',
        )
        height = max(abs(int(value)) for value in factor.coeffs())
        weight = sum(abs(int(value)) for value in factor.coeffs())
        ceiling = math.prod(periods)
        require(height <= ceiling <= 2**r, 'actual common height of all r shifts')
        require(
            (height.bit_length(), weight.bit_length())
            == (record['height_bits'], record['weight_bits']),
            'exact height and weight sizes',
        )
        require(
            factor.degree() + r - 1 == 2 * r,
            'all supplied shifts fit the degree window',
        )
        require(numerator.degree() <= r, 'proper exact rational prefix numerator')
        constant = ceiling - 2 * sum(ceiling // period for period in periods)
        require(
            constant > 0
            and int(numerator(1)) == constant
            and int(connection(1)) == ceiling,
            'nonzero proportional division data in the principal branch',
        )
        delta, next_delta, crt_count, crt_bits = check_convolution(
            factor, signs, numerator, phase, weight
        )
        require((delta, next_delta) == (256, 32512), 'first two actual discrepancies')
        checker.check(
            'entire principal relation interval, r short integral shifts and exact first failure',
            True,
        )

        cofactor = moment_cofactor(periods, prime, phase)
        require(
            prime == 23 and cofactor == record['inverse_moment_entry'] != 0,
            'nonzero adjacent minor at the SAME prime',
        )
        jump_index = 2 * r - 2
        require((jump_index + 2) // 2 == r, 'actual jump level convention')
        # The proved moment certificate supplies H_r and H_(r-1) nonzero.
        # Hence complexities r-1,r; column differences contain H_r, giving
        # ranks r,r+1. Exactly r independent shifts therefore span ALL S0.
        checker.check(
            'actual jump r-1 to r, ranks r/r+1 and complete S0 via the moment certificate',
            True,
        )

        # Drop the large integer arrays before the complete suffix scan.
        del connection, numerator
        gc.collect()
        score, longest = scan(signs[1 : 3 * r + 1])
        require(243**250 > 2**1981, 'strict rational lower enclosure for beta')
        require(
            score['bound'] == record['score_numerator'] < 25 * r,
            'complete signed score is strictly below r/10',
        )
        require(
            longest == record['longest_signed_agreement'],
            'full-domain longest signed agreement',
        )
        i, k, length, sigma = score['i'], score['k'], score['R'], score['sigma']
        require(
            i >= 1 and k >= 1 and i + k + length - 1 <= 3 * r,
            'attaining comparison lies in the complete domain',
        )
        require(
            all(signs[i + j] == sigma * signs[i + k + j] for j in range(length)),
            'attaining signed comparison is literal',
        )
        checker.check(
            'all signed comparison intervals on the same qualifying window', True
        )

        block = 243 * delta + 128 * next_delta
        require(
            delta != 0 and delta % 256 == 0, 'all-level first-discrepancy guard fails'
        )
        require(
            block == 256 * 16499 and block % 512 == 256 and block % (2**15) != 0,
            'two-term block has exact valuation 8 below the even-tail threshold 15',
        )
        require(
            weight > 16 and abs(delta) // 2 > 16,
            'both stated L805 height alternatives fail here',
        )
        # The other next sign also pays the two-term certificate.
        other_block = block - 256
        require(other_block % 1024 == 512, 'other next sign gives exact valuation 9')
        checker.check(
            'qualified guard failure and two-term noncancellation on the same source',
            True,
        )

        relation_length = phase - r - 2
        require(relation_length == 2 * r - 1, 'paid consumer relation length')
        exponent = 7 * relation_length + 8 - (r + 2 + weight.bit_length())
        require(
            exponent == 2428577 and exponent > 0, 'strict valuation-minus-size margin'
        )
        require(
            2 * 287 < 2**10 and 243**2 > 2**15,
            'exact constants in the bounded-score continuation lemma',
        )
        checker.check(
            'consumer margin and bounded-score aperiodic extension constants', True
        )
        print(
            json.dumps(
                {
                    'r': r,
                    'N': phase,
                    'p': prime,
                    'jump_index': jump_index,
                    'complexities': [r - 1, r],
                    'ranks': [r, r + 1],
                    'inverse_moment_entry': cofactor,
                    'score': score,
                    'longest_signed_agreement': longest,
                    'G_degree': factor.degree(),
                    'H_bits': height.bit_length(),
                    'W_bits': weight.bit_length(),
                    'delta': delta,
                    'next_delta': next_delta,
                    'block_numerator': block,
                    'block_v2': 8,
                    'rational_size_exponent': exponent,
                    'convolution_primes': crt_count,
                    'convolution_modulus_bits': crt_bits,
                    'peak_rss_mib': round(
                        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
                        / (2**20 if sys.platform == 'darwin' else 2**10),
                        3,
                    ),
                    'seconds': round(time.monotonic() - started, 3),
                },
                sort_keys=True,
            )
        )
    except (ArithmeticError, ValueError, TypeError, KeyError, OSError) as error:
        checker.check('all declared mathematical obligations', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
