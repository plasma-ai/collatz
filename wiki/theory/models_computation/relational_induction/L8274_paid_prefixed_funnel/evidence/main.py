"""L8274: exact original-paid prefix and both asynchronous funnel exits.

Exact word arithmetic and ordinary CRT fixtures. Default and --quick have
the same coverage, normally a few seconds. No files are written. The proof,
not finite sampling, gives the unbounded macro and full progression scope.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

from tools import Checker, evidence_parser


Q_WORD = (
    'OOEOOEOOEOOEOOEOOOOOEOOEOOOEEEOEOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOOEOEEOE'
)
H_WORD = 'OOE' * 11 + Q_WORD
V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
P = 'OOEOOEEEOOEOEEEO'
S_WORD = 'OOE' + V * 53 + B * 7 + P + 'OOEO' + 'OEO' * 20


def affine(word):
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 'O':
            a, c = 3 * a, 3 * c + d
        d *= 2
    return a, c, d


def follow(x, word, multiplier=3, carry=1):
    for bit in word:
        if bool(x & 1) != (bit == 'O'):
            return None
        x = (multiplier * x + carry) // 2 if bit == 'O' else x // 2
    return x


def original(word):
    a, c, d = affine(word)
    residue = -c * pow(a, -1, d) % d
    return residue + d * (-residue * pow(d, -1, 9) % 9)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)

    def need(value, label):
        if not checker.check(label, bool(value)):
            raise ValueError(label)

    aq, cq, dq = affine(Q_WORD)
    ah, ch, dh = affine(H_WORD)
    a, c, d = affine(S_WORD)
    need(len(Q_WORD) == 99 and aq == 3**64, 'literal short prefix shape')
    need(cq == 19436404165243288413578634703109, 'short prefix carry')
    need(len(H_WORD) == 132 and ah == 3**86, 'full prefix shape')
    need(ch == 558245026568800274973983582068981977260413, 'full prefix carry')
    need(len(S_WORD) == 1065 and a == 3**676, 'full original source shape')
    residue = c * pow(d, -1, ah) % ah
    need((2**128 * (residue - 10) - ch) % ah == 0, 'whole-source integrality')
    alpha = Fraction(dh * a, 16 * ah * d)
    beta = Fraction(dh * (c - 10 * d) - 16 * ch * d, 16 * ah * d)
    need(alpha == Fraction(3**590, 2**937), 'exact original-price slope')
    need(Fraction(1, 4) < alpha < Fraction(1, 3), 'strict slope bounds')
    need(-1 < beta < 0, 'strict price intercept bounds')
    short_alpha = Fraction(dq * a, 16 * aq * d)
    short_beta = Fraction(dq * (c - 10 * d) - 16 * cq * d, 16 * aq * d)
    need(short_alpha == Fraction(3**612, 2**970) < 1, 'short-prefix slope')
    need(0 < short_beta / (1 - short_alpha) < 5734, 'short-prefix price threshold')
    need(a > 66 * d and c > 0, 'mixed return exceeds the original price')
    # Explicit modular conditions giving the full exponent corollary.
    modulus = 9 * a
    r = (c * pow(d, -1, modulus) + 6) % modulus
    need(r % 3 == 2, 'full source exponent is odd')
    need((2**128 * (r - 16) - ch) % ah == 0, 'full exponent class integrates the prefix')
    fixtures = 0
    for e in range(4, 13):
        for direct in (False, True):
            source_tail = 'EOEE' + 'O' * (e - 4) + ('EE' if direct else 'EO')
            n = original(S_WORD + source_tail)
            x = follow(n, S_WORD)
            need(x is not None and n > 0 and n % 9 == 0, 'actual original and full source')
            need((x + 6) % 2**e == 0 and ((x + 6) // 2**e) % 2 == 1, 'exact terminal valuation')
            num = 2**128 * (x - 10) - ch
            need(num % ah == 0, 'literal helper integrality')
            m = num // ah
            need(0 < m < n and m == alpha * n + beta, 'literal unchanged original price')
            need(follow(m, H_WORD) == (x - 10) // 16, 'full native incoming prefix')
            y = follow(m, H_WORD + 'O' * (e - 4))
            xx = follow(n, S_WORD + 'EOEE' + 'O' * (e - 4))
            need(y is not None and xx == 3 * y + 2, 'both actual unbounded macro endpoints')
            if direct:
                need(y % 4 == 2, 'direct guard')
                need(follow(xx, 'EE') == follow(y, 'EO'), 'native asynchronous merger')
            else:
                need(y % 4 == 0 and y > 0, 'mixed guard')
                need(y // 4 > n, 'mixed endpoint is not a paid new original')
                need(follow(xx, 'EO') == 9 * (y // 4) + 2, 'native source mixed endpoint')
                need(follow(y, 'EE') == y // 4, 'native paid path mixed endpoint')
            fixtures += 1
    need(fixtures == 18, 'declared two-guard fixture grid')
    af, cf, df = affine('OEOEEEEOOEO')
    ag, cg, dg = affine('OOOEEOOOOEE')
    need((af, cf, df) == (243, 3133, 2048), 'one-block source identity')
    need((ag, cg, dg) == (2187, 3619, 2048), 'one-block certified-head identity')
    need(ag == 9 * af and cg == 2 * af + cf and dg == df, 'whole one-block mixed guard merges')
    need(-cg * pow(ag, -1, dg) % dg == 1079, 'exact one-block native guard')
    for q in range(1, 6):
        hits = []
        for positions in combinations(range(8), 5 - q):
            word = ''.join('O' if i in positions else 'E' for i in range(8))
            if affine(word)[1] == 179 + 3 ** (5 - q):
                hits.append(word)
        need(hits == (['EEOOOOEE'] if q == 1 else []), 'complete proposed escape-suffix census')
    # Supporting composition in the linked research page; its price is a guard.
    for e, q, expected_paid in ((6, 1, False), (6, 2, True), (64, 1, False), (64, 35, True)):
        source_word = S_WORD + 'EOEE' + 'O' * (e - 4) + 'EO' + 'OEO' * q + 'EEEEOOEO'
        n = original(source_word)
        x = follow(n, S_WORD)
        need(x is not None and (x + 6) % 2**e == 0, 'full-source escape fixture')
        w = (x + 6) // 2**e
        y = 3 ** (e - 4) * w - 1
        need(w % 2 == 1 and y % 4 == 0, 'escape starts on the complementary guard')
        u = y // 4
        need((u + 1) % 2 ** (3 * q) == 0, 'exact repeated-block divisor')
        z = (u + 1) // 2 ** (3 * q)
        need(z % 2 == 1 and z % 3 == 0 and z % 9 != 0, 'native escape ternary guard')
        m2 = 2 ** (2 * q + 1) * (z // 3) - 1
        need(Fraction(3 ** (e - 5) * w + 1, 2 ** (q + 1)) - 1 == m2,
             'composed helper formula')
        a2 = Fraction(a * 3 ** (e - 5), d * 2 ** (e + q + 1))
        b2 = Fraction(3 ** (e - 5) * (c + 6 * d), d * 2 ** (e + q + 1)) + Fraction(1, 2 ** (q + 1)) - 1
        need(m2 == a2 * n + b2, 'exact composed original price')
        need((0 < m2 < n) == expected_paid, 'paid and unpaid original-conditioned fixtures')
        need(follow(m2, 'O' * (2 * q + 1) + 'E' + 'O' * 5 + 'EE') == follow(n, source_word),
             'composed native asynchronous merger')
        if (e, q) == (6, 1):
            need(a2 == Fraction(3**677, 2**1073) > 1 and b2 > 0,
                 'strict counterexample to unconditional payment')
        if q == 1:
            m = (2**128 * (x - 10) - ch) // ah
            source_end = follow(n, source_word)
            helper_end = follow(m, H_WORD + 'O' * (e - 4) + 'EE' + 'OOOEEOOOOEE')
            need(0 < m < n and source_end == helper_end, 'paid original repairs the unpaid one-block escape')
    for e in (5, 7, 9, 15, 31):
        x, v = 2**e - 6, 2 ** (e - 4) - 1
        need(follow(x, 'EOEE' + 'O' * (e - 4) + 'EE') ==
             follow(v, 'O' * (e - 4) + 'EO'), 'whole-progression macro calibration')
    for multiplier, carry in ((3, -1), (5, 1)):
        need(follow(26, 'EOEE', multiplier, carry) is None, 'altered-map native guard fails')
        for n in (5, 17):
            h = n - 2 ** (n.bit_length() - 1)
            paths = []
            for start in (n, h):
                seen, current = set(), start
                while current not in seen and len(seen) < 1000:
                    seen.add(current)
                    current = (multiplier * current + carry) // 2 if current & 1 else current // 2
                need(current in seen, 'literal control reaches its cycle')
                paths.append(seen)
            need(paths[0].isdisjoint(paths[1]), 'true top-bit control stays unresolved')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
