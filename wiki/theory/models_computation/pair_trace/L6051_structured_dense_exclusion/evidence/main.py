"""Check coded Fibonacci and Thue-Morse repetition margins.

From the repository root:
cd wiki/theory/models_computation/pair_trace/L6051_structured_dense_exclusion
uv run --no-sync python -O evidence/main.py
Full and quick modes run the same deterministic finite checks.
Normally under one minute and below 1 GiB. No cached output is read.
Infinite statements rely on the owning proof, not this finite domain.
"""

from __future__ import annotations

import json

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def fib(n):
    word = 'A'
    while len(word) < n:
        word = ''.join('AB' if c == 'A' else 'A' for c in word)
    return word[:n]


def thue(n):
    return ''.join(str(i.bit_count() % 2) for i in range(n))


def h(word):
    return ''.join('011' if c == '0' else '1' for c in word)


def structured_checks():
    f = fib(30000)
    require('BB' not in f and 'AAA' not in f, 'Fibonacci local exclusions')
    for j in range(len(f) - 7):
        require(
            any(f[j + i : j + i + 3] == 'AAB' for i in range(5)), 'Fibonacci AAB gap'
        )
    tf = ''.join('110' if c == 'A' else '1110' for c in f)
    words = ['A', 'AB']
    for _ in range(8):
        words.append(words[-1] + words[-2])
    fib_rows = []
    for k in range(2, 10):
        u = ''.join('110' if c == 'A' else '1110' for c in words[k])
        v = ''.join('110' if c == 'A' else '1110' for c in words[k - 1])
        ell = len(u)
        require(
            len(v) * 2 >= ell and u.startswith(v), 'Fibonacci fractional third power'
        )
        for start in (0, 1, 3, 49, 351, 2001):
            at = tf.find(u + u + v, start, start + 9 * ell)
            require(0 <= at - start <= 6 * ell, 'Fibonacci power at linear time')
        fib_rows.append(dict(k=k, ell=ell, m=2 * ell + len(v)))
    require(3**21 < 2**34, 'positive Fibonacci margin coefficient')

    tm = thue(65536)
    require('000' not in tm and '111' not in tm, 'TM no triple')
    require('01010' not in tm and '10101' not in tm, 'TM no alternating five')
    ht = h(tm)
    zeros = [i for i, c in enumerate(tm) if c == '0']
    gaps = [zeros[i + 1] - zeros[i] - 1 for i in range(1000)]
    vtm_t = ''.join('1' * (d + 2) + '0' for d in gaps)
    require(ht[1:].startswith(vtm_t), 'vtm T-word is shifted h(TM)')
    tm_rows = []
    for k in range(1, 11):
        size = 2**k
        ell = 2 * size
        for start in (0, 1, 3, 49, 351, 2001):
            # h(theta^k(a)) has common length ell, so take next complete tile.
            boundary = ((start + ell - 1) // ell) * ell
            j = boundary // ell
            hit = next(i for i in range(4) if tm[j + i] == tm[j + i + 1])
            at = boundary + hit * ell
            u = ht[at : at + ell]
            require(ht[at : at + 2 * ell] == u + u, 'TM image square')
            require(
                at - start <= 4 * ell and u.count('1') * 4 == 3 * ell,
                'TM time and count',
            )
        tm_rows.append(dict(k=k, ell=ell, m=2 * ell))
    require(3**15 < 2**24, 'positive TM margin coefficient')
    return dict(fibonacci=fib_rows, thue_morse=tm_rows)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    result = structured_checks()
    checker.check(
        'eight Fibonacci and ten Thue-Morse coded levels',
        len(result['fibonacci']) == 8 and len(result['thue_morse']) == 10,
    )
    print(json.dumps(result, indent=2))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
