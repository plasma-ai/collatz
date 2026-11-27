"""A full affine certificate with excess beyond H and an ordinary entry donor."""

from common import require, OUTPUT, ASSETS
from gmpy2 import mpz
import json

HERE = OUTPUT
h, D = (10, 77)
H, r = (h + 2, (1 << h) - 1)
A = mpz(9) ** (r + 1) - 1 >> H + 1
n = 12 * mpz(8) ** r - 3


def path(num, depth):
    num, den = (mpz(num), mpz(3) ** depth)
    a = b = 0
    C = mpz(0)
    two = mpz(1)
    word = []
    entrance = None
    while not (den == 1 and num == 1):
        if num % 2 == 0:
            letter = 'o'
            factor = 3
            const = 0
            bits = 1
            if depth:
                num //= 2
                den //= 3
                depth -= 1
            else:
                num = 3 * num // 2
        elif num % 4 * (den % 4) % 4 == 1:
            letter = 'u'
            factor = 3
            const = 1
            bits = 2
            if depth:
                num = (num + den // 3) // 4
                den //= 3
                depth -= 1
            else:
                num = (3 * num + 1) // 4
        else:
            letter = 'p'
            factor = 1
            const = 1
            bits = 2
            num = (num + den) // 4
        C = factor * C + const * two
        a += factor == 3
        b += bits
        two <<= bits
        word.append(letter)
        if depth == 0 and entrance is None:
            entrance = dict(m=str(num - 1), a=a, b=b, letters=len(word))
        require(len(word) < 1000000, 'len(word) < 1000000')
    return dict(a=a, b=b, C=C, word=''.join(word), entrance=entrance)


target = path(mpz(3) ** H * A, 0)
companion = path(A, D)
m = mpz(companion['entrance']['m'])
require(
    0 <= m < n and companion['entrance']['a'] == D,
    "0 <= m < n and companion['entrance']['a'] == D",
)
common = max(target['b'], companion['b'])
for row in [target, companion]:
    require((common - row['b']) % 2 == 0, "(common - row['b']) % 2 == 0")
    while row['b'] < common:
        row['C'] = 3 * row['C'] + (mpz(1) << row['b'])
        row['a'] += 1
        row['b'] += 2
        row['word'] += 'u'
require(companion['a'] == target['a'] + H + D, "companion['a'] == target['a'] + H + D")
require(companion['C'] == target['C'], "companion['C'] == target['C']")
for row in [target, companion]:
    row['C'] = str(row['C'])
out = dict(
    h=h,
    D=D,
    e=H + D,
    entry=companion['entrance'],
    common_binary=common,
    target=target,
    companion=companion,
    scope='ordinary entry donor; padded zero meeting occurs after literal descent',
)
(HERE / 'rational_certificate.json').write_text(json.dumps(out, indent=2) + '\n')
print(
    json.dumps(
        dict(
            h=h,
            D=D,
            e=H + D,
            m_bits=m.bit_length(),
            entry_binary=companion['entrance']['b'],
            common_binary=common,
            target_a=target['a'],
            companion_a=companion['a'],
        )
    )
)
for hh in [2, 4, 6]:
    HH = hh + 2
    for unit in [1, 3, 5]:
        rr = (1 << hh) * unit - 1
        AA = mpz(9) ** (rr + 1) - 1 >> HH + 1
        dd = (rr + 3) // 4
        from entries import entry

        entrance = entry(AA, dd)
        require(entrance['kind'] == 'integer', "entrance['kind'] == 'integer'")
        require(
            0 <= entrance['m'] < mpz(8) ** rr - 1,
            "0 <= entrance['m'] < mpz(8) ** rr - 1",
        )
print('Nine actual odd-unit price cases pass.')

saved = json.loads((ASSETS / 'rational_certificate.json').read_text())
require(out == saved, 'full rational certificate reproduction')
