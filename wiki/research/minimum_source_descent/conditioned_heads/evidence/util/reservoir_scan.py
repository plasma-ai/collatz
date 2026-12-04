"""All admitted profitable smooth slopes for a fixed reservoir."""
from fractions import Fraction as F
import gmpy2
from gmpy2 import mpz
from .words import cylinder_residue

def slopes(M, negative, core=1):
    result = []
    for e in range(-1 if negative else 0, 3 * M + 2):
        for a in range(-1, 3 * M + 2):
            p = core * F(3) ** e / F(2) ** a
            if p < 1:
                result.append((e, a, p))
    return result

def scan(word, M=3, negative=False, core=1, reservoir=1):
    sourcebits = '110' * M + ''.join(('110' if c == 'A' else '101' for c in word))
    bits = sourcebits if core == 1 else '110' * M + ''.join(('110' if c == 'A' else '011' for c in word))
    N = len(bits)
    realizer_bits = sourcebits + '110'
    r = cylinder_residue(realizer_bits)
    mod = mpz(1) << len(realizer_bits)
    r3 = 1 if negative else 0
    n = r + mod * ((r3 - r) * gmpy2.invert(mod, 9) % 9)
    if not n:
        n = 9 * mod
    if not n % 9 == r3:
        raise ValueError('evidence obligation failed')
    if not ((n + 5) % (mpz(1) << 3 * M + 1) == 0 and (n + 5) % (mpz(1) << 3 * M + 2) != 0):
        raise ValueError('evidence obligation failed')
    x = n if core == 1 else 5 * (n + 3) // 2
    xs = [x]
    os = [0]
    oo = 0
    for bit in bits:
        if not x % 2 == int(bit):
            raise ValueError('evidence obligation failed')
        if bit == '1':
            x = 3 * x + 1 >> 1
            oo += 1
        else:
            x >>= 1
        xs.append(x)
        os.append(oo)
    hits = []
    for e, a, p in slopes(M, negative, core):
        if negative and e >= 0:
            continue
        num = (n + 5) * p.numerator
        if not num % p.denominator == 0:
            raise ValueError('evidence obligation failed')
        b = num // p.denominator - reservoir
        if not b >= 0:
            raise ValueError('evidence obligation failed')
        ob = 0
        shift = int(core == 5)
        for s in range(N + shift - a + 1):
            t = s + a - shift
            if t >= 0 and b == xs[t] and (ob + e == os[t]):
                if not b > 0:
                    raise ValueError('evidence obligation failed')
                hits.append(dict(e=e, a=a, price=str(p), source_steps=t, head_steps=s, source_odds=os[t], head_odds=ob))
                break
            if s == N + shift - a:
                break
            if b & 1:
                b = 3 * b + 1 >> 1
                ob += 1
            else:
                b >>= 1
    return sorted(hits, key=lambda h: h['source_steps'])
