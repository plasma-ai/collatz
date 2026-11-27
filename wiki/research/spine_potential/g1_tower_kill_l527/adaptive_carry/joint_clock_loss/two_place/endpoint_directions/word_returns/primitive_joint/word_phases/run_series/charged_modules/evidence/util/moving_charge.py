"""Exact full-prefix point charges, with raw word replay and TO controls.

All records use one original integer throughout that finite word. Asymptotic
statements in attack.md are proved separately; varying these finite sources
does not establish them. Every arithmetic guard is exact.
"""
from checks import OUT, ROOT, require
from pathlib import Path
from fractions import Fraction as F
import json
import math
import sys
HERE = Path(__file__).resolve().parent
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').exists()))
WORDS = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/assets/words.json'
sys.set_int_max_str_digits(0)

def val(n, p):
    require(n, 'moving_charge: n')
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

def out(n):
    n = abs(n)
    require(n, 'moving_charge: n')
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n

def replay(word):
    x = int(word['original_integer'])
    d0 = val(x + 1, 2)
    M = x + 1 >> d0
    edges = []
    for e in word['edges']:
        d = val(x + 1, 2)
        m = x + 1 >> d
        require(d == e['d'], "moving_charge: d == e['d']")
        for _ in range(d):
            require(x % 2, 'moving_charge: x % 2')
            x = (3 * x + 1) // 2
        R = o = 0
        bits = []
        for k in range(e['G']):
            bit = x % 2
            bits.append(bit)
            if bit:
                R *= 3
                o += 1
                x = (3 * x + 1) // 2
            else:
                R += 1 << k
                x //= 2
        dp = val(x + 1, 2)
        mp = x + 1 >> dp
        K = e['G'] + dp
        D = d + o
        require(bits[0] == bits[-1] == 0 and 2 ** K * mp == 3 ** D * m + R, 'moving_charge: bits[0] == bits[-1] == 0 and 2 ** K * mp == 3 ** D * m + R')
        edges.append((K, D, R, m, mp))
    return (d0, M, edges)

def to_word(runs):
    N = S = T = 0
    for j in range(len(runs) - 1):
        T = 3 ** runs[j] * T + 2 ** N
        N += runs[j + 1] + 1
        S += runs[j]
    modulus = 1 << N + 1
    M = ((1 << N) - T) * pow(3 ** S, -1, modulus) % modulus
    require(M % 2 and M > 0, 'moving_charge: M % 2 and M > 0')
    m = M
    edges = []
    for j in range(len(runs) - 1):
        D = runs[j]
        K = runs[j + 1] + 1
        z = 3 ** D * m + 1
        require(val(z, 2) == K, 'moving_charge: val(z, 2) == K')
        mp = z >> K
        require(mp % 3, 'moving_charge: mp % 3')
        edges.append((K, D, 1, m, mp))
        m = mp
    return (runs[0], M, edges)

def check(name, data):
    d0, M, edges = data
    N = S = T = 0
    rows = []
    to = all((e[2] == 1 for e in edges))
    for i, e in enumerate(edges):
        K, D, A, m, mp = e
        require(3 ** S * M + T == 2 ** N * m, 'moving_charge: 3 ** S * M + T == 2 ** N * m')
        if i > 0 and i + 1 < len(edges):
            X = (3 ** S * M, T, 2 ** N)
            require(math.gcd(*X) == 1, 'moving_charge: math.gcd(*X) == 1')
            H = max(X)
            coordinate_product = F(H ** 3, out(X[0]) * out(X[1]) * out(X[2]))
            require(coordinate_product == F(H ** 3, out(M * T)), 'moving_charge: coordinate_product == F(H ** 3, out(M * T))')
            future = []
            k = d = R = 0
            for h in (0, 1):
                Kh, Dh, Ah, _, mh = edges[i + h]
                R = 3 ** Dh * R + 2 ** k * Ah
                k += Kh
                d += Dh
                g = math.gcd(3 ** d, R)
                f = (3 ** d // g, 3 ** d // g, R // g)
                fX = sum((a * b for a, b in zip(f, X)))
                require(fX * g == 2 ** (N + k) * mh, 'moving_charge: fX * g == 2 ** (N + k) * mh')
                require(out(fX) == out(mh), 'moving_charge: out(fX) == out(mh)')
                future.append((max(f), mh))
            Hf, m1 = future[0]
            Hg, m2 = future[1]
            ratio1 = F(H * Hf, out(M * T * m1))
            ratio2 = F(H * Hf * Hg, out(M * T * m1 * m2))
            if to:
                require(math.gcd(T, 6) == 1, 'moving_charge: math.gcd(T, 6) == 1')
                require(T >= 3 ** (S - d0), 'moving_charge: T >= 3 ** (S - d0)')
                if 2 ** N <= 3 ** S:
                    require(H <= 3 ** d0 * M * T, 'moving_charge: H <= 3 ** d0 * M * T')
                    require(ratio1 <= F(3 ** d0 * M * Hf, out(M) * m1), 'moving_charge: ratio1 <= F(3 ** d0 * M * Hf, out(M) * m1)')
                    require(ratio2 <= F(3 ** d0 * M * Hf * Hg, out(M) * m1 * m2), 'moving_charge: ratio2 <= F(3 ** d0 * M * Hf * Hg, out(M) * m1 * m2)')
            rows.append(dict(word=name, cut=i, N=N, S=S, log2_M=math.log2(M), log2_T=math.log2(T), h=math.log2(H), hf=math.log2(Hf), hg=math.log2(Hg), log2_m1=math.log2(m1), log2_m2=math.log2(m2), mf1_minus_3h=math.log2(ratio1.numerator) - math.log2(ratio1.denominator), mf2_minus_3h=math.log2(ratio2.numerator) - math.log2(ratio2.denominator), toll_one=to))
        T = 3 ** D * T + 2 ** N * A
        S += D
        N += K
    return rows

def main():
    rows = []
    originals = json.loads(WORDS.read_text())
    for w in originals:
        rows += check(w['name'], replay(w))
    for name, runs in {'TO_ladder': [4 + j for j in range(40)], 'TO_shallow_staircase': [4 + math.isqrt(j) for j in range(40)], 'TO_binary_error': [4 + j + j.bit_count() % 2 for j in range(40)]}.items():
        rows += check(name, to_word(runs))
    require(4 * 7 == 27 + 1, 'moving_charge: 4 * 7 == 27 + 1')
    require(8 * 1 == 9 * 1 - 1, 'moving_charge: 8 * 1 == 9 * 1 - 1')
    require(32 * 1 == 25 * 1 + 7, 'moving_charge: 32 * 1 == 25 * 1 + 7')
    (OUT / 'moving_charge.json').write_text(json.dumps(rows, indent=1))
    print('Exact charged prefixes:', len(rows))
    print('All finite source and word identities passed; no asymptotic finite-source substitution.')
    for r in rows:
        if (r['word'], r['cut']) in {('regular_ramp', 16), ('shallow_burst', 6), ('TO_ladder', 32)}:
            print(r)
if __name__ == '__main__':
    main()
