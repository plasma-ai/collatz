"""Deterministic charts checks; see the evidence index for scope."""
from checks import require
import json
import math
from pathlib import Path
from recurrences import bm
from cyclotomic import homogeneous
from height import primitive_forward
BASE = Path(__file__).resolve().parents[1] / 'output'

def offset(w):
    a, b, c = (1, 0, 1)
    for e in w:
        if e == '1':
            a *= 3
            b = 3 * b + c
        c *= 2
    return (a, b, c)

def one(p, q, k, words, chart, physical):
    a, b, c, d, vmin = chart
    aa, bb, cc = physical
    B = 2 * k
    bits = [i % 2 for i in range(B)]
    h, C = bm(bits)
    F = primitive_forward(C)
    J = B - h
    require(B >= k * h and h == 2, 'charts: B >= k * h and h == 2')
    deposits = [(p - q) * (d + e) // c for e in (0, 1)]
    require(all((c * deposits[e] == (p - q) * (d + e) for e in (0, 1))), 'charts: all((c * deposits[e] == (p - q) * (d + e) for e in (0, 1)))')
    E = 0
    mod = 1
    for e in bits:
        E = p * E + deposits[e] * mod
        mod *= q
    v = -E * pow(p ** B, -1, mod) % mod
    while v < vmin:
        v += mod
    v0 = v
    x0 = a * v + b
    ys = [c * v + d]
    xs = [x0]
    require(cc * ys[0] == aa * x0 + bb, 'charts: cc * ys[0] == aa * x0 + bb')
    for e in bits:
        z = p * v + deposits[e]
        require(z % q == 0, 'charts: z % q == 0')
        v = z // q
        x = xs[-1]
        for ch in words[e]:
            require(x > 1 and x % 2 == int(ch), 'charts: x > 1 and x % 2 == int(ch)')
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        require(x == a * v + b and x > 1, 'charts: x == a * v + b and x > 1')
        xs.append(x)
        ys.append(c * v + d)
    require(all((q * ys[i + 1] == p * ys[i] + (p - q) * bits[i] for i in range(B))), 'charts: all((q * ys[i + 1] == p * ys[i] + (p - q) * bits[i] for i in range(B)))')
    N = sum((F[i] * ys[i] for i in range(h + 1)))
    require(N > 0 and N % q ** J == 0, 'charts: N > 0 and N % q ** J == 0')
    Ay = homogeneous(F, p, q)
    By = q ** h * N - Ay * ys[0]
    A = aa * Ay
    BB = bb * Ay + cc * By
    require(A * x0 + BB == cc * q ** h * N, 'charts: A * x0 + BB == cc * q ** h * N')
    g = math.gcd(A, BB)
    v2g = (g & -g).bit_length() - 1
    v2c = (cc & -cc).bit_length() - 1
    qbits = q.bit_length() - 1
    require(q == 2 ** qbits, 'charts: q == 2 ** qbits')
    V = qbits * B + v2c - v2g
    require((A * x0 + BB) // g % 2 ** V == 0, 'charts: (A * x0 + BB) // g % 2 ** V == 0')
    power = 2 * (k - 2)
    require(p ** ((k - 1) * power) > q ** ((k - 1) * power) * (2 * q) ** power * k, 'charts: p ** ((k - 1) * power) > q ** ((k - 1) * power) * (2 * q) ** power * k')
    Hbound_per_h = 1 + math.log2(k) / (2 * (k - 2))
    floor = qbits - (math.log2(p) + Hbound_per_h) / k
    require(((ys[0] + 1) * p**h * 2**h)**power * k**h > q**(B * power),
            'charts: exact powered source-height bound')
    return dict(p=p, q=q, k=k, words=words, B=B, h=h, source_v=str(v0), source_x=str(x0), source_y=str(ys[0]), source_bits=ys[0].bit_length(), uniform_floor_per_B=floor, source_floor=floor * B, N=str(N), content=str(g), primitive_precision=V, physical_pair=[str(A // g), str(BB // g)], steps=sum((len(words[e]) for e in bits)), deposits=deposits)

def main():
    require(offset('110') == (9, 5, 8) and offset('101') == (9, 7, 8), "charts: offset('110') == (9, 5, 8) and offset('101') == (9, 7, 8)")
    require(offset('11110111000') == (2187, 2363, 2048), "charts: offset('11110111000') == (2187, 2363, 2048)")
    require(offset('11110110100') == (2187, 2491, 2048), "charts: offset('11110110100') == (2187, 2491, 2048)")
    rows = [one(243, 128, 10, ('1110110', '1101110'), (36, -5, 115, -9, 1), (115, 251, 36)), one(9, 8, 26, ('110', '101'), (2, -5, 1, 0, 3), (1, 5, 2)), one(2187, 2048, 130, ('11110111000', '11110110100'), (128, -17, 139, 0, 1), (139, 2363, 128))]
    for r in rows:
        print({k: v for k, v in r.items() if k not in ('source_v', 'source_x', 'source_y', 'N', 'physical_pair')}, flush=True)
    (BASE / 'charts.json').write_text(json.dumps(rows, indent=2) + '\n')
