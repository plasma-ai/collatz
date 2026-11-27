"""L8275 and L8276: signature obstruction and a paid rung-25 repair.

Exact integer and rational arithmetic. Reconstructs ordinary native originals,
checks the retained finite convergence certificates and the literal merger
seed, and calibrates its unbounded propagation. Default and --quick have the
same coverage and normally take seconds. No scratch inputs or output files.
The proofs, not the finite checks, carry the unbounded quantifiers.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser

V = 'OOOOEOOOEEE'
B = 'EO' + V * 5
P = 'OOEOOEEEOOEOEEEO'
S = 'OOE' + V * 53 + B * 7 + P + 'OOEO' + 'OEO' * 20
F0 = S + 'EOEE' + 'O' * 4 + 'EO' + 'OEO' * 2 + 'EEEEOOEO'
R = F0 + 'EEOOEOEE'


def affine(word: str) -> tuple[int, int, int]:
    """Return the exact affine numerator and denominator of a word."""
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 'O':
            a, c = 3 * a, 3 * c + d
        d *= 2
    return a, c, d


def follow(start: int, word: str) -> int:
    """Replay a word and reject its first incorrect native parity."""
    x = start
    for bit in word:
        if bool(x & 1) != (bit == 'O'):
            raise ValueError('a claimed native word has a wrong parity')
        x = (3 * x + 1) // 2 if bit == 'O' else x // 2
    return x


def original(word: str) -> int:
    """Return the least nonnegative native multiple of nine for a word."""
    a, c, d = affine(word)
    residue = -c * pow(a, -1, d) % d
    return residue + d * (-residue * pow(d, -1, 9) % 9)


def certificate(start: int) -> tuple[str, int, int, int]:
    """Rebuild the specified finite first-hit certificate, with an explicit cap."""
    x, bits = start, []
    while x != 1 and len(bits) < 20000:
        bit = 'O' if x & 1 else 'E'
        bits.append(bit)
        x = (3 * x + 1) // 2 if bit == 'O' else x // 2
    if x != 1:
        raise ValueError('the specified finite certificate did not terminate')
    word = ''.join(bits)
    return word, len(word), word.count('O'), 2 * word.count('O') - len(word)


def main() -> int:
    """Check the retained finite certificates and exact uniform identities."""
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)

    def need(value: bool, label: str) -> None:
        if not checker.check(label, bool(value)):
            raise ValueError(label)

    n = original(R)
    need((len(S), len(F0), len(R)) == (1065, 1089, 1097), 'full source lengths')
    need(n == original(F0) + 7 * 9 * 2**1089, 'exact two-block ordinary lift')
    need(
        n > 0 and n % 9 == 0 and n.bit_length() - 1 == 1095,
        'original and fixed top bit',
    )
    x = follow(n, S)
    need((x + 6) % 256 == 0, 'terminal run divisor')
    w = (x + 6) // 256
    need(w > 0 and w % 2 == 1, 'terminal run has exact valuation eight')
    xx = 3**5 * w - 1
    need(follow(n, S + 'EOEE' + 'O' * 4) == xx, 'source reaches the displayed endpoint')
    h = n - 2**1095
    starts = [xx] + [3 ** (5 - delta) * w - 1 for delta in range(1, 6)] + [n, h]
    expected = [(5790, 2958, 126)] + [
        (5053, 2493 + d, -67 + 2 * d) for d in range(1, 6)
    ]
    expected += [(6863, 3639, 415), (6269, 3267, 265)]
    certs = []
    for start, wanted in zip(starts, expected, strict=True):
        word, tau, kappa, sig = certificate(start)
        need((tau, kappa, sig) == wanted, 'exact first-hit convergence certificate')
        a, c, d = affine(word)
        need(a * start + c == d, 'independent affine check of the finite certificate')
        certs.append((word, tau, kappa, sig))
    for delta in range(1, 6):
        need(certs[delta][3] - certs[0][3] - 2 * delta == -193, 'all five rung defects')
    need(certs[-1][3] - certs[-2][3] == -150, 'genuine top-bit identity defect')
    a, b, odds = n, h, 0
    for _ in range(1095):
        need(a % 2 == b % 2, 'actual shared top-bit prefix')
        odds += a & 1
        a = (3 * a + 1) // 2 if a & 1 else a // 2
        b = (3 * b + 1) // 2 if b & 1 else b // 2
    need(odds == 692 and a - b == 3**692, 'full finite-input difference provenance')
    for delta in range(6):
        rung = 2 ** (5 - delta) * w - 1
        need(
            rung > 0 and follow(rung, 'O' * (5 - delta)) == starts[delta],
            'actual integral rung path',
        )
        if delta == 0:
            need(rung > n and rung % 3 == 0, 'unpaid leaf of the incoming tree')
        if delta >= 4:
            need(rung < n, 'both directly paid rungs are included')
    ar, cr, dr = affine(R)
    need(ar == 3**692 and dr == 2**1097 and ar < dr, 'repair has strict contraction')
    need(0 < Q(cr, dr - ar) < 119 < n, 'whole repaired guard pays')
    value, first_descent = n, None
    for clock, bit in enumerate(R, 1):
        value = follow(value, bit)
        if first_descent is None and value < n:
            first_descent = clock
    need(
        first_descent == 1097 and 0 < value < n, 'exact repaired physical descent clock'
    )
    aa, ca, da = affine('EEEEOOEO')
    ab, cb, db = affine('EOOEOOOE')
    need((aa, ca, da) == (27, 368, 256), 'two-block source exit affine map')
    need((ab, cb, db) == (243, 574, 256), 'two-block certified-head exit affine map')
    need(
        ab == 9 * aa and cb + 6 * ab == 9 * ca - 5 * da and da == db,
        'exact mixed residual is a and nine a minus five',
    )
    need(-ca * pow(aa, -1, da) % da == 176, 'full two-block exit guard')

    # Adversarial finite calibration of the iff, including constructive sufficiency.
    positive, negative = 0, 0
    for delta in (1, 2, 3):
        for z in (2, 3, 4, 5, 8, 11, 17, 31):
            sx, sy = 3**delta * z - 1, z - 1
            fx, tx, _kx, sigx = certificate(sx)
            gy, ty, _ky, sigy = certificate(sy)
            defect = sigy - sigx - 2 * delta
            if defect == 0:
                positive += 1
                if tx < ty:
                    fx += 'OE' * ((ty - tx) // 2)
                else:
                    gy += 'OE' * ((tx - ty) // 2)
                af, cf, df = affine(fx)
                ag, cg, dg = affine(gy)
                need(
                    df == dg and ag == 3**delta * af and cf - af == cg - ag,
                    'signature constructs a full affine identity',
                )
                need(
                    follow(sx, fx) == follow(sy, gy) == 1,
                    'constructed identity is native',
                )
            else:
                negative += 1
            # Every short native word pair is checked against the necessary condition.
            for i in range(min(tx, 8) + 1):
                af, cf, df = affine(fx[:i])
                for j in range(min(ty, 8) + 1):
                    ag, cg, dg = affine(gy[:j])
                    identity = (
                        af * 3**delta * dg == ag * df
                        and (cf - af) * dg == (cg - ag) * df
                    )
                    need(
                        not identity or defect == 0,
                        'short native identities obey the signature test',
                    )
    need(positive > 0 and negative > 0, 'both signature outcomes are calibrated')

    seed = json.loads((Path(__file__).parent / 'assets/rung25.json').read_text())
    f, g = seed['source_word'], seed['head_word']
    af, cf, df = affine(f)
    ag, cg, dg = affine(g)
    need(seed['delta'] == 25 and len(f) == len(g) == 582, 'literal rung seed shape')
    need(af == 3**279 and ag == 3**304 and df == dg, 'literal seed odd counts')
    need(ag == 3**25 * af and cg == cf + (3**25 - 1) * af, 'whole affine rung identity')
    need(
        f.startswith('EO' + 'OEO' * 2 + 'EEEEOOEO'),
        'full seed retains the two-block escape',
    )
    a, c, d = affine(S)
    alpha, beta = Q(a, d * 2**28), Q(c + 6 * d, d * 2**28) - 1
    need(Q(1, 2**22) < alpha < 1 and -1 < beta < 0, 'uniform original-price bounds')
    need(original(S) > 2**1000, 'native source lower bound gives positive head')
    need(
        3**699 > 2**1096 and c + 6 * d > a,
        'older two-block escape head is unpaid throughout the new exponent range',
    )
    rho = (1 - cg * pow(ag, -1, dg)) % dg
    need(rho % 2 == 1, 'native rung guard gives an odd numerator')
    for e in (28, 29, 64, 238, 1024):
        r2 = rho * pow(3 ** (e - 28), -1, dg) % dg
        modulus3 = 9 * a
        r3 = (6 * d + c) * pow(2**e * d, -1, modulus3) % modulus3
        w = r2 + dg * ((r3 - r2) * pow(dg, -1, modulus3) % modulus3)
        num = d * (2**e * w - 6) - c
        need(
            num > 0 and num % (9 * a) == 0 and w % 2 == 1,
            'ordinary full-source CRT guard',
        )
        original_n = num // a
        m = 2 ** (e - 28) * w - 1
        need(
            m == alpha * original_n + beta and 0 < m < original_n,
            'actual unchanged original price',
        )
        source_word = S + 'EOEE' + 'O' * (e - 4) + f
        head_word = 'O' * (e - 28) + g
        need(
            follow(original_n, source_word) == follow(m, head_word),
            'full native unbounded seed composition',
        )
        need(
            len(source_word) == e + 1647 and len(head_word) == e + 554,
            'complete certificate clocks',
        )
    n64 = original(S + 'EOEE' + 'O' * 60 + 'EO' + 'OEO' * 2 + 'EEEEOOEO')
    w64 = (follow(n64, S) + 6) // 2**64
    need(
        follow(3**61 * w64 - 1, f) == follow(3**36 * w64 - 1, g),
        'ordinary discovery guard replay',
    )
    need(
        (certificate(3**61 * w64 - 1)[1] - certificate(3**60 * w64 - 1)[1]) % 2 == 1,
        'new head repairs the opposite-phase old rung',
    )
    coef, low, low_at, odds = Q(1), Q(1), (0, 0), 0
    for clock, bit in enumerate(f, 1):
        odds += bit == 'O'
        coef = Q(3**odds, 2**clock)
        if coef < low:
            low, low_at = coef, (clock, odds)
    need(low_at == (581, 278), 'exact minimum source seed multiplier')
    need(Q(3**1189, 2**1884) > 1, 'every seed source prefix expands for e at least 238')
    coef = Q(1)
    for bit in S + 'EOEE':
        coef *= Q(3, 2) if bit == 'O' else Q(1, 2)
        need(coef >= 1, 'earlier source prefixes do not descend')

    for multiplier, carry in ((3, -1), (5, 1)):
        for n_control in (5, 17):
            head = n_control - 2 ** (n_control.bit_length() - 1)
            paths = []
            for start in (n_control, head):
                seen, current = set(), start
                while current not in seen and len(seen) < 1000:
                    seen.add(current)
                    current = (
                        (multiplier * current + carry) // 2
                        if current & 1
                        else current // 2
                    )
                need(current in seen, 'control native path reaches its cycle')
                paths.append(seen)
            need(
                paths[0].isdisjoint(paths[1]), 'true top-bit control remains unresolved'
            )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
