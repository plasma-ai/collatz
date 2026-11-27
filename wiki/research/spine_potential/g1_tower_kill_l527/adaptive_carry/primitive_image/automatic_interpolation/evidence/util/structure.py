"""Small exact controls for dyadic splitting and finite closure templates."""

from pathlib import Path
from fractions import Fraction as F
import json
import sys

from forms import tm

OUT = Path(__file__).resolve().parents[1] / 'output'


def rank_mod(matrix, p):
    a = [row[:] for row in matrix]
    pivot = 0
    for col in range(len(a[0])):
        row = next((i for i in range(pivot, len(a)) if a[i][col] % p), None)
        if row is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        inverse = pow(a[pivot][col], -1, p)
        a[pivot] = [v * inverse % p for v in a[pivot]]
        for i in range(pivot + 1, len(a)):
            c = a[i][col] % p
            if c:
                a[i] = [(u - c * v) % p for u, v in zip(a[i], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def coefficients(s, length, automatic, p):
    q = 2 * pow(3, -1, p) % p
    r = pow(q, 6, p)
    R = pow(r, 4, p)
    D = 4 + 6 * s
    x = 16 * pow(q, 4 * D - 9, p) % p
    a1 = 2 * pow(q, D + 1, p) % p
    a2 = 4 * pow(q, 2 * D + 4, p) % p
    a3 = 8 * pow(q, 3 * D + 9, p) % p
    inv6 = pow(6, -1, p)
    result = []
    for n in range(length):
        t = pow(r, n, p)
        ordinary = (1 + 5 * inv6 * (a1 * t + a2 * t * t) + a3 * t ** 3) % p
        signed = (-1) ** tm(s + n) * inv6 * (a1 * t + a2 * t * t) if automatic else 0
        result.append(pow(R, n * (n + 1) // 2, p) * pow(x, n, p) * (ordinary + signed) % p)
    return result, r


def closure_tests():
    p = 1000003
    if any(p % d == 0 for d in range(2, 1001)):
        raise RuntimeError('finite rank modulus is not prime')
    result = []
    for s in (0, 3, 5, 10):
        for automatic in (False, True):
            e, r = coefficients(s, 160, automatic, p)
            for I, J in ((1, 1), (3, 2), (7, 1), (7, 2), (7, 3)):
                a = [[e[n - j] * pow(r, i * (n - j), p) % p
                      for i in range(I + 1) for j in range(J + 1)]
                     for n in range(J + 1, 140)]
                rank = rank_mod(a, p)
                columns = (I + 1) * (J + 1)
                if automatic and rank != columns:
                    raise RuntimeError(('unexpected finite automatic relation', s, I, J, rank))
                if not automatic and I == 7 and rank == columns:
                    raise RuntimeError(('lost ordinary recurrence control', s, I, J))
                result.append(dict(s=s, automatic=automatic, I=I, J=J,
                                   columns=columns, rank=rank, prime=p))
    return result


def splitting_tests():
    count = 0
    for B in (1, 2, 4, 8, 16):
        for s in (0, 3, 5, 10, 20):
            b, a = divmod(s, B)
            for n in range(256):
                m, j = divmod(n, B)
                bb, aa = divmod(a + j, B)
                if (-1) ** tm(s + n) != (-1) ** (tm(aa) + tm(b + bb + m)):
                    raise RuntimeError('wrong shifted automatic splitting')
                rhs_exp = j * (j + 1) // 2 + B * B * m * (m + 1) // 2 + (B * j + B * (1 - B) // 2) * m
                if n * (n + 1) // 2 != rhs_exp:
                    raise RuntimeError('wrong quadratic splitting')
                count += 1
    return count


def moving_anchor_tests():
    q = F(2, 3)
    r, R = q ** 6, q ** 24
    count = 0
    for s in (0, 3, 5, 10):
        D = 4 + 6 * s
        x = 16 * q ** (4 * D - 9)
        a1, a2, a3 = 2 * q ** (D + 1), 4 * q ** (2 * D + 4), 8 * q ** (3 * D + 9)
        old = [F(1), F(5, 6) * a1, F(5, 6) * a2, a3, a1 / 6, a2 / 6]
        shifts = [0, 1, 2, 3, 1, 2]
        for ell in (1, 2, 4, 8):
            new_D = D + 6 * ell
            new = [F(1), F(5, 6) * 2 * q ** (new_D + 1),
                   F(5, 6) * 4 * q ** (2 * new_D + 4), 8 * q ** (3 * new_D + 9),
                   2 * q ** (new_D + 1) / 6, 4 * q ** (2 * new_D + 4) / 6]
            common = R ** (ell * (ell + 1) // 2) * x ** ell
            for u, v, shift in zip(old, new, shifts):
                pulled = v / (R ** (ell * (ell + 1) // 2) * (x * r ** shift) ** ell)
                if pulled != u / common:
                    raise RuntimeError('moving anchors generated an independent component')
            count += 1
    return count


def main():
    result = dict(splitting_cases=splitting_tests(), moving_anchor_cases=moving_anchor_tests(),
                  closure=closure_tests())
    (OUT / 'structure.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
