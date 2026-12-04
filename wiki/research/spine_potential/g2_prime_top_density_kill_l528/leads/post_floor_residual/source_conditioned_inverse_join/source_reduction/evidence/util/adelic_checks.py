"""Exact rational block identities, finite 2-adic congruences and two-window separation."""
from support import require
from fractions import Fraction as F
import itertools, json, sys
BLOCKS = {0: '1101110', 1: '1110110'}
CB = {0: 287, 1: 251}
RES = {0: 91, 1: 39}

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def realizer(word):
    k = len(word)
    mod = 2 ** (7 * k)
    s = F(0)
    for j, i in enumerate(word):
        s += F(CB[i] * 128 ** j, 243 ** (j + 1))
    num, den = (s.numerator, s.denominator)
    y0 = -num * pow(den, -1, mod) % mod
    return (y0, s)

def follow(y0, word):
    ys = [y0]
    x = y0
    for i in word:
        for bit in BLOCKS[i]:
            if x & 1 != int(bit):
                return None
            x = T(x)
        ys.append(x)
    return ys

def check_a(K):
    out = []
    for k in range(1, K + 1):
        bad = 0
        for word in itertools.product((0, 1), repeat=k):
            y0, s = realizer(word)
            ys = follow(y0, word)
            if ys is None:
                bad += 1
                continue
            yk = ys[-1]
            if y0 + s != F(128, 243) ** k * yk:
                bad += 1
            mod = 2 ** (7 * k)
            beta = F(128, 243)
            B2 = sum((beta ** j * (1 if i == 1 else 0) for j, i in enumerate(word)))
            B2 = sum((beta ** j * ((CB[i] - 251) // 36) for j, i in enumerate(word)))
            rhs = F(-27 * (115 * y0 + 251), 460)
            diff = B2 - rhs
            n, d = (diff.numerator, diff.denominator)
            if d % 2 == 0:
                bad += 1
                continue
            v = 0
            while n % 2 == 0 and n != 0:
                n //= 2
                v += 1
            if n != 0 and v < 7 * k - 2:
                bad += 1
            for m in range(k):
                tail = sum((beta ** (j - m) * ((CB[i] - 251) // 36) for j, i in enumerate(word) if j >= m))
                rem = F(-27 * (115 * ys[m] + 251), 460)
                dd = tail - rem
                n2, d2 = (dd.numerator, dd.denominator)
                if d2 % 2 == 0:
                    bad += 1
                    break
                v2 = 0
                while n2 % 2 == 0 and n2 != 0:
                    n2 //= 2
                    v2 += 1
                if n2 != 0 and v2 < 7 * (k - m) - 2:
                    bad += 1
                    break
        out.append({'k': k, 'words': 2 ** k, 'failures': bad})
    return out

def check_b():
    lam = F(243, 128)
    W0 = (F(2264, 3105), F(84, 115))
    W1 = (F(37, 115), F(1003, 3105))
    w = max(W0[1] - W0[0], W1[1] - W1[0])
    gaps = [W0[0] - W1[1], W1[0] + 1 - W0[1]]
    return {'lambda_times_width': str(lam * w), 'float': float(lam * w), 'min_gap': str(min(gaps)), 'min_gap_float': float(min(gaps)), 'at_most_one_child': lam * w < min(gaps)}
