"""Check the block transfer and the no-descent bound for formal excess."""

from common import require, OUTPUT, ASSETS
from gmpy2 import mpz
import json
from entries import entry

HERE = OUTPUT


def val2(n):
    require(n > 0, 'n > 0')
    return int((n & -n).bit_length() - 1)


def blocks(A, D):
    A = mpz(A)
    b = 0
    trace = []
    while D:
        if A == 1 and D in [1, 2]:
            return dict(kind='trap', b=None)
        eps = int(A % 4 * (3 if D % 2 else 1) % 4 == 1)
        q = D - eps
        value = A + mpz(3) ** q
        K = val2(value)
        require(K >= 2, 'K >= 2')
        trace.append((D, eps, K))
        if K >= q + 2:
            return dict(
                kind='integer', m=(value >> q + 2) - 1, b=b + q + 2, trace=trace
            )
        A = value >> K
        D = q - K + 2
        b += K
        require(A % 2 and A % 3, 'A % 2 and A % 3')
    raise AssertionError('unreachable')


count = 0
for A in range(5, 160, 2):
    if A % 3 == 0:
        continue
    for D in range(1, 41):
        first = entry(A, D)
        second = blocks(A, D)
        require(
            first['kind'] == second['kind'] == 'integer',
            "first['kind'] == second['kind'] == 'integer'",
        )
        require(
            first['m'] == second['m'] and first['b'] == second['b'],
            "first['m'] == second['m'] and first['b'] == second['b']",
        )
        count += 1
print(f'Exact cofactor-block transfer replays: {count}.', flush=True)
saved = json.loads((HERE / 'entries.json').read_text())
for h in range(2, 15, 2):
    H, r = (h + 2, (1 << h) - 1)
    A = mpz(9) ** (r + 1) - 1 >> H + 1
    for row in [v for v in saved if v['h'] == h]:
        result = blocks(A, row['D'])
        require(
            result['b'] == row['b'] and result['m'].bit_length() == row['m_bits'],
            "result['b'] == row['b'] and result['m'].bit_length() == row['m_bits']",
        )
    for D in range(1, 31, 2):
        x, y = (entry(A, D), entry(A, D + 1))
        require(
            x['m'] == y['m'] and x['b'] == y['b'],
            "x['m'] == y['m'] and x['b'] == y['b']",
        )
    n = 12 * mpz(8) ** r - 3
    v0 = mpz(3) ** H * A
    x = v0 - 1
    C = mpz(0)
    p3 = mpz(1)
    two = mpz(1)
    L = a = b = 0
    while x >= n:
        if x % 2:
            x = (3 * x + 1) // 2
            C *= 3
            p3 *= 3
            a += 1
            b += 1
            two *= 2
        elif x % 4 == 0:
            x = 3 * x // 4
            C = 3 * C + two
            p3 *= 3
            a += 1
            b += 2
            two *= 4
            L += 1
        else:
            x = (x - 2) // 4
            C += two
            b += 2
            two *= 4
            L += 1
        require(p3 * v0 + C == two * (x + 1), 'p3 * v0 + C == two * (x + 1)')
        require(2 * L <= n + 1, '2 * L <= n + 1')
        require(C * (n + 1) <= 2 * L * p3 * v0, 'C * (n + 1) <= 2 * L * p3 * v0')
    print(json.dumps(dict(h=h, no_descent_bound_bits=b, nonodd_letters=L)), flush=True)
certs = json.loads((ASSETS / 'pure_certificates.json').read_text())
for cert in certs:
    for key in ['target', 'companion']:
        word = cert[key]['word']
        require(word[0] in 'up', "word[0] in 'up'")
        C = 0
        a = b = 0
        for letter in word:
            if letter == 'o':
                C *= 3
                a += 1
                b += 1
            else:
                C = (3 * C if letter == 'u' else C) + (1 << b)
                a += letter == 'u'
                b += 2
            require(3 * C >= 3**a, '3 * C >= 3 ** a')
print(
    'Minimum shadow numerator bound replayed on both saved literal certificate pairs.',
    flush=True,
)

require(count == 2080, 'block comparison domain')
