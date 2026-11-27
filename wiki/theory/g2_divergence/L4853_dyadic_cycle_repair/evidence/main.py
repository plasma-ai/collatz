"""Exact evidence for L4853's dyadic centers and its paid escape repair.

Run from the repository root:
uv run --no-sync python wiki/theory/g2_divergence/L4853_dyadic_cycle_repair/evidence/main.py

Full and --quick perform the same small computation, normally a few seconds.
The inputs below specify nine paired transitions, four original acquisitions,
192 finite ordinary paths, six paid escape prefixes and two explicitly
convergent input completions. Integer and Fraction arithmetic reconstructs
all checks. No search output, cache, external file or infinite ordinary
realization is a premise. The proof supplies the infinite conditional result.
"""

import sys
from fractions import Fraction as Fr

from tools import Checker, evidence_parser

P = (Fr(17, 32), Fr(-15, 32))
Z = (Fr(17, 32), Fr(0))
Q = (Fr(17, 32), Fr(-95, 32))
J, JV = '11111000011000001', '01001111100110000'
K, KV = '0000010101', '1010000100'
H, HV = '111110000000000111111', '010000111111001011010'
L, LV = '000001101111', '110100011010'
E, EV = '111100010', '101010110'
F, FV = '11110100', '01011011'
W, WV = '111100', '110110'
EDGES = (
    (P, '1', '1', P), (P, J, JV, Z), (P, H, HV, Q),
    (Z, '0', '0', Z), (Z, K, KV, P), (Z, L, LV, Q),
    (Q, W, WV, Q), (Q, E, EV, P), (Q, F, FV, Z),
)


def coefficients(word, multiplier=3, sign=1):
    a, b = Fr(1), Fr(0)
    for bit in word:
        e = int(bit)
        a, b = multiplier**e * a / 2, (multiplier**e * b + sign * e) / 2
    return a, b


def compose(left, right):
    return left[0] * right[0], left[0] * right[1] + left[1]


def value(state, x):
    return state[0] * x + state[1]


def require(test, message):
    if not test:
        raise ValueError(message)


def next_state(state, e, f):
    e, f = int(e), int(f)
    a, b = state
    aa = a * Fr(3)**(f - e)
    return aa, (3**f * b + f - aa * e) / 2


def lift(word):
    a, b = coefficients(word)
    modulus = 2**len(word)
    rho = -int(b * modulus) * pow(int(a * modulus), -1, modulus) % modulus
    return rho + modulus


def replay(x, word):
    for e in word:
        require(x > 0 and x % 2 == int(e), 'nonpositive source or wrong literal parity')
        x = x // 2 if x % 2 == 0 else (3*x + 1) // 2
    return x


def log2_mod_power3(target, exponent):
    """Lift a discrete logarithm modulo 3, then one ternary digit at a time."""
    answer = 0 if target % 3 == 1 else 1
    for k in range(1, exponent):
        modulus, order = 3**(k + 1), 2 * 3**(k - 1)
        for digit in range(3):
            candidate = answer + digit * order
            if pow(2, candidate, modulus) == target % modulus:
                answer = candidate
                break
        else:
            raise ValueError('primitive-root logarithm lift failed')
    require(pow(2, answer, 3**exponent) == target % 3**exponent,
            'wrong final discrete logarithm')
    return answer


def convergent_lift(word):
    a, b = coefficients(word)
    length, weight = len(word), word.count('1')
    carry = int(b * 2**length)
    modulus = 3**weight
    target = carry * pow(2**length, -1, modulus) % modulus
    q = log2_mod_power3(target, weight)
    order = 2 * 3**(weight - 1)
    while q < 1 or length + q <= carry.bit_length():
        q += order
    n = (2**(length + q) - carry) // modulus
    require(n > 0 and 3**weight * n + carry == 2**(length + q),
            'ordinary convergent completion failed')
    require(replay(n, word) == 2**q, 'terminal power of two not reached')
    return n, q


def check_escape(n, r):
    prefix = '1' + W*r + '11110'
    replay(n, prefix)
    m, q = value(P, n), Fr(51*n - 173, 64)
    require(m.denominator == q.denominator == 1 and 0 < m < n and 0 < q < n,
            'escape sources not integral, positive and originally paid')
    x = replay(n, '1')
    require(m % 2 == 0, 'original pole output should start even')
    y = replay(int(m), '0' + '1'*(6*r))
    z = replay(int(q), WV*r)
    x = replay(x, W*r)
    require(z == value(Q, x), 'repair endpoint did not remain at Q')
    require(y + 1 == Fr(9**r * (17*x + 65), 96), 'wrong expanding-pole endpoint')
    product = Fr(1)
    for bit in prefix:
        product *= Fr(3 if bit == '1' else 1, 2)
        require(product >= 1, 'escape prefix has a homogeneous descent')


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    try:
        bank = set()
        for start, word, output, end in EDGES:
            checks.check(f'identity {word}/{output}', len(word) == len(output)
                         and compose(coefficients(output), start)
                         == compose(end, coefficients(word)))
            state = start
            bank.add(state)
            for e, f in zip(word, output):
                state = next_state(state, e, f)
                bank.add(state)
            checks.check(f'expanded path {word}/{output}', state == end)
        checks.check('finite positive affine bank', all(a > 0 for a, _ in bank))
        checks.check('one-step Q entry includes original prefix',
                     compose(Q, coefficients('1')) == (Fr(51, 64), Fr(-173, 64)))
        cases = 0
        for run in (0, 1, 17, 63):
            for gap in (0, 1, 19, 71):
                for cycles in (0, 1, 11):
                    path = [('1'*run, '1'*run), (J, JV), ('0'*gap, '0'*gap),
                            (L, LV), (W*cycles, WV*cycles), (F, FV),
                            ('0'*(gap+1), '0'*(gap+1)), (K, KV), (H, HV),
                            (W*(cycles+1), WV*(cycles+1)), (E, EV),
                            ('1'*(run+2), '1'*(run+2))]
                    base = ''.join(w for w, _ in path)
                    output_base = ''.join(v for _, v in path)
                    acquisitions = [(P, '', '', 0), (Z, K, KV, 0),
                                    (Q, E, EV, 0), (Q, '1'+E, EV, 1)]
                    for state, before, out_before, cut in acquisitions:
                        word = before + base + '11111'
                        n = lift(word)
                        x_cut = replay(n, word[:cut])
                        m = value(state, x_cut)
                        require(m.denominator == 1 and 0 < m < n,
                                'complete original-source payment failed')
                        y_end = replay(int(m), out_before + output_base)
                        x_end = replay(n, word[:-5])
                        require(y_end == value(P, x_end), 'wrong final P relation')
                        cases += 1
        checks.check('192 guarded ordinary paths with four original entries', cases == 192)
        for r in (1, 2, 5, 17, 64, 257):
            check_escape(lift('1' + W*r + '11110'), r)
        checks.check('six paid escape prefixes and their repaired companions', True)
        completions = []
        for r in (1, 2):
            word = '1' + W*r + '11110'
            n, q = convergent_lift(word)
            check_escape(n, r)
            require(max(map(len, word.split('0'))) == 5, 'input depth bound failed')
            completions.append((r, q, n.bit_length()))
        checks.check('two convergent inputs with full depth bound five', len(completions) == 2)
        differences = []
        for multiplier, sign in ((3, -1), (5, 1)):
            left = compose(coefficients(WV, multiplier, sign), Q)
            right = compose(Q, coefficients(W, multiplier, sign))
            differences.append(tuple(x - y for x, y in zip(left, right)))
        checks.check('cycle repair fails for both unchanged cousins',
                     all(residual != (0, 0) for residual in differences))
        print(f'Expanded bank: {len(bank)} states; slopes '
              f'{min(a for a, _ in bank)} to {max(a for a, _ in bank)}')
        print(f'Convergent completions (r, zero tail, source bits): {completions}')
        print(f'Signed and quinary residuals: {differences}')
    except (ArithmeticError, RuntimeError, TypeError, ValueError) as error:
        checks.check('exact evidence finishes without arithmetic failure', False, str(error))
    return checks.finish()


if __name__ == '__main__':
    sys.exit(main())
