"""Exact first-ordinary-entry tests for 3-primary rational companions.

A rational prehistory is not a positive-integer donor. Only the first
ordinary nonnegative index, when it exists, is offered as the donor.
"""

from common import require, OUTPUT
import json
from time import monotonic
from gmpy2 import mpz

HERE = OUTPUT


def entry(A, D):
    num, den, depth = (mpz(A), mpz(3) ** D, D)
    a = b = letters = 0
    limit = D * (max(int(A), 3**D).bit_length() + 4)
    while depth:
        if depth == 1 and num == 1:
            return dict(kind='trap', a=a, b=b, letters=letters)
        if num % 2 == 0:
            num //= 2
            den //= 3
            depth -= 1
            a += 1
            b += 1
        elif num % 4 * (den % 4) % 4 == 1:
            require((num + den // 3) % 4 == 0, '(num + den // 3) % 4 == 0')
            num = (num + den // 3) // 4
            den //= 3
            depth -= 1
            a += 1
            b += 2
        else:
            require((num + den) % 4 == 0, '(num + den) % 4 == 0')
            num = (num + den) // 4
            b += 2
        require(
            num > 0 and (not depth or num % 3), 'num > 0 and (not depth or num % 3)'
        )
        letters += 1
        require(b <= limit, 'finite entrance clock bound')
    require(den == 1 and a == D, 'den == 1 and a == D')
    require(
        num << D <= max(mpz(A), mpz(3) ** D), 'num << D <= max(mpz(A), mpz(3) ** D)'
    )
    return dict(kind='integer', m=num - 1, a=a, b=b, letters=letters)


def main():
    rows = []
    for h in range(2, 15, 2):
        H, r = (h + 2, (1 << h) - 1)
        A = mpz(9) ** (r + 1) - 1 >> H + 1
        n = 12 * mpz(8) ** r - 3
        for D in sorted(
            set([(r + 3) // 4, (r + 1) // 2, r, 2 * r, 3 * r, 4 * r, 5 * r])
        ):
            start = monotonic()
            answer = entry(A, D)
            row = dict(
                h=h,
                D=D,
                e=H + D,
                kind=answer['kind'],
                a=answer['a'],
                b=answer['b'],
                letters=answer['letters'],
                seconds=round(monotonic() - start, 4),
            )
            if answer['kind'] == 'integer':
                m = answer['m']
                require(0 <= m < mpz(8) ** r - 1 < n, '0 <= m < mpz(8) ** r - 1 < n')
                row['m_bits'] = m.bit_length()
                row['m_small'] = int(m) if m.bit_length() <= 63 else None
            rows.append(row)
            print(json.dumps(row), flush=True)
    (HERE / 'entries.json').write_text(json.dumps(rows, indent=2) + '\n')


if __name__ == '__main__':
    main()
