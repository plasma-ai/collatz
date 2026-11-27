"""Exact finite certificates for L4854's four paid bad envelopes.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4854_joint_paid_phase_obstruction/evidence/main.py

Full and --quick run the same checks, normally a few seconds. Inputs below
give one rational shadow, its eventual cycle, four rational affine original
sources and their exact pole words. Six ordinary finite lifts test literal
joint bursts. Three symbolic power-of-two completions certify positive
convergent original integers, with residue zero modulo three, without
allocating their very large binary expansions. Each completion is verified
by its defining modular equation and exact affine word; no cached output
or external asset is used. The proof carries the all-parameter conclusion.
"""

import sys
from fractions import Fraction as Fr

from tools import Checker, evidence_parser

ROOT = Fr(-295171, 19683)
ENTRY = '11111011100011111100'
PERIOD = '11000111101'
GUARD = '11000'
MAPS = (
    ('P', Fr(17, 32), Fr(-15, 32), '001011111110010'),
    ('Q', Fr(51, 64), Fr(-173, 64), '00100111110110'),
    ('R', Fr(51, 64), Fr(-493, 64), '11110111001100010000'),
    ('C', Fr(17, 64), Fr(-271, 64), '011101101110010100'),
)


def require(test, message):
    if not test:
        raise ValueError(message)


def coefficients(word):
    odd, carry = 0, 0
    for index, e in enumerate(word):
        if e == '1':
            odd += 1
            carry = 3 * carry + 2**index
    return odd, carry


def replay(x, word, positive=False):
    for digit in word:
        e = int(digit)
        if isinstance(x, Fr):
            require(x.denominator % 2 == 1 and x.numerator % 2 == e,
                    'wrong rational parity')
        else:
            require(x % 2 == e, 'wrong ordinary parity')
        require(not positive or x > 0, 'nonpositive ordinary value')
        x = (3*x + 1)/2 if e else x/2
    return x


def integer_replay(x, word):
    for digit in word:
        e = int(digit)
        require(x > 0 and x % 2 == e, 'wrong positive integer parity')
        x = (3*x + 1)//2 if e else x//2
    return x


def lift(word):
    weight, carry = coefficients(word)
    modulus = 2**len(word)
    return (-carry * pow(3**weight, -1, modulus) % modulus) + modulus


def log2_mod_power3(target, exponent):
    answer = 0 if target % 3 == 1 else 1
    for k in range(1, exponent):
        modulus, order = 3**(k+1), 2*3**(k-1)
        for digit in range(3):
            candidate = answer + digit*order
            if pow(2, candidate, modulus) == target % modulus:
                answer = candidate
                break
        else:
            raise ValueError('discrete-log lift has no ternary digit')
    return answer


def completion_certificate(word):
    """Certify n=(2^(M+q)-C)/3^s, n=0 mod 3, without expanding it."""
    s, carry = coefficients(word)
    length, modulus = len(word), 3**(s+1)
    target = carry * pow(2**length, -1, modulus) % modulus
    q = log2_mod_power3(target, s+1)
    order = 2*3**s
    while q < 1 or length + q <= (carry + 31*3**s).bit_length():
        q += order
    require(pow(2, length+q, modulus) == carry % modulus,
            'completion does not give an ordinary source divisible by three')
    require(length+q > (carry + 31*3**s).bit_length(),
            'symbolic source is not proved larger than 31')
    # The defining equation 3^s*n+C=2^(M+q) now proves both literal
    # word membership and the terminal power of two. No full expansion is used.
    return q


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        checks.check('input shadow reaches the stated negative cycle',
                     replay(ROOT, ENTRY) == -61 and replay(Fr(-61), PERIOD) == -61)
        checks.check('cycle growth is 2187/2048',
                     coefficients(PERIOD)[0] == 7 and len(PERIOD) == 11)
        for name, a, b, pole_word in MAPS:
            checks.check(f'original {name} reaches the odd fixed point on its shadow',
                         replay(a*ROOT+b, pole_word) == -1)
        for r in (1, 2, 5, 17, 64, 257):
            word = ENTRY + PERIOD*r + GUARD
            length = len(word)
            n = lift(word)
            integer_replay(n, word)
            p = Fr(1)
            for e in word:
                p *= Fr(3 if e == '1' else 1, 2)
                require(p >= 1, 'input prefix has a homogeneous descent')
            for name, a, b, pole_word in MAPS:
                m = a*n+b
                require(m.denominator == 1 and 0 < m < n, f'{name} not originally paid')
                h = a.denominator.bit_length()-1
                require(a.denominator == 2**h, 'non-dyadic original coefficient')
                burst = length-h-len(pole_word)
                require(burst >= 0, 'insufficient finite guard')
                integer_replay(int(m), pole_word + '1'*burst)
                require(3*burst-2*len(pole_word) >= 33*r-43,
                        'stated common envelope lower bound failed')
        checks.check('six fixed positive sources replay all four original bursts', True)
        qs = []
        for r in (2, 3, 7):
            word = ENTRY + PERIOD*r + GUARD
            qs.append(completion_certificate(word))
            depths = [0]*len(word)
            for i in range(len(word)-1, -1, -1):
                depths[i] = 0 if word[i] == '0' else 1 + (depths[i+1] if i+1 < len(word) else 0)
            require(max(3*d-2*i for i, d in enumerate(depths)) == 15,
                    'full input envelope certificate failed before the zero tail')
        checks.check('three symbolic convergent completions have full input envelope 15', True)
        checks.check('original residue also fixes the valuation-normalized choice',
                     (17*0+49) % 3 != 0)
        # One nonlocal phase repair, including every original input step.
        center = Fr(17, 32*3**5), Fr(17*61, 32*3**5)-17
        s, carry = coefficients(ENTRY)
        acquired = (center[0]*Fr(3**s, 2**len(ENTRY)),
                    center[0]*Fr(carry, 2**len(ENTRY))+center[1])
        expected = Fr(17*19683, 2**25), Fr(17*295171, 2**25)-17
        checks.check('maximal ternary payment retains the complete twenty-step prefix',
                     acquired == expected)
        print('Symbolic zero-tail lengths for r=2,3,7:', qs)
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact controls finish without arithmetic failure', False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
