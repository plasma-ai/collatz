"""Exact finite checks for L11228; the uniform S-unit premise is not proved.

Run from the repository root with uv run --no-sync python and this path.
Full domain: all 8190 {8,9} words of lengths 1 through 12, every prefix
of their complete positive inverse/forward histories, and four native cycles.
Arithmetic is exact integer arithmetic. Expected runtime: a few seconds.
The written proof, not the finite domain, establishes the general theorem.
"""
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


CHECK = Checker(quiet=True)
P, Q = 243, 128


def require(ok, name):
    if not CHECK.check(name, bool(ok)):
        raise ArithmeticError(name)


def native(t, digits):
    x = 36 * t - 5
    for d in digits:
        require(t % Q == (19 if d == 9 else 88), 'clock chart entry residue')
        for bit in ('1110110' if d == 9 else '1101110'):
            require(x > 1 and x % 2 == int(bit), 'native positive prefix parity')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        t = (P * t - d) // Q
        require(x == 36 * t - 5, 'same-source native chart endpoint')


def history(word):
    B = len(word)
    dep = sum(d * P ** (B - 1 - i) * Q**i for i, d in enumerate(word))
    mod = Q**B
    t = dep * pow(P, -B, mod) % mod
    t = t or mod
    original = t
    for _ in range(128):
        d = -Q * t % P
        if d not in (8, 9):
            break
        prev = (Q * t + d) // P
        require(0 < prev < t, 'strictly decreasing inverse history')
        t = prev
    else:
        raise ArithmeticError('inverse reconstruction exhausted its finite cap')
    ts, digits = [t], []
    for _ in range(128):
        d = P * ts[-1] % Q
        if d not in (8, 9):
            break
        digits.append(d)
        ts.append((P * ts[-1] - d) // Q)
    else:
        raise ArithmeticError('forward replay exhausted its finite cap')
    pos = ts.index(original)
    require(digits[pos:pos + B] == list(word), 'exact prescribed word at its source')
    native(ts[0], digits)
    return ts, digits, pos


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    counts = dict(words=0, earlier_roots=0, switched=0, constant=0)
    for length in range(1, 13):
        for word in product((8, 9), repeat=length):
            ts, digits, pos = history(word)
            counts['words'] += 1
            counts['earlier_roots'] += pos > 0
            a = 115 * ts[0] - digits[0]
            for B in range(1, len(digits) + 1):
                switches = [i for i in range(1, B) if digits[i] != digits[i - 1]]
                if not switches:
                    require(a % Q**B == 0, 'constant run pays its full conductor')
                    counts['constant'] += 1
                    continue
                m0, ml = switches[0], B - switches[-1]
                b = 115 * ts[B] - digits[B - 1]
                terms = [P**B * a, -Q**B * b] + [
                    (digits[i - 1] - digits[i]) * Q**i * P ** (B - i)
                    for i in switches
                ]
                require(sum(terms) == 0, 'complete signed endpoint identity')
                content = 0
                for term in terms:
                    content = gcd(content, term)
                require(content == Q**m0 * P**ml, 'exact full primitive content')
                require(a % Q**m0 == 0 and b % P**ml == 0, 'both run divisibilities')
                U, V = a // Q**m0, b // P**ml
                require(U > 0 and V > 0, 'both nonunit endpoints retained')
                M0 = P ** (B - ml) * U
                E = Q ** (B - m0) * V - M0
                require(0 < abs(E) <= P ** (B - m0 - ml), 'alternating switch bound')
                M = max(abs(term // content) for term in terms)
                require(M0 <= M and P * M <= (P + 1) * M0, 'primitive maximum price')
                require(P * Q ** (B - m0) * V <= (P + 1) * M0, 'complete endpoint price')
                counts['switched'] += 1
    require(counts == dict(words=8190, earlier_roots=67, switched=73934, constant=16378),
            'complete declared finite domain')
    require(3**5050 > 2**7939, 'strict source-price margin at the stated constants')
    require(115**25 < 8 * 106**25, 'root transport loses less than twelve bits')
    controls = [(3, -1, 5, 3), (3, -1, 17, 11),
                (5, 1, 13, 7), (5, 1, 17, 7)]
    for mult, toll, start, length in controls:
        x, odds = start, 0
        for i in range(length):
            bit = x % 2
            odds += bit
            x = (mult * x + toll) // 2 if bit else x // 2
            require((x == start) == (i == length - 1), 'complete native control cycle')
        require((mult**odds < 2**length) == (mult == 5), 'control expansion boundary')
    print(counts)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
