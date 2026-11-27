"""Finite exact diagnostics for conditional heavy windows; no orbit inference."""

from collections import Counter
from fractions import Fraction
import json
from pathlib import Path
import math
from random import Random


ASSETS = Path(__file__).resolve().parent.parent / 'assets'
INPUTS = json.loads((ASSETS / 'heavy_windows.json').read_text())

def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def affine(word):
    m = a = gamma = 0
    for bit in word:
        if bit == "1":
            gamma = 3 * gamma + 2**m
            a += 1
        m += 1
    return m, a, gamma


def T(n):
    return (3*n+1)//2 if n % 2 else n//2


def e4(n):
    for _ in range(5):
        if n % 8 == 7:
            return True
        n = T(n)
    return False


def Z(word):
    return sum(2**len(run) for run in word.split("1"))


# A continuous interval of length A, reduced modulo Q, is close to uniform
# on its Q unit cells. Rounding N equally spaced points incurs O(A/N).
for j in range(2, 9):
    N = 2**j
    for q in range(1, 5):
        Q = 2**q
        for A in range(1, 128, 2):
            for offset in (-317, 0, 51, 902):
                counts = Counter(((A*u+offset)//N) % Q for u in range(N))
                tv = sum(abs(Fraction(counts[c], N)-Fraction(1, Q))
                         for c in range(Q))/2
                bound = Fraction(Q, 2*A)+Fraction(A+2, 2*N)
                check(tv <= bound, "carry total-variation bound")
print("carry total-variation bound: all finite cases passed")

# The W^k Terras residues are truncations of the rational -5069/139.
W = "10110110110"
check(affine(W) == (11, 7, 5069), "W affine map")
num, den, seen, bits = -5069, 139, {}, []
while num not in seen:
    seen[num] = len(bits)
    bit = num % 2
    bits.append(str(bit))
    num = (num-den*bit)//2
pre = seen[num]
period = "".join(bits[pre:])
check("1" in period, "nonzero rational period")
max_zero = max(map(len, ("".join(bits[:pre])+period*2).split("1")))
print(json.dumps({"residue_preperiod": pre, "residue_period": len(period),
                  "max_zero_run": max_zero}))

parameters = INPUTS['finite_sample_parameters']
check(parameters == {'seed': 20261024, 'block_counts': [2, 4, 8, 16, 32, 64],
                     'samples_per_count': 600}, 'finite sample coverage')
rng = Random(parameters['seed'])
for k in parameters['block_counts']:
    word = W*k
    m, a, gamma = affine(word)
    A, modulus = 3**a, 2**m
    residue = (-gamma*pow(A, -1, modulus)) % modulus
    check(residue == (-5069*pow(139, -1, modulus)) % modulus,
          "periodic residue identity")
    c = (A*residue+gamma)//modulus
    s, K, top = 11, 6, 45
    low = (-5069*pow(139, -1, 2**s)) % 2**s
    rho = ((low-c)*pow(A, -1, 2**s)) % 2**s
    F, j = 4*m, 2*m
    R = (m**3-1).bit_length()
    q = R+2
    Q, N = 2**q, 2**j
    highlen = F-j-q
    check(highlen > 0, "high free length")
    target = 1+2**(R+1)
    offset = (c+A*(top*2**(F+s)+rho))//2**s
    inv = pow(A, -1, Q)
    ratios, counts, minimum = [], Counter(), None
    for sample in range(parameters['samples_per_count']):
        u = rng.randrange(N)
        high = rng.randrange(2**highlen)
        carry = (A*u+offset)//N
        bridge = ((target-carry)*inv) % Q
        v = u+N*bridge+N*Q*high
        t = top*2**(F+s)+2**s*v+rho
        x0, x1 = residue+modulus*t, c+A*t
        check(((x1//2**s)//N) % Q == target, "forced output window")
        check(x0 % 2**s == low == x1 % 2**s, "common suffix")
        check(t >= 2**m, "positive finite family scale")
        check(not e4(x0) and not e4(x1), "endpoint mask")
        if sample < 3:
            x = x0
            for bit in word:
                check(x % 2 == int(bit), "exact prescribed parities")
                check(not e4(x), "all intermediate masks")
                x = T(x)
            check(x == x1, "exact endpoint simulation")
        b0, b1 = bin(x0)[2:], bin(x1)[2:]
        z0, z1 = Z(b0), Z(b1)
        check(z1 >= 2**R, "heavy output value")
        check(len(b1) >= len(b0), "expanding endpoint lengths")
        ratio = z0/(len(b0)*math.log2(len(b0)))
        ratios.append(ratio)
        counts["samples"] += 1
        if x0 % 3:
            counts["units"] += 1
            if z0 < z1:
                counts["unit_increases"] += 1
                if minimum is None or z0 < minimum[0]:
                    minimum = (z0, z1, x0, x1)
        # Simple regular conditions including group, forbidden-word and
        # residue languages. These diagnose preservation, not its proof.
        if b0.count("1") % 2 == 0:
            counts["even_digit_sum"] += 1
        if "10101" in b0:
            counts["contains_10101"] += 1
    row = {"k": k, "m": m, "R": R, "samples": dict(counts),
           "source_ratio_median": sorted(ratios)[len(ratios)//2],
           "source_ratio_max": max(ratios),
           "min_source_Z": minimum[0], "corresponding_target_Z": minimum[1]}
    print(json.dumps(row, sort_keys=True))

def first_hit(n, limit):
    for i in range(limit+1):
        if n % 8 == 7:
            return i
        n = T(n)
    return None


def lookahead_value(n, horizon=20):
    return int(first_hit(n, horizon) is None)


pairs = INPUTS['endpoint_pairs']
check(len(pairs) == 2 and {p['suffix_blocks'] for p in pairs} == {1, 3},
      'endpoint witness coverage')
for pair in pairs:
    x0, x1 = pair['x0'], pair['x1']
    blocks, suffix_blocks = pair['blocks'], pair['suffix_blocks']
    check(type(x0) is int and type(x1) is int and x0 > 0 and x1 > 0,
          'positive integer endpoints')
    sigma = W*blocks
    m, a, gamma = affine(sigma)
    A, modulus = 3**a, 2**m
    r = (-gamma*pow(A, -1, modulus)) % modulus
    c = (A*r+gamma)//modulus
    s = 11*suffix_blocks
    low = (-5069*pow(139, -1, 2**s)) % 2**s
    rho = ((low-c)*pow(A, -1, 2**s)) % 2**s
    F, j = 4*m, 2*m
    R = (m**3-1).bit_length()
    q = R+2
    check(x0 % modulus == r, 'endpoint source residue')
    t = (x0-r)//modulus
    numerator = t-45*2**(F+s)-rho
    check(numerator % 2**s == 0, 'free variable integral')
    v = numerator//2**s
    check(0 <= v < 2**F and t >= modulus, 'free variable domain and scale')
    check(x1 == c+A*t, 'affine endpoint identity')
    check(x0 % 2**s == low == x1 % 2**s, 'matched suffix')
    check((x1 >> (s+j)) % 2**q == 1+2**(R+1), 'prescribed interior output run')
    check(x0 % 3 != 0, 'unit source')
    x = x0
    for bit in sigma:
        check(x % 2 == int(bit), 'full witness parity word')
        check(not e4(x) and x % 3 != 0, 'full witness unit and E4 mask')
        nxt = T(x)
        check(lookahead_value(x) >= lookahead_value(nxt), 'upper weak on every step')
        x = nxt
    check(x == x1 and not e4(x1), 'full witness endpoint and mask')
    for side, value in [('source', x0), ('target', x1)]:
        check(pair[side+'_U'] == lookahead_value(value), 'retained upper value')
        check(pair[side+'_Z'] == Z(bin(value)[2:]), 'retained zero-run value')
    check(pair['source_Z'] < pair['target_Z'], 'heavy lower value increases')
    check(pair['source_U'] == 1 and pair['target_U'] == int(suffix_blocks == 3),
          'upper drop versus repaired equality')
    if suffix_blocks == 1:
        check(first_hit(x1, 20) == 11, 'counterexample target first hits at 11')
    print('exact endpoint witness:', blocks, suffix_blocks,
          pair['source_U'], pair['target_U'], pair['source_Z'], pair['target_Z'])

U = '10110110'
check(Fraction(3, 10)*Fraction(2**8, 3**5)
      + Fraction(7, 10)*Fraction(2**11, 3**7) == Fraction(10624, 10935),
      'inverse multiplier mean')
periods = INPUTS['periodic_blocks']
check(len(periods) == 2 and {p['target'] for p in periods} ==
      {'0000000000', '0100110101010001'}, 'periodic witness coverage')
for row in periods:
    code = row['block_code']
    check(len(code) == 40 and set(code) <= {'U', 'W'}, 'block code domain')
    beta = ''.join(U if letter == 'U' else W for letter in code)
    m, a, gamma = affine(beta)
    A, M = 3**a, 2**m
    D = A-M
    check(m == row['m'] == 413 and a == row['a'] == 262 and D > 0,
          'expanding block parameters')
    check(-gamma == row['fixed_point_numerator'] and D == row['fixed_point_denominator'],
          'exact fixed point fraction')
    residue = (-gamma*pow(A, -1, M)) % M
    check((D*residue+gamma) % M == 0, 'fixed point and Terras congruence')
    start, word = row['lsb_start'], row['target']
    check(0 < start and start+len(word) <= m, 'periodic occurrence range')
    lsb = format(residue, f'0{m}b')[::-1]
    check(lsb[start-1:start+len(word)] == '0'+word[::-1],
          'prescribed word after entry zero')
    numerator = -gamma-D*(residue % 2**start)
    check(numerator % 2**start == 0, 'rational carry integrality')
    state = numerator//2**start
    check(-D <= state < 0, 'occurrence is in the pure periodic state interval')
    check('111' not in beta+beta, 'guard through periodic joins')
    print('exact pure-periodic witness:', word, code, 'at', start)

print('All exact heavy-window diagnostics passed; finite samples prove no asymptotic claim.')
