"""Exact first tests for the second ATTACK; scratch, not independent review."""
from checks import require
from fractions import Fraction as F
from math import gcd, log, log2, sqrt
from pathlib import Path
import json
from flint import fmpz_mat
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def affine(word, a=3, c=1):
    A, B, Q = (1, 0, 1)
    for e in word:
        if e == '1':
            A, B = (a * A, a * B + c * Q)
        Q *= 2
    return (A, B, Q)

def actual(x, word, a=3, c=1):
    for e in word:
        require(x % 2 == int(e), 'x % 2 == int(e)')
        x = (a * x + c) // 2 if x % 2 else x // 2
    return x

def realizer(word, a=3, c=1):
    A, B, Q = affine(word, a, c)
    x = -B * pow(A, -1, Q) % Q
    return x or Q

def h(e, j, l):
    if l == 0:
        return 1
    return int(fmpz_mat([[e[j + i + s] for s in range(l)] for i in range(l)]).det())

def d(e, y, j, l):
    return int(fmpz_mat([[e[j + i + s] for s in range(l + 1)] for i in range(l)] + [[y[j + s] for s in range(l + 1)]]).det())

def bordered_checks(e, y, p, q, R):
    count = nz = 0
    ratios = []
    for l in range(1, min(18, (len(e) - 4) // 2)):
        for j in range(min(40, len(e) - 2 * l - 2)):
            dl = d(e, y, j, l + 1)
            d1, d2 = (d(e, y, j + 1, l), d(e, y, j + 2, l))
            H, H0, H1 = (h(e, j + 2, l), h(e, j, l + 1), h(e, j + 1, l + 1))
            require(p * dl * H == q * (H0 * d2 - H1 * d1), 'p * dl * H == q * (H0 * d2 - H1 * d1)')
            require(dl % q ** (l + 1) == 0, 'dl % q ** (l + 1) == 0')
            require(d1 % q ** l == d2 % q ** l == 0, 'd1 % q ** l == d2 % q ** l == 0')
            require(p * (dl // q ** (l + 1)) * H == H0 * (d2 // q ** l) - H1 * (d1 // q ** l), 'p * (dl // q ** (l + 1)) * H == H0 * (d2 // q ** l) - H1 * (d1 // q ** l)')
            hy = h(y, j, l + 2)
            require((-1) ** (l + 1) * R ** (l + 1) * dl == q ** (l + 1) * hy, '(-1) ** (l + 1) * R ** (l + 1) * dl == q ** (l + 1) * hy')
            count += 1
            nz += bool(dl * H * H0 * H1)
            if H:
                ratios.append(abs(F(H0, p * H)))
    return dict(cases=count, all_terms_nonzero=nz, largest_transition_ratio=str(max(ratios)))

def block_checks():
    families = [('GE', ['1110110', '1101110']), ('Z98', ['110', '101']), ('Z2187', ['11110111000', '11110110100'])]
    out = []
    for name, words in families:
        p, c0, q = affine(words[0])
        p1, c1, q1 = affine(words[1])
        require((p, q) == (p1, q1), '(p, q) == (p1, q1)')
        R, delta = (p - q, c1 - c0)
        for a, c in [(3, 1), (3, -1), (5, 1)]:
            laws = [affine(w, a, c) for w in words]
            for code in range(32):
                word = ''.join((words[code >> i & 1] for i in range(5)))
                x = realizer(word, a, c)
                require(actual(x, word, a, c) == F(laws[0][0] ** 5 * x + affine(word, a, c)[1], laws[0][2] ** 5), 'actual(x, word, a, c) == F(laws[0][0] ** 5 * x + affine(word, a, c)[1], laws[0][2] ** 5)')
        ys = []
        for code in range(32):
            e = [code >> i & 1 for i in range(5)]
            w = ''.join((words[t] for t in e)) + words[0]
            x = realizer(w)
            bankA, bankB, bankQ = (1, 0, 1)
            original = x
            for i, b in enumerate(e):
                y = F(R * x + c0, delta)
                if name in ('Z98', 'Z2187'):
                    require(y.denominator == 1, 'y.denominator == 1')
                xp = actual(x, words[b])
                yp = F(R * xp + c0, delta)
                require(q * yp == p * y + R * b, 'q * yp == p * y + R * b')
                require(delta * bankQ * y == R * (bankA * original + bankB) + c0 * bankQ, 'delta * bankQ * y == R * (bankA * original + bankB) + c0 * bankQ')
                if i >= 1:
                    require(y.denominator == 1, 'y.denominator == 1')
                    ys.append(int(y))
                    require((y + b) % q == 0, '(y + b) % q == 0')
                if name == 'Z2187':
                    z = y / R
                    require(z.denominator == 1 and z % 16 == 13 * b % 16, 'z.denominator == 1 and z % 16 == 13 * b % 16')
                    require(x % 2048 == (2031 if b == 0 else 1647), 'x % 2048 == (2031 if b == 0 else 1647)')
                bankA, bankB, bankQ = (p * bankA, p * bankB + (c0 + delta * b) * bankQ, q * bankQ)
                x = xp
        out.append(dict(name=name, words=words, p=p, q=q, R=R, c0=c0, delta=delta, y_after_entry_residues=sorted(set((y % R for y in ys))), native_rate=0.75 * log(q) - log(p / q), controls={str((a, c)): [affine(w, a, c) for w in words] for a, c in [(3, -1), (5, 1)]}))
    return out

def main():
    out = {'blocks': block_checks()}
    fx = json.loads((ASSETS / 'ge_fixture.json').read_text())
    y = [int(fx['y0'])]
    e = list(map(int, fx['word']))
    require(36 * y[0] == 115 * int(fx['original']) + 251, "36 * y[0] == 115 * int(fx['original']) + 251")
    actual(int(fx['original']), ''.join(('1101110' if bit else '1110110' for bit in e)))
    for b in e:
        require((243 * y[-1] + 115 * b) % 128 == 0, '(243 * y[-1] + 115 * b) % 128 == 0')
        y.append((243 * y[-1] + 115 * b) // 128)
    out['border_GE'] = bordered_checks(e, y, 243, 128, 115)
    y = [1]
    e = []
    for _ in range(150):
        e.append(y[-1] % 2)
        y.append((3 * y[-1] + e[-1]) // 2)
    out['border_U32'] = bordered_checks(e, y, 3, 2, 1)
    (HERE / 'attack_tests.json').write_text(json.dumps(out, indent=2))
    return out
