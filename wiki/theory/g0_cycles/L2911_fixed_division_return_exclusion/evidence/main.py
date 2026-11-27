"""L2911: exact finite inputs for the qualified fixed-division exclusion.

Checks the complete K<256 conductor remainder, exact infinite-tail constants,
bounded literal-swap and rank identities, and four affine control cycles.
Uses Python integers with no external inputs; expected runtime is seconds.
The uniform reduction and the qualified logarithm premise are in the proof.
"""

from math import gcd

from tools import Checker, evidence_parser


def affine(word):
    """Compose every literal odd step, retaining the full numerator."""
    exponent = carry = 0
    for e in word:
        carry = 3 * carry + 2**exponent
        exponent += e
    return 3**len(word), 2**exponent, carry


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    checker.check('period tail at 256', 3**256 > 720 * 2**256 * 256**14)
    checker.check('period tail is increasing', 3 * 256**14 > 2 * 257**14)
    triples = positives = 0
    for K in range(2, 256):
        for n in range(1, K // 2 + 1):
            for k in range(2, (K - 1) // n + 2):
                E = K + (k - 1) * n
                checker.check('strict exponent ceiling', K < E < 2 * K)
                triples += 1
                delta = 2**E - 3**K
                if delta > 0:
                    positives += 1
                    checker.check('complete conductor remainder',
                                  (2**(k - 1) - 1) % delta != 0)
    checker.check('complete triple count', triples == 152858)
    checker.check('complete positive count', positives == 66506)

    for k in range(2, 30):
        for r in range(20):
            u = (1, k) + (1,) * r
            v = u + (1,)
            p, q, carry = affine(u)
            # A second carry calculation sums the literal prefix terms.
            total = prefix = 0
            for i, e in enumerate(u):
                total += 3**(len(u) - 1 - i) * 2**prefix
                prefix += e
            checker.check('independent full carry', carry == total)
            checker.check('one-drop closed formula',
                          carry == (2**(k + 1) + 5) * 3**r - q)
            checker.check('single-type conductor identity',
                          carry + q - p == 4 * 3**r * (2**(k - 1) - 1))
            checker.check('complete adjacent-swap identity',
                          affine(v + u)[2] - affine(u + v)[2]
                          == -2**(k + r + 3) * 3**r * (2**(k - 1) - 1))

    for n in range(2, 65):
        for t in range(1, n):
            if gcd(n, t) != 1:
                continue
            words = []
            for start in (t - 1, t):
                ranks = [(start + i * (n - t)) % n for i in range(n)]
                checker.check('primitive rank rotation', len(set(ranks)) == n)
                words.append(''.join('V' if j < t else 'U' for j in ranks))
            checker.check('actual adjacent-swap readings',
                          words[0][:2] == 'VU' and words[1][:2] == 'UV'
                          and words[0][2:] == words[1][2:])

    for q, c, orbit in ((3, -1, (5, 7)),
                         (3, -1, (17, 25, 37, 55, 41, 61, 91)),
                         (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27))):
        for x, y in zip(orbit, orbit[1:] + orbit[:1]):
            numerator = q * x + c
            checker.check('ordinary affine control cycle',
                          numerator // (numerator & -numerator) == y)
    print(f'{triples} triples; {positives} positive conductors; none divides the required factor')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
