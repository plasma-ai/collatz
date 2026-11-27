"""Exact finite test of balanced rational tails for polynomial digit counts.

This is a test of the non-heavy mechanism; it does not certify general
polynomial-configuration comparison. Every endpoint is an actual integer.
"""
from pathlib import Path
from fractions import Fraction
import json
import random


from support_checks_common import CHECKER, require as need, output_file


word = '110'*6+'10'
m = len(word)
a = 3**13
b = 0
for i,c in enumerate(word):
    if c == '1':
        b = 3*b+(1 << i)
D = a-(1 << m)
need((a,b,m,D) == (1594323,4301599,20,545747), 'affine coefficients')
half_period = 272873
need(pow(2,half_period,D) == D-1, 'half-period complements the binary digits')
c0 = (-b) % D-D
c = c0
ones = 0
pair_counts = [0]*4
for i in range(2*half_period):
    pair_counts[c*pow(D,-1,4) % 4] += 1
    bit = c % 2
    ones += bit
    c = (c-bit*D)//2
    if c == c0:
        need(i+1 == 2*half_period, 'no early return in the full residue cycle')
need(c == c0 and ones == half_period, 'balanced full exact tail period')
need(pair_counts == [136436,136437,136437,136436], 'exact length-two tail frequencies')
need(a**250 > 2**5151, 'log2(a)-20 is greater than 151/250')
need(151*(2*half_period) > 5000*2**14, 'positive gains for all patterns of length at most 14')
need('111' not in word*3, 'cyclic guard')
s, L, R = 64, 8, 5000
BL = L*R
F = 42*R*L
res = (-b*pow(D,-1,1 << s)) % (1 << s)
n = res
for bit in (word*3)[:m+7]:
    need(n % 2 == int(bit), 'fixed-point parity prefix')
    n = (3*n+1)//2 if n & 1 else n//2
r = b*pow(2,-(s+m*BL),D) % D
z0 = next(r+q*D for q in range(6) if (r+q*D) % 6 == 3)
results = []
for seed in range(3):
    V = (1 << F)+random.Random(seed).getrandbits(F)
    z = z0+6*D*V
    values = []
    pattern_counts = []
    for j in range(L+1):
        S = s+m*R*(L-j)
        num = (pow(a,R*j)*z << S)-b
        need(num % D == 0, 'integral endpoint')
        n = num//D
        need(n > 0 and n % 3 == 1 and n % (1 << s) == res,
             'positive guarded unit with the common low residue')
        count1 = n.bit_count()
        count0 = n.bit_length()-count1
        values.append((count0,count1))
        mask = (1 << (n.bit_length()-1))-1
        pair = []
        for pattern in range(4):
            lo = n if pattern & 1 else ~n
            hi = n >> 1 if pattern & 2 else ~(n >> 1)
            pair.append((lo & hi & mask).bit_count())
        pattern_counts.append(pair)
    good = [j for j in range(1,L+1)
            if all(values[j][i] > values[j-1][i] for i in (0,1))]
    need(good == list(range(1,L+1)), 'all eight digit-count increases in this retained test')
    row = {'seed':seed, 'counts_0_1':values, 'both_increase_at':good,
           'pair_counts_00_01_10_11':pattern_counts,
           'all_pairs_increase_at':[j for j in range(1,L+1)
                                   if all(pattern_counts[j][i] > pattern_counts[j-1][i]
                                          for i in range(4))],
           'ones_increase_at':[j for j in range(1,L+1) if values[j][1] > values[j-1][1]],
           'zeros_increase_at':[j for j in range(1,L+1) if values[j][0] > values[j-1][0]]}
    results.append(row)
    print(json.dumps(row), flush=True)
out = {'checks':'PASS', 'word':word, 'a':a, 'b':b, 'D':D, 'm':m,
       'fixed_point':str(Fraction(-b,D)), 'half_period':half_period,
       'tail_pair_counts_00_01_10_11':pair_counts,
       's':s,'L':L,'R':R,'F':F,'z0':z0,'sampling':'V=2^F+Random(seed).getrandbits(F)',
       'results':results}
output_file('balanced_digit_counts.json').write_text(json.dumps(out,indent=2)+'\n')

raise SystemExit(CHECKER.finish())
