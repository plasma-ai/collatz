"""Exact finite evidence for L11229; its uniform estimate remains a premise.

Domain: all 8190 binary words through length 12, their complete native
inverse/forward histories, every labeled arc prefix, and four control cycles.
Run from the repository root. Expected runtime: a few seconds.
"""
from fractions import Fraction
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


CHECK = Checker(quiet=True)
P, Q, R = 243, 128, 115


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ArithmeticError(label)


def outpart(n):
    n = abs(n)
    require(n > 0, 'nonzero coordinate before removing its prime parts')
    for prime in (2, 3):
        while n % prime == 0:
            n //= prime
    return n


def history(word):
    B = len(word)
    mod = Q**B
    deposit = sum(e * P ** (B - 1 - j) * Q**j for j, e in enumerate(word))
    residue = -R * deposit * pow(P, -B, mod) % mod
    y = residue + mod * ((106 - residue) * pow(mod, -1, R) % R)
    original = y
    require(y > 0 and y % R == 106, 'positive ordinary source in its full chart')
    for _ in range(128):
        candidates = []
        for e in (0, 1):
            num = Q * y - R * e
            if num > 0 and num % P == 0:
                prev = num // P
                if prev % Q == (0 if e == 0 else Q - 1):
                    candidates.append(prev)
        require(len(candidates) <= 1, 'unique inverse predecessor')
        if not candidates:
            break
        require(candidates[0] < y, 'positive inverse height decreases')
        y = candidates[0]
    else:
        raise ArithmeticError('inverse reconstruction exhausted its finite cap')
    ys, letters = [y], []
    for _ in range(128):
        rem = ys[-1] % Q
        if rem not in (0, Q - 1):
            break
        e = int(rem == Q - 1)
        letters.append(e)
        ys.append((P * ys[-1] + R * e) // Q)
    else:
        raise ArithmeticError('forward reconstruction exhausted its finite cap')
    pos = ys.index(original)
    require(letters[pos:pos + B] == list(word), 'unchanged prescribed native word')
    t = (ys[0] + 9) // R
    x = 36 * t - 5
    for j, e in enumerate(letters):
        require(t % Q == (19 if e == 0 else 88), 'clock entry residue')
        for bit in ('1110110' if e == 0 else '1101110'):
            require(x > 1 and x % 2 == int(bit), 'every native shortcut prefix')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        t = (ys[j + 1] + 9) // R
        require(x == 36 * t - 5, 'actual native endpoint at the unchanged source')
    return ys, letters, pos


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    counts = dict(words=0, earlier_roots=0, correction=0, homogeneous=0)
    for B in range(1, 13):
        for word in product((0, 1), repeat=B):
            ys, es, pos = history(word)
            counts['words'] += 1
            counts['earlier_roots'] += pos > 0
            zs = [(P + Q) * y + Q + R * e for y, e in zip(ys, es)]
            for z in zs:
                require(z % R == 9 and gcd(z, R) == 1, 'full coefficient content guard')
            for L in range(1, len(zs)):
                sigma = (2 * es[L - 1] - 1) if es[L] == es[L - 1] else 0
                require(Q * zs[L] == P * zs[L - 1] + Q * R * sigma,
                        'exact complementary label recurrence')
                js = [j for j in range(1, L + 1) if es[j] == es[j - 1]]
                r = sum(es[j] != es[j - 1] for j in range(1, L + 1))
                require(len(js) + r == L, 'complementary counts pay the missing endpoint')
                if not js:
                    require(zs[0] % Q**L == 0, 'homogeneous arc pays its conductor')
                    counts['homogeneous'] += 1
                    continue
                m0, ml = js[0], L - js[-1]
                terms = [P**L * zs[0], -Q**L * zs[L]] + [
                    R * (2 * es[j - 1] - 1) * Q**j * P ** (L - j) for j in js
                ]
                require(sum(terms) == 0, 'full signed source identity')
                content = 0
                for term in terms:
                    content = gcd(content, term)
                require(content == Q**m0 * P**ml, 'exact full primitive gcd')
                require(zs[0] % Q**m0 == 0 and zs[L] % P**ml == 0,
                        'both boundary divisibilities')
                U, V = zs[0] // Q**m0, zs[L] // P**ml
                M0 = P ** (L - ml) * U
                E = Q ** (L - m0) * V - M0
                require(0 < abs(E) < P ** (L - m0 - ml + 1) <= M0,
                        'full signed correction price')
                M = max(abs(term // content) for term in terms)
                require(M0 <= M < 2 * M0, 'both nonunit endpoints priced')
                outside = 1
                for term in terms:
                    outside *= outpart(term // content)
                require(outside == R**len(js) * outpart(U) * outpart(V),
                        'coefficient 115 paid at every correction')
                require(outside <= R**len(js) * U * V, 'complete outside-part ceiling')
                require(min(abs(terms[0]), abs(terms[1])) > sum(abs(t) for t in terms[2:]),
                        'both endpoints dominate every correction subsum')
                counts['correction'] += 1
    require(counts == dict(words=8190, earlier_roots=67, correction=73969, homogeneous=8153),
            'complete declared finite domain')
    require(115**101 < 2**700, 'seven bits pay the full correction coefficient')
    require(3**50 > 2**79, 'ell is strictly greater than nine tenths')
    a = Fraction(5869, 1000)
    require(a - Fraction(8929, 1000) * Fraction(5, 8) == Fraction(2307, 8000),
            'ordinary selected branch margin')
    require(a - 17 + Fraction(18071, 1000) * Fraction(5, 8) == Fraction(1307, 8000),
            'alternating selected branch margin')
    for mult, toll, start, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                      (5, 1, 13, 7), (5, 1, 17, 7)):
        x, odds = start, 0
        for j in range(length):
            odds += x % 2
            x = (mult * x + toll) // 2 if x % 2 else x // 2
            require((x == start) == (j == length - 1), 'complete native control cycle')
        require((mult**odds < 2**length) == (mult == 5), 'actual control multiplier')
    print(counts)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
