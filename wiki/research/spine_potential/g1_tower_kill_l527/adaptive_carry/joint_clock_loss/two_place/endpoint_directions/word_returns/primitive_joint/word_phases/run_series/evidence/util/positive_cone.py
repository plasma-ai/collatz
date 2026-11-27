"""Primitive positive two-coordinate certificates for one full-prefix source.

The full TO word gives M=-Phi (mod 2^N). A lattice pair a,b>=0 with
 a-b*Phi=0 (mod 2^N) implies 2^N <= a+b*M for a positive integer M.
Euclidean semiconvergents produce the candidate; it is NOT assumed that
one unbounded source-independent margin exists. Every gcd clock loss is paid.
"""
from checks import OUT, ROOT, require
from pathlib import Path
import json, math, sys
from hankel_pade import schedules
sys.set_int_max_str_digits(0)

def candidate(r, q):
    require(0 < r < q and r % 2 == 1, 'positive_cone: 0 < r < q and r % 2 == 1')
    pairs = [(q, 0), (r, 1), (0, q)]
    x, bx = (q, 0)
    y, by = (r, 1)
    while y:
        div = x // y
        if bx >= 0 and by < 0:
            t0 = (x - bx) // (y - by)
            for t in {0, div, max(0, min(div, t0)), max(0, min(div, t0 + 1))}:
                a = x - t * y
                b = bx - t * by
                require(a >= 0 and b >= 0 and ((a - r * b) % q == 0), 'positive_cone: a >= 0 and b >= 0 and ((a - r * b) % q == 0)')
                pairs.append((a, b))
        x, y = (y, x - div * y)
        bx, by = (by, bx - div * by)
        if bx >= 0:
            pairs.append((x, bx))
    a, b = min(pairs, key=lambda v: max(v))
    require(a >= 0 and b >= 0 and (a + b > 0) and ((a - r * b) % q == 0), 'positive_cone: a >= 0 and b >= 0 and (a + b > 0) and ((a - r * b) % q == 0)')
    return (a, b)

def cert(r, N):
    q = 1 << N
    a, b = candidate(r, q)
    g = math.gcd(a, b)
    vg = (g & -g).bit_length() - 1
    A = a // g
    B = b // g
    clock = N - vg
    H = max(A, B)
    require((A - r * B) % (1 << clock) == 0, 'positive_cone: (A - r * B) % (1 << clock) == 0')
    return {'N': N, 'clock': clock, 'v2_gcd': vg, 'odd_gcd': str(g >> vg), 'height_bits': H.bit_length(), 'margin': round(clock - math.log2(H), 3), 'margin_floor': clock - H.bit_length(), 'A': str(A), 'B': str(B)}

def word_residue(runs, J, mult=3):
    d0 = runs[0]
    N = J + sum(runs[1:J + 1])
    q = 1 << N
    sig = 0
    r = 0
    for l, d in enumerate(runs[:J]):
        sig += d
        r = (r + pow(2, l + sig - d0, q) * pow(pow(mult, sig, q), -1, q)) % q
    require(r % 2 == 1, 'positive_cone: r % 2 == 1')
    return (r, N)

def brute_check():
    cases = 0
    for N in range(1, 10):
        q = 1 << N
        for r in range(1, q, 2):
            a, b = candidate(r, q)
            brute = min((max(r * B % q, B) for B in range(1, q + 1)))
            require(max(a, b) == brute, 'positive_cone: max(a, b) == brute')
            cases += 1
    return cases

def main():
    out = {'brute_cases': brute_check(), 'schedules': [], 'negative_source_controls': []}
    sch = schedules(T=600)
    for name in ('AP slope 1', 'Sturmian slope 3/2', 'random incr {0,1,2}', 'random incr {0,2}', 'slow sqrt'):
        for J in (8, 16, 24, 32, 48, 64, 96):
            r, N = word_residue(sch[name], J)
            row = {'schedule': name, 'J': J, **cert(r, N)}
            out['schedules'].append(row)
        print(name, [(x['J'], x['N'], x['margin']) for x in out['schedules'] if x['schedule'] == name], flush=True)
    for M in (1, 7, 48333903, 166851727):
        for N in (8, 16, 32, 64, 128, 256):
            row = {'M': M, **cert(-M % (1 << N), N)}
            require(1 << row['clock'] <= int(row['A']) + int(row['B']) * M, "positive_cone: 1 << row['clock'] <= int(row['A']) + int(row['B']) * M")
            require(row['margin'] <= math.log2(M + 1) + 0.001, "positive_cone: row['margin'] <= math.log2(M + 1) + 0.001")
            out['negative_source_controls'].append(row)
        print('integer control', M, [(x['N'], x['margin']) for x in out['negative_source_controls'] if x['M'] == M], flush=True)
    (OUT / 'positive_cone.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
