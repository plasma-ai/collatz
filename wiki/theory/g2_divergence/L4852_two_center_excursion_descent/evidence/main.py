"""Exact finite controls for L4852; the infinite argument is in _proof.md.

From the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L4852_two_center_excursion_descent/evidence/main.py

Full and --quick run the same small exact computation, normally a few seconds.
Check all eight affine identities, all four original acquisition formulas,
the expanded finite state bank and 64 literal positive finite pairs. The
unchanged bridge is also checked to fail for 3x-1 and 5x+1. These tests supply
no infinite integer realization and no independent review. They use only
Python integers, Fraction, and the repository's Checker. Inputs are defined
below; no external assets, caches or private paths are required.
"""

import sys
from fractions import Fraction as Fr

from tools import Checker, evidence_parser

A = (Fr(17, 36), Fr(-95, 36))
Z = (Fr(17, 4), Fr(0))
P = (Fr(17, 12), Fr(5, 12))
E, EV = '110000010', '100011101'
R, RV = '001111110110', '111101000010'
F, FV = '1110000101', '0100111110'
U, UV = '110000110111011110', '010111110100110100'
EDGES = (
    (A, '110', '110', A), (A, '1110', '0111', A),
    (A, E, EV, Z), (Z, '0', '0', Z), (Z, R, RV, A),
    (A, F, FV, P), (P, '1', '1', P), (P, U, UV, A),
)
ACQUISITIONS = (
    (Fr(17, 32), Fr(-75, 32), 3, A, '110'),
    (Fr(51, 64), Fr(-133, 64), 4, A, '1110'),
    (Fr(459, 2048), Fr(2431, 2048), 9, Z, E),
    (Fr(1377, 4096), Fr(7753, 4096), 10, P, F),
)


def coefficients(word, multiplier=3, sign=1):
    """Directly compose the indicated affine branches."""
    slope, offset = Fr(1), Fr(0)
    for bit in word:
        e = int(bit)
        slope = multiplier**e * slope / 2
        offset = (multiplier**e * offset + e * sign) / 2
    return slope, offset


def compose(left, right):
    return left[0] * right[0], left[0] * right[1] + left[1]


def next_state(state, input_bit, output_bit):
    a, b = state
    e, f = int(input_bit), int(output_bit)
    aa = a * Fr(3)**(f - e)
    return aa, (3**f * b + f - aa * e) / 2


def finite_lift(word):
    a, b = coefficients(word)
    length = len(word)
    odd_multiplier = int(a * 2**length)
    carry = int(b * 2**length)
    residue = -carry * pow(odd_multiplier, -1, 2**length) % 2**length
    return residue or 2**length


def replay(value, word):
    for bit in word:
        if value <= 0 or value % 2 != int(bit):
            raise ValueError('nonpositive value or wrong literal parity')
        value = value // 2 if value % 2 == 0 else (3 * value + 1) // 2
    return value


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        bank = set()
        for start, word, output, end in EDGES:
            checks.check(f'affine identity {word}/{output}',
                         len(word) == len(output)
                         and compose(coefficients(output), start)
                         == compose(end, coefficients(word)))
            state = start
            bank.add(state)
            for e, f in zip(word, output):
                state = next_state(state, e, f)
                bank.add(state)
            checks.check(f'expanded transition {word}/{output}', state == end)
        checks.check('finite positive bank and exact slope range',
                     len(bank) == 47 and min(a for a, _ in bank) == Fr(17, 324)
                     and max(a for a, _ in bank) == Fr(153, 4))
        for a, b, cut, center, word in ACQUISITIONS:
            checks.check(f'complete original acquisition after {word}',
                         cut == len(word) and (a, b) == compose(center, coefficients(word)))
        cases = 0
        for gap in (0, 1, 7, 53):
            for run in (0, 1, 11, 47):
                tokens = [('110', '110'), ('1110', '0111'),
                          (E + '0' * gap + R, EV + '0' * gap + RV),
                          (F + '1' * run + U, FV + '1' * run + UV)]
                for first in range(4):
                    second = [('110', '110'), ('1110', '0111'),
                              (E + '0' * (gap + 1) + R, EV + '0' * (gap + 1) + RV),
                              (F + '1' * (run + 2) + U, FV + '1' * (run + 2) + UV)]
                    sequence = [tokens[first]] + tokens + second[::-1]
                    word = ''.join(w for w, _ in sequence) + '11'
                    n = finite_lift(word)
                    a, b, cut, center, _ = ACQUISITIONS[first]
                    m = a * n + b
                    if m.denominator != 1 or not 0 < m < n:
                        raise ValueError('original-source positivity, integrality or descent failed')
                    input_tail = replay(n, word[:cut])
                    if m != center[0] * input_tail + center[1]:
                        raise ValueError('paid source does not equal its claimed affine state')
                    output = ''.join(v for _, v in sequence)[cut:]
                    output_end = replay(int(m), output)
                    input_end = replay(n, word[:-2])
                    if output_end != A[0] * input_end + A[1]:
                        raise ValueError('literal output endpoint does not match the A-state')
                    cases += 1
        checks.check('all 64 guarded ordinary finite pairs replay', cases == 64)
        differences = []
        for multiplier, sign in ((3, -1), (5, 1)):
            left = compose(coefficients(EV, multiplier, sign), A)
            right = compose(Z, coefficients(E, multiplier, sign))
            differences.append(tuple(x - y for x, y in zip(left, right)))
        checks.check('unchanged signed and quinary bridges fail exactly',
                     differences == [(Fr(0), Fr(-2565, 1024)),
                                     (Fr(2125, 1152), Fr(-88889, 9216))])
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact controls finish without an arithmetic failure', False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
