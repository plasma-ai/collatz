"""Exact finite ranks and complete original prices for homogeneous contacts.

Scope: all guarded binary words for the eight (J,d) pairs below; eight
retained native words; four sharp-cap failures. Each native row is checked
at every endpoint and after division by its complete original content.
The universal statement is proved in prose, not inferred from these cases.
Expected runtime: under a minute, single-threaded. No quick mode.
"""
import itertools
import json
import math
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser
from util.algebra import contact, line_coeffs, native, valuation

HERE = Path(__file__).resolve().parent


def need(test, message):
    if not test:
        raise ValueError(message)


def guarded_rank(word, J, d):
    D, K = J + 1, d * J
    need(len(word) == D + K, 'the complete finite word is supplied')
    H = fmpz_mat([[word[i + j] for j in range(J + 1)] for i in range(J + 1)])
    if not H.det():
        return False
    A, monos = contact(word, D, d, K)
    S = line_coeffs(word, D, d, monos)
    need(A.rank() == K, 'full contact rank')
    need(fmpz_mat(A.tolist() + S).rank() == K + d + 1,
         'all source polynomial coefficients survive jointly')
    return True


def native_prices(case):
    J, d, word = case['J'], case['d'], case['word']
    D, K = J + 1, d * J
    need(guarded_rank(word, J, d), 'retained native Hankel guard')
    ys = native(word)
    need(all(y > 0 and y % 115 == 106 for y in ys), 'one positive native source class')
    need(all(128 * ys[i + 1] == 243 * ys[i] + 115 * bit
             for i, bit in enumerate(word)), 'every ordinary endpoint through D+K')
    A, monos = contact(word, D, d, K)
    S = line_coeffs(word, D, d, monos)
    B = fmpz_mat(A.tolist() + S[2:])
    X, dim = B.nullspace()
    n = 36 * ((ys[0] + 9) // 115) - 5
    images, useful = [], 0
    for col in range(dim):
        row = [int(X[i, col]) for i in range(X.nrows())]
        content = math.gcd(*row)
        need(content != 0, 'nonzero nullspace row')
        row = [v // content for v in row]
        polynomial = [sum(a * b for a, b in zip(row, r)) for r in S]
        need(not any(polynomial[2:]), 'the complete original polynomial is affine')
        if not any(polynomial):
            continue
        raw = sum(row[j] * math.prod(ys[i] for i in inds) for j, inds in enumerate(monos))
        need(raw % 128 ** K == 0, 'full finite contact conductor')
        need(polynomial[0] + polynomial[1] * n == (36 * 128 ** D) ** d * raw,
             'all chart and endpoint denominators paid')
        g = math.gcd(*polynomial)
        pair = [v // g for v in polynomial[:2]]
        value = pair[0] + pair[1] * n
        precision = 7 * K + d * (2 + 7 * D) - valuation(g)
        need(precision <= 0 or value % (1 << precision) == 0, 'full primitive content refund')
        images.append(pair)
        useful += bool(value)
    need(fmpz_mat(images).rank() == 2 and useful > 0, 'two affine coordinates and useful evaluation')
    return useful


def sharpness(J, d):
    D, K = J + 1, d * J + 1
    word = [int(i % (J + 1) == J) for i in range(D + K)]
    H = fmpz_mat([[word[i + j] for j in range(J + 1)] for i in range(J + 1)])
    need(abs(int(H.det())) == 1, 'sharpness retains the Hankel guard')
    A, monos = contact(word, D, d, K)
    S = line_coeffs(word, D, d, monos)
    need(A.rank() == K, 'one further contact still has full row rank')
    lost_image = fmpz_mat(A.tolist() + S).rank() < K + d + 1
    need(lost_image,
         'one further contact loses full source image')
    return lost_image


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    count = 0
    for J, d in [(1, 1), (1, 2), (1, 3), (3, 1), (2, 2), (3, 2), (2, 3), (2, 4)]:
        for word in itertools.product((0, 1), repeat=(d + 1) * J + 1):
            count += guarded_rank(list(word), J, d)
    check.check('2326 guarded finite binary words have full joint source rank', count == 2326)
    cases = json.loads((HERE / 'assets/native_words.json').read_text())
    need([(x['J'], x['d']) for x in cases] == [(3, 2)] * 2 + [(5, 2)] * 2 +
         [(8, 2)] * 2 + [(4, 3)] * 2, 'entire retained native domain')
    check.check('eight complete ordinary sources pay all affine content and retain useful values',
                all(native_prices(case) > 0 for case in cases))
    failures = [sharpness(J, d) for J, d in [(2, 2), (3, 2), (2, 3), (3, 3)]]
    check.check('four periodic sharp-cap examples fail full source image', all(failures))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
