"""Two grouped stretches with no output length cap, on specified deep tapes.

This is only a finite first test of escape by unbounded group sizes.  A miss
does not exclude larger prime-to-six denominators or a later second boundary.
"""
import argparse
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from .scale_graph import delta, decode
from .words import info, D1, source, follow

def group(words, depths, i, j):
    return words[i] + ''.join(('1' * depths[k] + words[k] for k in range(i + 1, j)))

def entries(p, q):
    u = F(p, q)
    e = 0
    while u * 3 ** e < 4:
        a = 2
        while u * 3 ** e < F(2) ** a:
            yield (e, a, e - a, u * 3 ** e / F(2) ** a)
            a -= 1
        e += 1

def lower_phi(u):
    lo = 0
    while u * F(3) ** lo * 3 <= 1:
        lo += 1
    while u * F(3) ** (lo - 1) * 3 > 1:
        lo -= 1
    return lo

def step(u, phi, R, lo):
    kappa = u * F(3) ** phi * delta(R)
    if kappa < 1:
        return None
    budget = phi + R.count('0') - lo
    if budget < 1:
        return None
    out, status = decode(kappa, budget)
    if out is None:
        return None
    phin = phi + R.count('0') - out.count('0')
    an = len(out) - len(R)
    return dict(output=out, phi=phin, a=an, e=phin + an)

def replay(words, depths, k, l, e, a, p, q, first, second):
    R = group(words, depths, 0, k)
    S = group(words, depths, k, k + l)
    bits = '1' * depths[0] + R + '1' * depths[k] + S + '1' * depths[k + l] + '0'
    n = source(bits)
    mod = 2 ** len(bits)
    n += mod * ((-1 - n) * pow(mod, -1, q) % q)
    scale = F(p, q) * F(3) ** e / F(2) ** a
    b = scale * (n + 1) - 1
    if not (b.denominator == 1 and 0 < b < n):
        raise ValueError('Exact obligation: b.denominator == 1 and 0 < b < n')
    x, y = (n, int(b))
    ax = ay = F(1)
    for d, R, entry, out in ((depths[0], R, dict(a=a), first), (depths[k], S, first, second)):
        wi = '1' * d + R
        wo = '1' * (d - entry['a']) + out['output']
        x, y = (follow(x, wi), follow(y, wo))
        ni, oi, _ = info(wi)
        no, oo, _ = info(wo)
        ax *= F(3 ** oi, 2 ** ni)
        ay *= F(3 ** oo, 2 ** no)
        alpha = F(p, q) * F(3) ** out['e'] / F(2) ** out['a']
        if not (y + 1 == alpha * (x + 1) and ay / ax == alpha / scale):
            raise ValueError('Exact obligation: y + 1 == alpha * (x + 1) and ay / ax == alpha / scale')
    return dict(source=str(n), donor=str(b), initial_price=str(scale))

def scan(alphabet, K, denmax):
    count = 2 * K + 1
    words = [alphabet[i % 2] for i in range(count)]
    depths = [8 + i for i in range(count)]
    first_heads = []
    two = []
    entry_tests = second_tests = 0
    for k in range(1, K + 1):
        R = group(words, depths, 0, k)
        dep = D1(R)
        for q in range(5, denmax + 1):
            if gcd(q, 6) != 1 or dep % q:
                continue
            for p in range(1, 4 * q):
                if gcd(p, 6 * q) != 1:
                    continue
                u = F(p, q)
                lo = lower_phi(u)
                for e, a, phi, price in entries(p, q):
                    entry_tests += 1
                    if phi < lo:
                        continue
                    first = step(u, phi, R, lo)
                    if first is None or first['a'] > depths[k]:
                        continue
                    first_heads.append(dict(k=k, p=p, q=q, e=e, a=a, price=str(price), next_a=first['a'], next_phi=first['phi']))
                    for l in range(k + 1, K + 1):
                        S = group(words, depths, k, k + l)
                        if D1(S) % q:
                            continue
                        second_tests += 1
                        second = step(u, first['phi'], S, lo)
                        if second is None or second['a'] > depths[k + l]:
                            continue
                        witness = replay(words, depths, k, l, e, a, p, q, first, second)
                        two.append(dict(k=k, l=l, p=p, q=q, e=e, a=a, first=first, second=second, ordinary=witness))
        print(json.dumps(dict(alphabet=alphabet, k=k, entry_tests=entry_tests, first_heads=len(first_heads), two_stretch=len(two))), flush=True)
    return dict(alphabet=alphabet, depths=depths, K=K, denominator_max=denmax, entry_tests=entry_tests, second_tests=second_tests, first_heads=first_heads, two_stretch=two)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--K', type=int, default=16)
    ap.add_argument('--denmax', type=int, default=97)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    rows = []
    for alphabet in (['010', '0110110'], ['01110110', '01011110']):
        rows.append(scan(alphabet, args.K, args.denmax))
        Path(args.output).write_text(json.dumps(rows, indent=2) + '\n')
if __name__ == '__main__':
    main()
