"""Exact controls for source-conditioned inverse joins; no orbit exclusion.

Run from the repository root:
    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/evidence/main.py

Uses Python integers/Fraction and tools.Checker. The default is the full
check (normally a few seconds). Domains: the displayed joining families at
parameters 0, 1, 7; all source seeds 2..96 at lengths 2..7 and all same-time
candidate words with two extra ones; the six D=2 predecessor cells; powers
3^k for k=1..10; a fixed 27-source padding control; nine ternary phases of a
fixed convergent completion; and 256 blocks of the formal quadratic word.
The inverse-efficiency helper also checks all 2047 binary words of length
at most ten against exhaustive shortest representatives, the length-34
optimum for the retained source, period reductions, an incoming-prefix
failure, one-even controls for d=2..6 and j=1..4, and a genuine splice.
Its per-source recursion fails on a 200000-state cap.

Named mutations reject a wrong endpoint, an omitted insertion charge, a
wrong extra ternary phase, and treating a positive real completion as a
positive plus-map orbit. These are finite corroboration and witness checks.
The universal carry obstruction, extraction proof, padding bounds, H2
tail-invariance and infinite formal-word statements remain prose arguments.
No workflow program, cached output, outside code, or hypothetical divergent
positive orbit is used. Failure exits nonzero even under python -O.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product

from util.inverse_efficiency import check_inverse_efficiency

from tools import Checker, evidence_parser

SOURCE = '110110110110110110110110101010110110101'
CANDIDATE = '110100111111111111111111101011000100100'
SHORT = '100111111111111111111101011000100100'
SOURCE_BASE = 515496738811
SOURCE_CARRY = 4340294014255
CANDIDATE_CARRY = 24675220640887
SHORT_CARRY = 2554847199209


def word_data(word: str) -> tuple[int, int, list[int]]:
    """Forward composition, independently of the closed carry sum."""
    carry = 0
    positions = []
    for time, bit in enumerate(word):
        if bit == '1':
            carry = 3 * carry + 2**time
            positions.append(time)
        elif bit != '0':
            raise ValueError('not a binary word')
    return len(positions), carry, positions


def step(value: int, sign: int = 1) -> int:
    """Apply the actual integer shortcut map with the named sign."""
    return (3 * value + sign) // 2 if value % 2 else value // 2


def actual_path(seed: int, word: str, sign: int = 1) -> list[int] | None:
    """Reject any parity mismatch while iterating the whole word."""
    values = [seed]
    for bit in word:
        if values[-1] % 2 != int(bit):
            return None
        values.append(step(values[-1], sign))
    return values


def source_prefix(seed: int, length: int) -> tuple[str, int]:
    """Read the chronological prefix from the actual source integer."""
    bits = []
    for _ in range(length):
        bits.append(str(seed % 2))
        seed = step(seed)
    return ''.join(bits), seed


def inverse_seed(word: str, endpoint: int) -> int | None:
    """Require the full ternary denominator, with no partial-guard shortcut."""
    count, carry, _ = word_data(word)
    numerator = 2 ** len(word) * endpoint - carry
    if numerator % 3**count:
        return None
    return numerator // 3**count


def check_join(
    checker: Checker, label: str, n: int, m: int, x: int, w: str, v: str
) -> None:
    """Check both actual paths, their full guards, and original-seed descent."""
    px, py = actual_path(n, w), actual_path(m, v)
    checker.check(
        label,
        0 < m < n
        and px is not None
        and py is not None
        and px[-1] == py[-1] == x
        and inverse_seed(w, x) == n
        and inverse_seed(v, x) == m,
    )


def known_joins(checker: Checker) -> None:
    """Replay the two required positive controls and a rejected source phase."""
    check_join(checker, '13 to 12 at 5', 13, 12, 5, '100', '001')
    w, v = '110', '1' * 11 + '01' + '0' * 5
    checker.check(
        '62739 control has length 18 and carry 529393',
        len(v) == 18 and word_data(v)[:2] == (12, 529393),
    )
    for a in (0, 1, 7):
        n, m, x = 62739 + 472392 * a, 34815 + 262144 * a, 70582 + 531441 * a
        check_join(checker, f'rotated positive family {a}', n, m, x, w, v)
    changed_source = 62739 + 8
    changed_endpoint = (9 * changed_source + 5) // 8
    checker.check(
        'rotation wrong source phase rejected',
        actual_path(changed_source, w) is not None
        and inverse_seed(v, changed_endpoint) is None,
    )


def signed_family(checker: Checker) -> None:
    """Check the retained signed witnesses and every displayed finite identity."""
    o, cw, a = word_data(SOURCE)
    p, cv, b = word_data(CANDIDATE)
    checker.check(
        '39-step counts and carries',
        (len(SOURCE), o, len(CANDIDATE), p, cw, cv)
        == (39, 25, 39, 27, SOURCE_CARRY, CANDIDATE_CARRY),
    )
    checker.check('carry surplus is exactly 24', cv - cw == 24 * 3**o)
    checker.check(
        'shorter word and complete carry',
        len(SHORT) == 36
        and word_data(SHORT)[:2] == (25, SHORT_CARRY)
        and cw - 8 * SHORT_CARRY == -19 * 3**o,
    )

    left, right = 4, 6
    c1, c2 = b[left], b[right + 1]
    retained = b[:left] + b[left + 1 : right + 1] + b[right + 2 :]
    shifts = [bb - aa for aa, bb in zip(a, retained, strict=True)]
    expected_shifts = [
        0,
        0,
        0,
        2,
        2,
        2,
        2,
        2,
        1,
        1,
        0,
        0,
        -1,
        -1,
        -2,
        -2,
        -3,
        -4,
        -5,
        -6,
        -5,
        -5,
        -5,
        -3,
        -2,
    ]
    checker.check(
        'two source zeros and ordered insertion slots',
        a[left] - a[left - 1] == a[right] - a[right - 1] == 2
        and (c1, c2) == (7, 10)
        and retained[left - 1] < c1 < retained[left]
        and retained[right - 1] < c2 < retained[right]
        and shifts == expected_shifts,
    )
    reconstructed = 2**c1 * 3 ** (o + 1 - left) + 2**c2 * 3 ** (o - right)
    states = [24]
    negative_terms = []
    for j, (aa, bb) in enumerate(zip(a, retained, strict=True)):
        phase = int(j >= left) + int(j >= right)
        reconstructed += 2**bb * 3 ** (o + 1 - j - phase)
        term = 3 ** (2 - phase) * 2**bb - 2**aa
        if term < 0:
            negative_terms.append(j)
        charge = term
        if j == left - 1:
            charge += 3 * 2**c1
        if j == right - 1:
            charge += 2**c2
        states.append(3 * states[-1] - charge)
    checker.check(
        'shifted-count formula and signed terminal state',
        reconstructed == cv
        and states[6] == -512
        and states[-1] == 0
        and negative_terms == list(range(12, 25)),
    )
    checker.check(
        'omitted insertion charge fails the growing guard',
        (cv - 2**c1 * 3 ** (o + 1 - left) - cw) % 3**o != 0,
    )

    ratios = []
    odd_count = 0
    for time, bit in enumerate(SOURCE, start=1):
        odd_count += int(bit)
        ratios.append(Fraction(3**odd_count, 2**time))
    checker.check(
        'all source prefix multipliers strictly exceed one',
        min(ratios) == Fraction(3**24, 2**38) > 1,
    )
    for parameter in (0, 1, 7):
        n = SOURCE_BASE + 2**39 * parameter
        m = 64437092349 + 2**36 * parameter
        endpoint = 794488214531 + 3**25 * parameter
        check_join(
            checker,
            f'phase-free shortened family {parameter}',
            n,
            m,
            endpoint,
            SOURCE,
            SHORT,
        )
        px = actual_path(n, SOURCE)
        checker.check(
            f'no source forward drop {parameter}', px is not None and min(px[1:]) > n
        )
    n = SOURCE_BASE + 2**39
    endpoint = 794488214531 + 3**25
    checker.check(
        'full candidate wrong phase, integer tail still succeeds',
        n == 1065252552699
        and n % 3 == 0
        and n % 9 == 3
        and inverse_seed(CANDIDATE, endpoint) is None
        and inverse_seed(SHORT, endpoint) == 133156569085,
    )
    checker.check(
        'wrong endpoint rejected by full shorter denominator',
        inverse_seed(SHORT, endpoint + 1) is None,
    )
    for parameter in (0, 1, 7):
        n = 4363787436027 + 9 * 2**39 * parameter
        m = 484865270667 + 2**39 * parameter
        endpoint = 6725508480632 + 3**27 * parameter
        check_join(
            checker,
            f'full-guard signed family {parameter}',
            n,
            m,
            endpoint,
            SOURCE,
            CANDIDATE,
        )
        checker.check(
            f'full source has no odd direct ancestor {parameter}',
            n % 3 == 0 and (2 * n - 1) % 3 != 0,
        )


def extraction_grid(checker: Checker) -> None:
    """Check the actual consumer, including cases where the longer word fails."""
    failures = []
    successes = 0
    words = {
        length: [''.join(bits) for bits in product('01', repeat=length)]
        for length in range(2, 8)
    }
    for n in range(2, 97):
        for length, candidates in words.items():
            source, endpoint = source_prefix(n, length)
            count, carry, _ = word_data(source)
            for candidate in candidates:
                p, cv, positions = word_data(candidate)
                if p != count + 2 or cv < carry or (cv - carry) % 3**count:
                    continue
                t = (cv - carry) // 3**count
                cut = positions[1] + 1
                head, suffix = candidate[:cut], candidate[cut:]
                head_carry = word_data(head)[1]
                y = inverse_seed(suffix, endpoint)
                path = None if y is None else actual_path(y, suffix)
                successes += 1
                if (
                    y is None
                    or path is None
                    or path[-1] != endpoint
                    or not 0 < y < n
                    or 2**cut * y != n - t + head_carry
                ):
                    failures.append((n, source, candidate))
    checker.check(
        'integer-tail extraction on the declared complete grid',
        successes > 0 and not failures,
        str(failures[:1]),
    )
    print(f'  extraction grid: {successes} qualifying candidates checked')


def residue_controls(checker: Checker) -> None:
    """Recompute the inherited invariant and the new terminal residue table."""
    # These pairs are (E,s), in that order, as the predecessor calculation shows.
    invariant = {(-2, -1), (-1, -2), (0, 0)}
    expected = {
        (1, (-2, -1)): {(-2, -1)},
        (1, (-1, -2)): set(),
        (1, (0, 0)): {(-1, -2), (0, 0)},
        (2, (-2, -1)): set(),
        (2, (-1, -2)): {(-2, -1)},
        (2, (0, 0)): {(-1, -2), (0, 0)},
    }
    for gap in (1, 2):
        union = set()
        for next_state in sorted(invariant):
            next_e, next_shift = next_state
            predecessors = set()
            for shift in range(-2, 3):
                u = 4 * (Fraction(2) ** shift - 1)
                e = (2**gap * next_e + u) / 3
                if e.denominator == 1 and gap + next_shift - shift >= 1:
                    predecessors.add((int(e), shift))
            checker.check(
                f'D=2 predecessor cell {gap} {next_state}',
                predecessors == expected[gap, next_state],
            )
            union.update(predecessors)
        checker.check(f'D=2 closed pullback at gap {gap}', union == invariant)
    numerators = [12 * Fraction(2) ** shift + 4 for shift in (-2, -1, 0)]
    checker.check(
        'fixed-zero one-insertion numerators and rejection',
        numerators == [7, 10, 16] and all(int(value) % 3 for value in numerators),
    )

    # For the new unbounded-shift proof, s-h is -1 or 0 at the terminal gap.
    terminal_cases = [(-1, 0), (-1, 1), (0, 1)]
    numerators = [
        3 * 2 ** (shift + 1) - 2 + 2 ** (offset + 1) for shift, offset in terminal_cases
    ]
    checker.check(
        'two-insertion nonnegative terminal table',
        numerators == [3, 5, 8]
        and [i for i, value in enumerate(numerators) if value % 3 == 0] == [0],
    )
    checker.check(
        'phase-one zero gap defeats every retained shift modulo three',
        all((3 * 2**shift - 2 + 4) % 3 != 0 for shift in (0, 1)),
    )


def padding_control(checker: Checker) -> None:
    """Check a complete named finite reduction of the padding theorem."""
    for exponent in range(1, 11):
        modulus = 3**exponent
        period = 2 * 3 ** (exponent - 1)
        checker.check(
            f'full order of two at 3^{exponent}',
            pow(2, period, modulus) == 1
            and pow(2, period // 2, modulus) != 1
            and (exponent == 1 or pow(2, period // 3, modulus) != 1),
        )
    source, endpoint = source_prefix(27, 20)
    count, cw, _ = word_data(source)
    candidate = '11' + source
    p, cv, _ = word_data(candidate)
    checker.check(
        'actual padding control satisfies every stated hypothesis',
        count >= 2
        and 2 * count >= 20
        and 2**count >= 27
        and p == count + 2
        and (cv - 4 * cw) == 5 * 3**count
        and inverse_seed(candidate, endpoint) is None,
    )
    failures = []
    # The proof excludes every ell>=O+4 by height. These are all remaining
    # positive ell, and 2^e<=27 bounds every actual smaller-seed prelude.
    for ell in range(1, count + 4):
        for leading in range((27).bit_length()):
            value = inverse_seed('1' * leading + candidate + '0' * ell, endpoint)
            if value is not None and 0 < value < 27:
                failures.append((ell, leading, value))
    checker.check(
        'complete residual padding/prelude box has no smaller seed',
        not failures,
        str(failures),
    )
    checker.check(
        'mod-three-only padding is not the first full conductor',
        pow(2, 2, 3) == 1 and pow(2, 2, 3**count) != 1,
    )


def positive_completions(checker: Checker) -> None:
    """Construct nine convergent positive lifts with all ternary phases."""
    word = '11011010'
    count, carry, _ = word_data(word)
    modulus = 3 ** (count + 2)
    period = 2 * 3 ** (count + 1)
    for phase in range(9):
        target = (carry + 3**count * phase) % modulus
        value = pow(2, len(word), modulus)
        exponent = None
        for b in range(period):
            if value == target:
                exponent = b
                break
            value = 2 * value % modulus
        if exponent is None:
            checker.check(f'positive completion phase {phase}', False)
            continue
        while exponent < 2 or 2 ** (len(word) + exponent) <= carry:
            exponent += period
        n = (2 ** (len(word) + exponent) - carry) // 3**count
        path = actual_path(n, word + '0' * exponent + '1010')
        checker.check(
            f'positive convergent realization at phase {phase}',
            n > 0
            and n % 9 == phase
            and path is not None
            and path[len(word)] == 2**exponent
            and path[-1] == 1,
        )


def formal_controls(checker: Checker) -> None:
    """Keep the periodic sign fences and the quadratic formal band visible."""
    for word, remainders, defects in (
        ('110', [Fraction(5), Fraction(7), Fraction(10)], [0, 0, 0]),
        (
            '1110',
            [Fraction(19, 11), Fraction(23, 11), Fraction(29, 11), Fraction(38, 11)],
            [2, -1, 1, -1],
        ),
    ):
        count, carry, _ = word_data(word)
        e = Fraction(carry, 3**count - 2 ** len(word))
        computed, charges = [], []
        for bit in word:
            b = int(bit)
            following = (3**b * e - b) / 2
            charges.append(
                2 * (following.numerator // following.denominator)
                - 3**b * (e.numerator // e.denominator)
                + b
            )
            computed.append(e)
            e = following
        checker.check(
            f'periodic real completion {word}',
            computed == remainders and charges == defects and e == remainders[0],
        )
    checker.check(
        '110 negative plus cycle and positive minus cycle',
        actual_path(-5, '110') == [-5, -7, -10, -5]
        and actual_path(5, '110', sign=-1) == [5, 7, 10, 5],
    )
    checker.check(
        'positive real completion is not a plus-map orbit',
        step(5) == 8 and step(5) != 7,
    )
    checker.check(
        '1110 rational affine cycle is not an integer seed',
        Fraction(-19, 11).denominator == 11,
    )

    clock = Fraction(1)
    depths = []
    good_band = True
    for j in range(256):
        if j >= 74:
            good_band &= Fraction((j + 2) ** 2, 2) < clock < 2 * (j + 2) ** 2
        depth = 2 if j < 74 or clock < (j + 2) ** 2 else 1
        depths.append(depth)
        clock *= Fraction(3**depth, 2 ** (depth + 1))
    checker.check(
        'quadratic formal band crossing and induction constants',
        9**73 < 8**73 * 75**2
        and 9**74 > 8**74 * 76**2
        and 8 * 77**2 < 9 * 76**2
        and 2 * 77**2 < 3 * 76**2,
    )
    checker.check(
        '256-block quadratic formal control',
        good_band
        and depths[:74] == [2] * 74
        and set(depths) == {1, 2}
        and all(5 * d + 2 - 3 * following >= 1 for d, following in pairwise(depths)),
    )


def main() -> int:
    """Run every declared check and propagate failure through the exit status."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    known_joins(checker)
    signed_family(checker)
    extraction_grid(checker)
    residue_controls(checker)
    padding_control(checker)
    positive_completions(checker)
    formal_controls(checker)
    check_inverse_efficiency(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
