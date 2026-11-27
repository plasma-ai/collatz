"""Finite applicability checks for the paired rational-base dictionary.

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/evidence/main.py

Uses Python integers and Fraction, the adjacent retained fixture, and tools.
Replays every shortcut step of the fixed eighteen-macro prefix; checks AFS
prefix orientation, finite real shadows, top/bottom successor and span
identities, and the Frougny--Klouda finite right converter. Unrestricted U
orbits and signed/quinary literal controls test the boundaries of the
dictionary. Runtime is normally below one second. No infinite orbit or
source theorem is certified by these finite checks. All checks survive -O.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

P, Q, R = 243, 128, 115
HERE = Path(__file__).resolve().parent


def require(condition: bool, label: str) -> None:
    """Reject a failed obligation, including in optimized Python."""
    if not condition:
        raise RuntimeError(label)


def bottom(n: int, p: int = P, q: int = Q) -> tuple[int, int]:
    """Return the ceiling successor and its canonical bottom digit."""
    nxt = (p * n + q - 1) // q
    return nxt, q * nxt - p * n


def top(n: int) -> tuple[int, int]:
    """Return the largest canonical successor and its digit."""
    digit = (-P * n) % Q
    if digit + Q < P:
        digit += Q
    return (P * n + digit) // Q, digit


def afs_lsf(n: int) -> list[int]:
    """Divide a nonnegative integer into AFS digits, least significant first."""
    digits = []
    while n:
        n, digit = divmod(Q * n, P)
        digits.append(digit)
    return digits


def standard_lsf(n: int) -> list[int]:
    """Expand a nonnegative integer with unscaled rational-base weights."""
    digits = []
    while n:
        digit = n % P
        n = Q * ((n - digit) // P)
        digits.append(digit)
    return digits


def convert_right(digits: list[int]) -> tuple[list[int], int]:
    """q(a+s)=p*s'+b, standard expansion to AFS expansion, LSF first."""
    state, output, maximum = 0, [], 0
    for digit in digits:
        state, b = divmod(Q * (digit + state), P)
        output.append(b)
        maximum = max(maximum, state)
    while state:
        state, b = divmod(Q * state, P)
        output.append(b)
        maximum = max(maximum, state)
    while output and output[-1] == 0:
        output.pop()
    require(maximum <= (P * Q) // R, 'finite converter carry bound')
    return output, maximum


def literal_macro(
    x: int,
    epsilon: int,
    multiplier: int = 3,
    offset: int = 1,
) -> tuple[int, list[int]]:
    """The two literal seven-step parity words, with every parity checked."""
    word = '1110110' if epsilon == 0 else '1101110'
    values = [x]
    for parity in word:
        require(x > 0 and x % 2 == int(parity), 'literal positive parity')
        x = (multiplier * x + offset) // 2 if parity == '1' else x // 2
        values.append(x)
    return x, values


def repeated_windows(states: list[int], digits: list[int]) -> int:
    """Check the divisibility of every matching pair of bounded-length windows."""
    matches = 0
    for length in range(1, min(8, len(digits)) + 1):
        for first in range(len(digits) - length + 1):
            for second in range(first + 1, len(digits) - length + 1):
                if digits[first : first + length] == digits[second : second + length]:
                    difference = states[second] - states[first]
                    require(
                        difference > 0 and difference % Q**length == 0,
                        'Dubickas equal-window divisibility',
                    )
                    matches += 1
    return matches


def finite_prefix() -> tuple[list[int], dict[str, object]]:
    """Replay the full retained macro history and its exact shadow identities."""
    fixture = json.loads((HERE / 'assets' / 'paired_prefix.json').read_text())
    bits = [int(c) for c in fixture['epsilon']]
    require(len(bits) == 18 and set(bits) == {0, 1}, 'complete fixture domain')
    v = int(fixture['v0'])
    x, y = 36 * v - 5, R * v - 9
    ys, shortcut, digits = [y], [x], []
    prefix = list(reversed(afs_lsf(y)))
    for epsilon in bits:
        xn, values = literal_macro(x, epsilon)
        numerator = P * v - 9 + epsilon
        require(numerator % Q == 0, 'integral normalized v transition')
        vn = numerator // Q
        yn, digit = bottom(y)
        require(xn == 36 * vn - 5, 'literal endpoint normalization')
        require(yn == R * vn - 9 and digit == R * epsilon, 'U dictionary')
        require(y % Q == (0 if epsilon == 0 else Q - 1), 'legal residue')
        require(y % R == 106 and yn % R == 106, 'fixed coset')
        prefix.append(digit)
        require(prefix == list(reversed(afs_lsf(yn))), 'AFS chronological prefix')
        shortcut.extend(values[1:])
        ys.append(yn)
        digits.append(digit)
        x, y, v = xn, yn, vn
    require(len(shortcut) == 127, 'all 126 shortcut transitions replayed')

    # This shadow has zero terminal error. It illustrates the exact finite
    # identities; the strict infinite bounds require the argument in the note.
    ratio = Fraction(P, Q)
    shadow = Fraction(ys[-1], 1) / ratio ** len(bits)
    errors = [shadow * ratio**j - value for j, value in enumerate(ys)]
    for j, epsilon in enumerate(bits):
        require(0 <= errors[j] < 1, 'finite shadow error')
        require(
            P * errors[j] == R * epsilon + Q * errors[j + 1], 'finite shadow recursion'
        )
        integer = (ys[j] + epsilon) // Q
        require(Q * integer == ys[j] + epsilon, 'nearest integer lift')
        near_error = shadow * ratio**j / Q - integer
        require(
            near_error == (errors[j] - epsilon) / Q, 'nearest integer shadow dictionary'
        )
        require(abs(near_error) <= Fraction(1, P), 'two-over-p torus band')
        fractional = shadow * ratio**j / R
        fractional -= fractional.numerator // fractional.denominator
        require(
            Fraction(106, R) <= fractional < Fraction(107, R),
            'congruence-induced real interval',
        )
    for j in range(len(bits) - 1):
        mj, mn = (ys[j] + bits[j]) // Q, (ys[j + 1] + bits[j + 1]) // Q
        require(
            Q * mn - P * mj == bits[j + 1] - bits[j], 'nearest integer carry alphabet'
        )
    matches = repeated_windows(ys, digits)
    require(matches > 0, 'nonvacuous equal-window check')
    return ys, {
        'macros': len(bits),
        'shortcut_steps': len(shortcut) - 1,
        'v0': fixture['v0'],
        'y0': str(ys[0]),
        'last_y': str(ys[-1]),
        'digits': digits,
        'equal_windows_checked': matches,
    }


def unrestricted_controls() -> tuple[list[int], list[dict[str, object]]]:
    """Check unrestricted bottom paths which escape the paired alphabet."""
    results, samples = [], []
    for seed in (4, 106, 10111):
        state, states, digits = seed, [seed], []
        prefix = list(reversed(afs_lsf(seed)))
        for _ in range(8):
            state, digit = bottom(state)
            digits.append(digit)
            states.append(state)
            prefix.append(digit)
            require(prefix == list(reversed(afs_lsf(state))), 'unrestricted AFS prefix')
        require(any(d not in (0, R) for d in digits), 'alphabet escape')
        repeated_windows(states, digits)
        if seed == 10111:
            ratio = Fraction(P, Q)
            shadow = Fraction(states[-1], 1) / ratio ** len(digits)
            fractions = [shadow * ratio**j / R for j in range(len(states))]
            fractions = [f - f.numerator // f.denominator for f in fractions]
            require(
                any(not Fraction(106, R) <= f < Fraction(107, R) for f in fractions),
                'escaped orbit does not retain real band',
            )
            require(states[2] % R != 106, 'escape also loses the retained coset')
        results.append({'seed': seed, 'states': states, 'digits': digits})
        samples.extend(states)
    require(
        results[0]['digits'] == [52, 104, 80, 19, 127, 61, 107, 69],
        'seed-four unrestricted fixture',
    )
    require(
        results[2]['digits'][:2] == [115, 76] and 10111 % R == 106,
        'same coset starts legally and escapes',
    )
    return samples, results


def successor_span_and_conversion(samples: list[int]) -> dict[str, int]:
    """Test the source constructions on paired and escaping integer states."""
    maximum = 0
    for seed in samples:
        converted, carry = convert_right(standard_lsf(seed))
        require(converted == afs_lsf(seed), 'finite FK converter preserves integer')
        maximum = max(maximum, carry)
        lo, hi, adjacent, difference = seed, seed, seed + 1, 0
        for _ in range(20):
            lo_next, low_digit = bottom(lo)
            hi_next, high_digit = top(hi)
            adjacent_next, adjacent_digit = bottom(adjacent)
            require(
                hi_next + 1 == adjacent_next and high_digit - R == adjacent_digit,
                'top to adjacent bottom successor identity',
            )
            span_digit = high_digit - low_digit
            difference_next = hi_next - lo_next
            require(-12 <= span_digit <= 242, 'span alphabet')
            require(
                Q * difference_next == P * difference + span_digit,
                'span path transition',
            )
            lo, hi, adjacent, difference = (
                lo_next,
                hi_next,
                adjacent_next,
                difference_next,
            )
    return {
        'integer_inputs': len(samples),
        'steps_per_span': 20,
        'maximum_converter_carry': maximum,
    }


def affine_lift(bits: list[int], p: int, constant: int) -> int:
    """q*v'=p*v+constant+epsilon, retaining one full finite source."""
    a, b, denominator = 1, 0, 1
    for epsilon in bits:
        a, b = p * a, p * b + denominator * (constant + epsilon)
        denominator *= Q
    v = (-b * pow(a, -1, denominator)) % denominator
    return v or denominator


def signed_and_quinary_controls() -> dict[str, list[int]]:
    """Replay the same parity words for signed and quinary finite controls."""
    # Reflection of a positive 3x+1 finite cylinder gives the minus version;
    # add a full cylinder modulus to keep all signed states positive.
    bits = [0, 1, 1, 0]
    vp = affine_lift(bits, P, -9)
    v = Q ** len(bits) - vp
    require(v > 0, 'positive minus source')
    minus_states = []
    for epsilon in bits:
        x, y = 36 * v + 5, R * v + 9
        xn, _ = literal_macro(x, epsilon, offset=-1)
        numerator = P * v + 9 - epsilon
        require(numerator % Q == 0, 'minus integer transition')
        vn = numerator // Q
        yn = R * vn + 9
        require(
            xn == 36 * vn + 5 and Q * yn == P * y - R * epsilon, 'minus normalization'
        )
        require(yn == P * y // Q and y % Q == epsilon, 'minus floor map and residues')
        minus_states.append(x)
        v = vn
    cycle = [5]
    for _ in range(3):
        x = cycle[-1]
        cycle.append((3 * x - 1) // 2 if x % 2 else x // 2)
    require(cycle == [5, 7, 10, 5], 'positive minus control cycle')

    p5, r5 = 3125, 2997
    v = affine_lift(bits, p5, 880)
    quinary_states, corrections = [], []
    for epsilon in bits:
        x, y = 100 * v + 29, r5 * v + 880
        xn, _ = literal_macro(x, epsilon, multiplier=5)
        numerator = p5 * v + 880 + epsilon
        require(numerator % Q == 0, 'quinary integer transition')
        vn = numerator // Q
        yn = r5 * vn + 880
        require(
            Q * xn == p5 * x + 1087 + 100 * epsilon,
            'quinary literal affine coefficient',
        )
        require(
            xn == 100 * vn + 29 and Q * yn == p5 * y + r5 * epsilon,
            'quinary normalization',
        )
        ceiling, digit = bottom(y, p=p5)
        require(
            yn == ceiling + 23 * epsilon and digit == 53 * epsilon,
            'quinary macro differs from ceiling map',
        )
        quinary_states.append(x)
        corrections.append(yn - ceiling)
        v = vn
    return {
        'minus_prefix': minus_states,
        'minus_cycle': cycle,
        'quinary_prefix': quinary_states,
        'quinary_ceiling_corrections': corrections,
    }


def main() -> int:
    """Run all finite obligations and return the shared checker's exit status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker, report = Checker(), {}
    try:
        paired, report['paired'] = finite_prefix()
        other, report['unrestricted'] = unrestricted_controls()
        report['successor_span_conversion'] = successor_span_and_conversion(
            paired + other
        )
        report['controls'] = signed_and_quinary_controls()
        checker.check(
            'literal prefixes, real shadows, AFS orientation, successor/span, converter and controls',
            True,
        )
    except Exception as error:
        checker.check(
            'finite applicability obligations',
            False,
            f'{type(error).__name__}: {error}',
        )
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'applicability.json').write_text(json.dumps(report, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
