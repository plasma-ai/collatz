"""Exact terminal completions and backwards diagnosis of one failed splice."""
from math import gcd
from pathlib import Path
import json
from util.terminal_linkage import data, cycle, step
from util.splice import splice_certificate

def dlog_two_unit(c, prime, h):
    """Return the unique exponent in [0,ord(2)) by prime-adic lifting."""
    if not (prime in (3, 5) and h >= 1 and (gcd(c, prime) == 1)):
        raise ValueError('Failed obligation: prime in (3, 5) and h >= 1 and (gcd(c, prime) == 1)')
    period = prime - 1
    exponent = next((e for e in range(period) if pow(2, e, prime) == c % prime))
    modulus = prime
    for _ in range(1, h):
        modulus *= prime
        lifts = [exponent + j * period for j in range(prime) if pow(2, exponent + j * period, modulus) == c % modulus]
        if not len(lifts) == 1:
            raise ValueError('Failed obligation: len(lifts) == 1')
        exponent = lifts[0]
        period *= prime
    if not pow(2, exponent, modulus) == c % modulus:
        raise ValueError('Failed obligation: pow(2, exponent, modulus) == c % modulus')
    return (exponent, period)

def smallest_completion(w, d=1, a=3, lower=1):
    A, S, Q = data(w, a)
    h = w.count('1')
    if not h > 0:
        raise ValueError('Failed obligation: h > 0')
    exponent, period = dlog_two_unit(d * S, a, h)
    threshold = A * lower + d * S
    start = max(len(w), max(threshold, 0).bit_length())
    t = exponent + max(0, (start - exponent + period - 1) // period) * period
    y = (2 ** t - d * S) // A
    c = 2 ** (t - len(w))
    if not (y > lower and A * y + d * S == Q * c):
        raise ValueError('Failed obligation: y > lower and A * y + d * S == Q * c')
    z = y
    for bit in w:
        if not z % 2 == int(bit):
            raise ValueError('Failed obligation: z % 2 == int(bit)')
        z = step(z, d, a)
    if not z == c:
        raise ValueError('Failed obligation: z == c')
    return dict(w=w, d=d, a=a, t=t, period=period, y=y, c=c, y_bits=y.bit_length(), endpoint_bits=c.bit_length())

def minimal_normalized_carry(n, y, d):
    e = 0
    found = []
    while 2 ** e * y <= 2 * n or not found:
        if (n - 2 ** e * y) % d == 0:
            found.append(((n - 2 ** e * y) // d, e))
        e += 1
        if not e <= 1000:
            raise ValueError('Failed obligation: e <= 1000')
    return min(found, key=lambda be: (abs(be[0]), be[1]))

def backward_pair():
    d = 13
    source = cycle(283, d)
    target = cycle(319, d)
    sw = ''.join((str(z % 2) for z in source))
    tw = ''.join((str(z % 2) for z in target))
    hits = []
    for i, n in enumerate(source):
        if n % 2 == 0:
            continue
        w = sw[i:] + sw[:i]
        for j, Z in enumerate(target):
            if Z % 2 == 0:
                continue
            v = tw[j:] + tw[:j]
            tr = target[j:] + target[:j]
            for keep in range(1, min(len(w), len(v))):
                R = v[-keep:]
                if R != w[-keep:]:
                    continue
                U = v[:-keep]
                Au, Su, Qu = data(U)
                endpoint = tr[len(U)]
                c = 1
                while c < endpoint:
                    if (endpoint - c) % Au == 0:
                        t = (endpoint - c) // Au
                        y = Z - Qu * t
                        if y > d:
                            cert = splice_certificate(d, n, w, y, U, len(w) - keep)
                            if not (cert is not None and cert['z'] == Z):
                                raise ValueError("Failed obligation: cert is not None and cert['z'] == Z")
                            b, e = minimal_normalized_carry(n, y, d)
                            cert.update(b=b, e=e, translation_radius=abs(b), source_radius=20, delta=Qu * t)
                            hits.append(cert)
                    c *= 2
    hits.sort(key=lambda h: (h['translation_radius'], len(h['u']), h['n'], h['z']))
    return dict(source=source, target=target, hits=hits)

def main():
    rows = []
    for w, d, a in [('110', 1, 3), ('11010', 1, 3), ('11100', 1, 3), ('11011010', 1, 3), ('110', -1, 3), ('11110111000', -1, 3), ('1110000', 1, 5), ('1100100', 1, 5)]:
        r = smallest_completion(w, d, a)
        rows.append(r)
        print('COMPLETION', w, d, a, 't', r['t'], 'ybits', r['y_bits'], 'y', r['y'] if r['y_bits'] < 100 else 'large')
    for p in (3, 5):
        for h in range(1, 5):
            modulus = p ** h
            for c in range(1, modulus):
                if c % p:
                    e, period = dlog_two_unit(c, p, h)
                    brute = next((k for k in range(period) if pow(2, k, modulus) == c))
                    if not e == brute:
                        raise ValueError('Failed obligation: e == brute')
    pair = backward_pair()
    if not pair['hits']:
        raise ValueError("Failed obligation: pair['hits']")
    if not pair['hits'][0]['translation_radius'] > 20:
        raise ValueError("Failed obligation: pair['hits'][0]['translation_radius'] > 20")
    for row in pair['hits'][:5]:
        print('BACKWARD SPLICE', json.dumps(row))
    (Path(__file__).parents[1] / 'output' / 'terminal_completion.json').write_text(json.dumps(dict(completions=rows, pair=pair), indent=2) + '\n')
    print('ALL CHECKS PASSED')
if __name__ == '__main__':
    main()
