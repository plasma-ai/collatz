"""Periodic zero-source residue and extra-input controls for L10135.

Checks words 0,1,01,001,011,00011,0011011 at 1,2,3,5 laps; actual ordinary source congruences and complete prescribed rows; exact extra matching counts and residue updates; the positive 0-to-000 lift; and changed-constant fixed-point and carry-0,1,2 controls.
Exact integer/rational arithmetic; floating logarithms are descriptive only.
Default and --quick have identical finite coverage. No output files are written."""
from tools import Checker, evidence_parser
evidence_parser('Periodic zero-source residue and extra-input controls for L10135.').parse_args()
CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from fractions import Fraction as F
from math import gcd
import json
K = 1551848006402113504948370330097145984603738386486617026684794267558205
N_SOURCE = 11839660693375499763094865902530833059878748532867040171455559530
A, B = (3 ** 266, 2 ** 422)
require(3 * B < 4 * A and 5 * A < 4 * B, '3 * B < 4 * A and 5 * A < 4 * B')
require(K < min(B - A, 3 * A - 2 * B), 'K < min(B - A, 3 * A - 2 * B)')

def v2(n):
    require(n > 0, 'n > 0')
    return (n & -n).bit_length() - 1

def cls2(future, constant):
    r, exponent = (1 << future[-1], future[-1] + 1)
    for s in reversed(future[:-1]):
        r = (r - constant) * pow(3, -(s - 156), 1 << exponent) % (1 << exponent) << s
        exponent += s
    return (r, 1 << exponent)

def context(word, constant):
    j = len(word) // 2
    r2, m2 = cls2(word[j:], constant)
    r3, m3 = (constant % A, A)
    for s in word[:j]:
        m3 *= 3 ** (s - 156)
        r3 = (constant + 3 ** (s - 156) * r3 * pow(2, -s, m3)) % m3
    return (r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3), m2 * m3)

def cycle(word, constant):
    P, Q, S = (1, 1, 0)
    for bit in word:
        a, b = (3 ** (266 + bit), 2 ** (422 + bit))
        S = a * S + b * Q
        P *= a
        Q *= b
    z = F(constant * S, Q - P)
    return (P, Q, z)

def check(word, laps, constant=K):
    m = len(word)
    j = laps * m - 1
    window = tuple((422 + word[i % m] for i in range(-j, j + 1)))
    rho, M = context(window, constant)
    require(0 < rho < M, '0 < rho < M')
    P, Q, z0 = cycle(word, constant)
    p, q = (z0.numerator, z0.denominator)
    require(M == 2 * (P * Q) ** laps // 3 ** word[0], 'M == 2 * (P * Q) ** laps // 3 ** word[0]')
    k, rem = divmod(q * rho - p, M)
    require(rem == 0, 'rem == 0')
    require(k == -p * pow(M, -1, q) % q if q > 1 else k == 0, 'k == -p * pow(M, -1, q) % q if q > 1 else k == 0')
    require(0 <= k < q, '0 <= k < q')
    current = rho
    for index in range(laps * m):
        bit = word[index % m]
        s = 422 + bit
        require(v2(current) == s, 'v2(current) == s')
        if constant == K:
            raw, rem = divmod((current >> 17) - N_SOURCE, 3 ** 82)
            require(current % 2 ** 17 == rem == 0 and raw > 0 and (raw % 243 == 2), 'current % 2 ** 17 == rem == 0 and raw > 0 and (raw % 243 == 2)')
        current = 3 ** (s - 156) * (current >> s) + constant
    predicted = F(p + 2 * P ** (2 * laps) // 3 ** word[0] * k, q)
    require(predicted == current, 'predicted == current')
    extra = v2(current)
    require((extra == 422 + word[0]) == (k % 2 ** (422 + word[0]) == 0), '(extra == 422 + word[0]) == (k % 2 ** (422 + word[0]) == 0)')
    next_carry = None
    if extra == 422 + word[0]:
        next_window = tuple((422 + word[i % m] for i in range(-j + 1, j + 2)))
        nr, nm = context(next_window, constant)
        actual_next = 3 ** (266 + word[0]) * (rho >> 422 + word[0]) + constant
        next_carry, rem = divmod(actual_next - nr, nm)
        require(rem == 0 and next_carry >= 0, 'rem == 0 and next_carry >= 0')
        require(next_carry == 3 ** (266 + word[1 % m]) * k // (2 ** (422 + word[0]) * q), 'next_carry == 3 ** (266 + word[1 % m]) * k // (2 ** (422 + word[0]) * q)')
    if k:
        require(q < Q, 'q < Q')
        require((extra in (422, 423)) <= (k % 2 ** 421 == 0), '(extra in (422, 423)) <= (k % 2 ** 421 == 0)')
        budget = v2(k)
        predicted_matching = 0
        for bit in word:
            if budget < 422 + bit:
                break
            budget -= 422 + bit
            predicted_matching += 1
        matching = 0
        while matching < m and v2(current) == 422 + word[matching % m]:
            s = 422 + word[matching % m]
            current = 3 ** (s - 156) * (current >> s) + constant
            matching += 1
        require(matching == predicted_matching < m, 'matching == predicted_matching < m')
    else:
        matching = None
    _, Mnext = context(tuple((422 + word[i % m] for i in range(-j - m, j + m + 1))), constant)
    require(Mnext == M * P * Q, 'Mnext == M * P * Q')
    knext = -p * pow(Mnext, -1, q) % q if q > 1 else 0
    require(knext == k * pow(P * Q, -1, q) % q if q > 1 else knext == 0, 'knext == k * pow(P * Q, -1, q) % q if q > 1 else knext == 0')
    if len(word) == 1 and constant == K:
        require(q < 2 ** 421 and 1 <= k < 2 ** 421 and (extra <= 421), 'q < 2 ** 421 and 1 <= k < 2 ** 421 and (extra <= 421)')
    return {'word': ''.join(map(str, word)), 'laps': laps, 'radius': j, 'denominator_bits': q.bit_length(), 'k_bits': k.bit_length(), 'rho_bits': rho.bit_length(), 'extra_valuation': extra, 'extra_periodic_matches': matching, 'next_full_context_carry': next_carry, 'same_letter_extra': extra == 422 + word[0]}
if __name__ == '__main__':
    rows = [check(tuple(map(int, word)), laps) for word in ('0', '1', '01', '001', '011', '00011', '0011011') for laps in (1, 2, 3, 5)]
    r0, m0 = context((422,), K)
    r1, m1 = context((422, 422, 422), K)
    lift, rem = divmod(r1 - r0, m0)
    require(rem == 0 and lift > 0 and (lift.bit_length() == 844), 'rem == 0 and lift > 0 and (lift.bit_length() == 844)')
    control = [check((0,), laps, B - A) for laps in (1, 2, 3)]
    require(all((row['same_letter_extra'] for row in control)), "all((row['same_letter_extra'] for row in control))")
    P, Q = (3 * A * A, 2 * B * B)
    D, S = (Q - P, B * (3 * A + 2 * B))
    M = 2 * P * Q
    edges = []
    for expected_carry, valuation in enumerate((422, D.bit_length() - 2, D.bit_length() - 1)):
        prescribed_k = 2 ** valuation
        alternate = -prescribed_k * M * pow(S, -1, D) % D
        if alternate % 2 == 0:
            alternate += D
        require(0 < alternate < 2 * D and alternate % 2 == 1, '0 < alternate < 2 * D and alternate % 2 == 1')
        edge = check((0, 1), 1, alternate)
        require(edge['extra_periodic_matches'] == 1, "edge['extra_periodic_matches'] == 1")
        require(edge['next_full_context_carry'] == expected_carry, "edge['next_full_context_carry'] == expected_carry")
        edges.append(edge)
raise SystemExit(CHECKER.finish())
