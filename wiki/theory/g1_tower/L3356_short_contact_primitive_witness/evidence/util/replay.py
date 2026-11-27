"""Integer witness replay using fractions and gcd, with no lattice routines."""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys
from checks import check


def replay(path):
    sys.set_int_max_str_digits(0)
    data = json.loads(Path(path).read_text())
    a, eta, n, N, M = (data[k] for k in ('a', 'eta', 'n', 'N', 'M'))
    Y = int(data['Y'])
    word = list(map(int, data['parity_prefix']))
    f = [0] * (N + 2)
    J = [None] * (N + 2)
    s = j = 0
    for bit in word:
        if s > N + 1:
            break
        if bit:
            J[s] = j
            s += 1
        else:
            f[s] += eta * 2**j
            j += 1
    check(all((v is not None for v in J)), 'all((v is not None for v in J))')
    check(
        f == list(map(int, data['source_coefficients'])),
        "f == list(map(int, data['source_coefficients']))",
    )
    P = list(map(int, data['P']))
    check(len(P) == n + 1 and any(P), 'len(P) == n + 1 and any(P)')
    check(
        all((not P[l] or n - l in data['support_odd_ordinals'] for l in range(n + 1))),
        "all((not P[l] or n - l in data['support_odd_ordinals'] for l in range(n + 1)))",
    )
    product = [sum((P[l] * f[k - l] for l in range(min(n, k) + 1))) for k in range(N)]
    check(
        all((v == 0 for v in product[n + 1 : N])),
        'all((v == 0 for v in product[n + 1:N]))',
    )
    raw_u = sum((P[l] * 2**l * a ** (n - l) for l in range(n + 1)))
    raw_v = sum((product[k] * 2**k * a ** (n - k) for k in range(n + 1)))
    check(
        [raw_u, raw_v] == list(map(int, data['raw_image'])),
        "[raw_u, raw_v] == list(map(int, data['raw_image']))",
    )
    g = gcd(raw_u, raw_v)
    while g % 2 == 0:
        g //= 2
    D = int(data['odd_content'])
    check(g == D and D % 2 == 1, 'g == D and D % 2 == 1')
    u, v = (raw_u // D, raw_v // D)
    check(
        [u, v] == list(map(int, data['normalized_image'])),
        "[u, v] == list(map(int, data['normalized_image']))",
    )
    check(
        u % a == 0 and v % a != 0 and (Y * u + v != 0),
        'u % a == 0 and v % a != 0 and (Y * u + v != 0)',
    )
    norm = F(sum((abs(P[l]) * 2**l * a ** (n - l) for l in range(n + 1))), D)
    price = abs(Y) + sum((abs(F(f[k] * 2**k, a**k)) for k in range(n + 1)))
    check(
        norm == F(data['normalized_l1']) and price == F(data['source_price']),
        "norm == F(data['normalized_l1']) and price == F(data['source_price'])",
    )
    check(M == N + J[N - n - 1], 'M == N + J[N - n - 1]')
    check(norm * price < 2**M, 'norm * price < 2 ** M')
    check(norm * price < 2 ** (M - 15), 'strict fifteen-bit paid margin')
    check(
        abs(Y * u + v) <= norm * price < 2**M, 'abs(Y * u + v) <= norm * price < 2 ** M'
    )
    carry = 0
    odds = 0
    for t, bit in enumerate(word[:M]):
        if bit:
            carry = a * carry + eta * 2**t
            odds += 1
    rho_x = -carry * pow(a**odds, -1, 2**M) % 2**M
    rho_Y = ((a - 2) * rho_x + eta) % 2**M
    check(
        (rho_Y * u + v) % 2**M == 0 and (rho_Y - Y) % 2**M != 0,
        '(rho_Y * u + v) % 2 ** M == 0 and (rho_Y - Y) % 2 ** M != 0',
    )
    return dict(
        n=n,
        N=N,
        M=M,
        support=len(data['support_odd_ordinals']),
        coefficient_count=len(P),
        odd_content_bits=D.bit_length(),
        normalized_value_bits=abs(Y * u + v).bit_length(),
    )
