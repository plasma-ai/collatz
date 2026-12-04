"""Exact native block recurrences and finite CRT lifts for the new directive."""
from fractions import Fraction
from math import log
from .common import need
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent

def native(x, a=3, eps=1):
    return (a * x + eps) // 2 if x & 1 else x // 2

def affine(word, a=3, eps=1):
    p, b, q = (1, 0, 1)
    for bit in word:
        if bit == '1':
            p, b = (a * p, a * b + eps * q)
        q *= 2
    return (p, q, b)

def replay(x, word, a=3, eps=1):
    for bit in word:
        need('x & 1 == int(bit)', x & 1 == int(bit))
        x = native(x, a, eps)
    return x

def lifts(p, q, d, residue, depth=16):
    states = [(0, ())]
    rows = []
    modulus = 1
    for n in range(1, depth + 1):
        modn = modulus * q
        inverse = pow(p, -n, modn)
        new = []
        best = None
        for C, word in states:
            for e in (0, 1):
                Cn = p * C + d * e * modulus
                r = -Cn * inverse % modn
                h = r + modn * ((residue - r) * pow(modn, -1, d) % d) if d > 1 else r
                if h == 0:
                    h = d * modn
                candidate = (h, word + (e,))
                if best is None or h < best[0]:
                    best = candidate
                new.append((Cn, word + (e,)))
        h, word = best
        hcheck = h
        for e in word:
            need('hcheck % q == -e % q', hcheck % q == -e % q)
            num = p * hcheck + d * e
            need('num % q == 0', num % q == 0)
            hcheck = num // q
        need('h % d == residue if d > 1 else True', h % d == residue if d > 1 else True)
        rows.append(dict(depth=n, count=len(new), minimum=h, word=word, end=hcheck))
        states, modulus = (new, modn)
    return rows

def block_test(words):
    vals = [affine(w) for w in words]
    p, q, b0 = vals[0]
    need('vals[1][:2] == (p, q)', vals[1][:2] == (p, q))
    delta = vals[1][2] - b0
    d = p - q
    out = dict(words=words, p=p, q=q, d=d, b=[v[2] for v in vals], delta=delta, native_residues=[-v[2] * pow(p, -1, q) % q for v in vals])
    checked = 0
    for e, w in enumerate(words):
        for ell in range(1, 51):
            ell_res = e * pow(q, -1, d) % d if d > 1 else 0
            h = q * (d * ell + ell_res) - e
            need('h % d == 0', h % d == 0)
            num = delta * h - b0
            need('num % d == 0', num % d == 0)
            x = num // d
            if x <= 0:
                continue
            xx = replay(x, w)
            hp = (p * h + d * e) // q
            need('hp * q == p * h + d * e', hp * q == p * h + d * e)
            need('Fraction(d * xx + b0, delta) == hp', Fraction(d * xx + b0, delta) == hp)
            checked += 1
    out['positive_native_checks'] = checked
    out['repetition_slope'] = log(q) / log(p / q)
    out['least_lifts'] = lifts(p, q, d, 0)
    return out

def guard():
    rows = []
    for ell in range(200):
        n = 1275 + 1296 * ell
        b = (64 * n - 33) // 81
        need('81 * b == 64 * n - 33 and 0 < b < n', 81 * b == 64 * n - 33 and 0 < b < n)
        need("replay(n, '1101') == replay(b, '1111011100')", replay(n, '1101') == replay(b, '1111011100'))
        rows.append((n, b, replay(n, '1101')))
    N0, DN = (181549864782, 188286357654)
    guard_j = []
    mod = 3 ** 27
    for j in range(27):
        X = pow(2, N0 + DN * j, mod)
        num = (1 << 36) * X + 17 * (1 << 30) - 5 * 3 ** 23
        need('num % 3 ** 23 == 0', num % 3 ** 23 == 0)
        nmod81 = num // 3 ** 23 % 81
        if nmod81 == 60:
            guard_j.append(j)
    need('guard_j == [25]', guard_j == [25])
    need('pow(2, DN * 27, mod) == 1', pow(2, DN * 27, mod) == 1)
    controls = []
    for a, eps in ((3, -1), (5, 1)):
        n, b = (1275, 1007)
        sn = []
        sd = []
        x, z = (n, b)
        for t in range(10):
            if t < 4:
                sn.append(x & 1)
                x = native(x, a, eps)
            sd.append(z & 1)
            z = native(z, a, eps)
        controls.append(dict(a=a, eps=eps, source_word=sn, donor_word=sd, source_at4=x, donor_at10=z))
        need('x != z', x != z)
    return dict(words=['1101', '1111011100'], affines=[affine('1101'), affine('1111011100')], tests=len(rows), first=rows[0], j_mod27=guard_j, controls=controls)

def main():
    rows = [block_test(('110', '101')), block_test(('11110111000', '11110110100'))]
    need('short least lift', rows[0]['least_lifts'][-1]['minimum'] == 891711488)
    need('long least lift', rows[1]['least_lifts'][-1]['minimum'] == 327492379906455598604195840176449561296826625759231)
    need('short affine cylinders', rows[0]['native_residues'] == [3, 1])
    need('long affine cylinders', rows[1]['native_residues'] == [2031, 1647])
    for r in rows:
        need('minimum sequence', all((a['minimum'] <= b['minimum'] for a, b in zip(r['least_lifts'], r['least_lifts'][1:]))))
    g = guard()
    need('guard first witness', g['first'] == (1275, 1007, 2153))
    print('all block words through depth 16 and the broadened native guard checked')
