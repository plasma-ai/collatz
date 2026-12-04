"""Check orbit-point divisibility, dense-factor scope and signed controls.

From the repository root:
cd wiki/theory/models_computation/pair_trace/L6050_orbit_point_repetition
uv run --no-sync python -O evidence/main.py
Full and quick modes run the same deterministic finite checks.
Normally under one minute and below 1 GiB. No cached output is read.
Infinite statements rely on the owning proof, not this finite domain.
"""

from __future__ import annotations

import json
from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def affine(word, a=3, b=1):
    p, c, two = 1, 0, 1
    for bit in word:
        if bit == '1':
            p, c = a * p, a * c + b * two
        two *= 2
    return p, c, two


def orbit(n, steps, a=3, b=1):
    states, word = [n], []
    for _ in range(steps):
        bit = n % 2
        word.append(str(bit))
        n = (a * n + b) // 2 if bit else n // 2
        states.append(n)
    return states, ''.join(word)


def orb_checks():
    result = {}
    for a, b in ((3, 1), (3, -1), (5, 1)):
        checked = exempt = backward = 0
        for n in range(1, 256):
            states, word = orbit(n, 90, a, b)
            for t in range(60):
                for ell in range(1, 15):
                    m = ell
                    while t + m < len(word) and word[t + m] == word[t + m - ell]:
                        m += 1
                    if m == ell:
                        continue
                    p, c, two = affine(word[t : t + ell], a, b)
                    d = p - two
                    value = d * states[t] + c
                    checked += 1
                    require(value % 2**m == 0, 'forward ORB divisibility')
                    if value == 0:
                        exempt += 1
                    else:
                        require(abs(value) >= 2**m, 'forward ORB size')
                    if p > 1:
                        r = m // ell
                        endpoint_value = d * states[t + r * ell] + c
                        require(
                            endpoint_value % p**r == 0, 'backward ORB full prime power'
                        )
                        backward += 1
        result[f'{a}x{b:+d}'] = dict(forward=checked, exempt=exempt, backward=backward)
    u = '011' * 6 + '0'
    p, c, two = affine(u)
    require(
        p > two and F(c, p - two) > 10 and F(c, p) < 10,
        'arbitrary dense factor does not have periodic shadow at most ten',
    )
    result['dense_factor_shadow_correction'] = dict(
        word=u, D=p - two, C=c, psi=str(F(c, p)), fixed_shadow=str(F(c, p - two))
    )
    return result


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    result = orb_checks()
    checker.check(
        'three multiplier/sign controls and dense-factor exception', len(result) == 4
    )
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
