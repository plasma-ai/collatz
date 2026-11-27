"""Exact positive near-cell source and structural all-root context repair.

From repository root:
uv run --no-sync python -O wiki/research/g0_cycles/full_u_weighted_selection/evidence/context_controls/main.py

Reads assets/near_source.json: literal U anticycle, loop distribution, full
physical word, selected pair and scalar bound. Reconstructs both full
conductors, every physical phase, height and U, primitivity, missing S and
two context certificates. Exact gmpy2 integers/rationals; under a minute,
1 GiB, no writes. One rational control, not an ordinary source or census.
"""

import json
from pathlib import Path

import gmpy2 as g

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise ValueError(label)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    need(2**1054 < 3**665, 'the proposed smaller near cell has negative D')
    raw = json.loads((HERE/'assets/near_source.json').read_text())
    t, a = raw['t'], raw['a']
    base, base_alpha = [tuple(s) for s in raw['states']], raw['alpha']
    need((t, a) == (15601, 24727) and 3**t < 2**a < 4**t,
         'exact positive replacement half cell')
    need(len(base) == 8 and len(base_alpha) == 7 and sum(base_alpha) == 13,
         'complete seven-edge anticycle input')
    need(base[0] == (3, 7) and base[-1] == (-3, -7), 'reflected anticycle endpoints')
    repeats, loops = raw['repeats'], raw['loops']
    need((repeats, loops) == (1521, 4954), 'exact repetition and fixed-loop counts')
    states, alpha = [base[0]], []
    for k in range(repeats):
        sign = (-1)**k
        need(states[-1] == tuple(sign*z for z in base[0]), 'path concatenation endpoint')
        ones = (k+1)*loops//repeats-k*loops//repeats
        states.extend([states[-1]]*ones)
        alpha.extend([1]*ones)
        states.extend(tuple(sign*z for z in st) for st in base[1:])
        alpha.extend(base_alpha)
    need(states[-1] == tuple(-z for z in states[0]), 'full antiperiodic seam')
    need((len(alpha), sum(alpha)) == (t, a), 'complete half length and clock')
    first, second = [], []
    for (h, u), (hh, uu), al in zip(states, states[1:], alpha):
        need(2**al*uu == 3*u+2**max(-h, 0)-2**max(h, 0), 'integer U edge')
        first.append(al+max(-hh, 0)-max(-h, 0))
        second.append(al+max(hh, 0)-max(h, 0))
    word = first+second
    need(word == raw['word'] and min(word) >= 1 and sum(word) == 2*a,
         'literal positive physical word')
    need(all(word != word[d:]+word[:d] for d in range(1, len(word)) if len(word) % d == 0),
         'primitive physical word')
    D, M = g.mpz(2)**a-g.mpz(3)**t, g.mpz(2)**a+g.mpz(3)**t
    need(D*M == g.mpz(2)**(2*a)-g.mpz(3)**(2*t), 'both full conductors')
    N, pow2 = g.mpz(0), g.mpz(1)
    for e in word:
        N, pow2 = 3*N+pow2, pow2 << e
    need(N % M == 0, 'full-U conductor at the physical seam')
    values = [N//M]
    for e in word:
        z = 3*values[-1]+D
        need(z % 2**e == 0, 'exact physical transport at every phase')
        values.append(z >> e)
    need(values[-1] == values[0], 'complete physical closure')
    values.pop()
    need(all(z > 0 and z % 2 for z in values), 'positive odd rational numerators')
    actual_h = sum(word[:t])-a
    S = []
    for i, (h, u) in enumerate(states[:-1]):
        need(h == actual_h, 'literal cyclic half height')
        actual_h += word[i+t]-word[i]
        left, right = values[i] << max(-h, 0), values[i+t] << max(h, 0)
        need(left-right == u*D, 'same-source full U at every phase')
        S.append(left+right)
    need(actual_h == -states[0][0], 'literal half-height seam')
    need(len({abs(h) for h, _ in states}) > 1 and max(abs(h) for h, _ in states) == 6,
         'changing bounded absolute height')
    need(not all(z % D == 0 for z in S), 'ordinary S is absent')
    minimum = min(values)
    need(69321087*D < minimum < 69321088*D, 'exact physical minimum enclosure')
    scalar = g.mpz(raw['scalar_bound'])
    need((3*scalar+1)**(2*t) < g.mpz(2)**(2*a)*scalar**(2*t),
         'exact scalar product bound')
    K = max(g.mpq(1), g.mpq(scalar*D, minimum))
    i, j = raw['pair']
    need((i, j) == (0, 10) and S[i] != S[j], 'selected nonzero S difference')
    letters = list(zip(alpha, (abs(h) for h, _ in states[:-1])))
    need(all(letters[(i+k) % t] == letters[(j+k) % t] for k in range(-10, 24)),
         'ten common backward and twenty-four forward letters')
    need(sum(alpha[(i+k) % t] for k in range(24)) == 36, 'forward context clock')
    divisor = g.mpz(2)**36*g.mpz(3)**10
    need((S[i]-S[j]) % divisor == 0, 'literal two-sided context divisor')
    need(K*g.mpq(S[i]+S[j], D*divisor) < g.mpq(1, 250000),
         'strict structural mass certificate at every surviving root')
    difference = abs(S[i]-S[j])
    v2 = g.bit_scan1(difference)
    _, v3 = g.remove(difference >> v2, 3)
    need((v2, v3) == (40, 15), 'complete smooth valuations of the chosen difference')
    smooth = g.mpz(2)**v2*g.mpz(3)**v3
    need(K*g.mpq(S[i]+S[j], D*smooth) < g.mpq(1, 10**9),
         'strict fully normalized mass certificate at every root')
    print('Positive near-cell full-U source and both all-root repairs passed.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
