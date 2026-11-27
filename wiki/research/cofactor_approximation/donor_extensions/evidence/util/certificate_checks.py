"""Replay saved certificate words without the microclock search/evaluator."""

from common import require, OUTPUT, ASSETS
from fractions import Fraction as F
import json

HERE = OUTPUT
pure = json.loads((ASSETS / 'pure_donors.json').read_text())
certificates = json.loads((ASSETS / 'pure_certificates.json').read_text())
for row in pure:
    e, s, word = (row['e'], row['s'], row['J'])
    x = -1 - F(3**s, 2 ** (e + s + 1))
    a = b = 0
    for letter in word:
        res = x.numerator * pow(x.denominator, -1, 3) % 3
        if letter == 'V':
            require(res == 2, 'res == 2')
            x = (2 * x - 1) / 3
            a += 1
            b += 1
        elif letter == 'U':
            require(res == 0, 'res == 0')
            x = 4 * x / 3
            a += 1
            b += 2
        else:
            require(letter == 'P', "letter == 'P'")
            x = 4 * x + 2
            b += 2
    require(x == -3 and a == row['a'], "x == -3 and a == row['a']")
    D, B = (1 + s - a, b - e - s - 3)
    d = (1 + D) // 2
    require(d == row['shift'], "d == row['shift']")
    ratio = F(2) ** (B + 3 * d) * F(3) ** (D - 2 * d)
    require(
        ratio == F(row['R']) and 0 < ratio < 1, "ratio == F(row['R']) and 0 < ratio < 1"
    )
print('All 13 residual heads replayed with independent ternary guards and prices.')
for cert in certificates:
    h, e, binary = (cert['h'], cert['e'], cert['b'])
    H = h + 2
    precision = binary + 2
    modulus = 1 << precision
    cofactor = pow(9, 1 << h, modulus << h + 3) - 1 >> h + 3
    checked = []
    for power, entry in [(H, cert['target']), (H - e, cert['companion'])]:
        x = (pow(3, power, modulus) * cofactor - 1) % modulus
        mod = modulus
        a = b = c = 0
        for letter in entry['word']:
            if letter == 'o':
                require(x % 2 == 1, 'x % 2 == 1')
                A, C, bits = (3, 1, 1)
            elif letter == 'u':
                require(x % 4 == 0, 'x % 4 == 0')
                A, C, bits = (3, 0, 2)
            else:
                require(letter == 'p' and x % 4 == 2, "letter == 'p' and x % 4 == 2")
                A, C, bits = (1, -2, 2)
            x = A * x + C >> bits
            c = A * c + (C << b)
            a += A == 3
            b += bits
            mod >>= bits
            x %= mod
        require(b == binary and a == entry['a'], "b == binary and a == entry['a']")
        shifted_constant = c + (1 << b) - 3**a
        require(
            shifted_constant == int(entry['C']), "shifted_constant == int(entry['C'])"
        )
        checked.append((a, shifted_constant))
    require(
        checked[1] == (checked[0][0] + e, checked[0][1]),
        'checked[1] == (checked[0][0] + e, checked[0][1])',
    )
    donor = cert['donor']
    require(H >= e + donor['s'], "H >= e + donor['s']")
    require(
        2 * ((1 << h) - 1) + 2 + donor['s'] >= donor['a'],
        "2 * ((1 << h) - 1) + 2 + donor['s'] >= donor['a']",
    )
    print(
        f'h={h}: both complete literal words, affine equality and ordinary donor reserve pass.'
    )
print('No growing cofactor was replaced by an independent positive representative.')
