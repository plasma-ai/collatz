"""Exact first tests for balanced subsequences and an actual S3 mask.

The universal claims are proved in L1215 and L1216. These finite checks compare
subsequence counts on actual guarded positive integer endpoints, and check
the prefix-discrepancy lemma exhaustively on short words.
"""
from itertools import permutations, product
from math import comb
from pathlib import Path
import argparse
import json
import random


from support_checks_common import CHECKER, require as need, output_file


perms = list(permutations(range(3)))
index = {p: i for i, p in enumerate(perms)}
identity = index[(0, 1, 2)]
p0, p1 = (1, 0, 2), (1, 2, 0)
compose = [[index[tuple(q[p[i]] for i in range(3))] for q in perms]
           for p in perms]
digit = (index[p0], index[p1])


def summary(word):
    z = o = c01 = balance = lo = hi = 0
    group = identity
    for bit in word:
        if bit == '1':
            c01 += z
            o += 1
            balance += 1
        else:
            z += 1
            balance -= 1
        lo = min(lo, balance)
        hi = max(hi, balance)
        group = compose[group][digit[int(bit)]]
    return z, o, c01, balance, lo, hi, group


full = [summary(f'{b:08b}') for b in range(256)]
first = [summary(bin(b)[2:]) for b in range(256)]
group_byte = [[compose[g][full[b][6]] for b in range(256)]
              for g in range(6)]


def counts(n):
    data = n.to_bytes((n.bit_length()+7)//8, 'big')
    z, o, c01, balance, lo, hi, group = first[data[0]]
    for byte in memoryview(data)[1:]:
        bz, bo, bp, bd, bl, bh, _ = full[byte]
        c01 += bp+z*bo
        z += bz
        o += bo
        lo = min(lo, balance+bl)
        hi = max(hi, balance+bh)
        balance += bd
        group = group_byte[group][byte]
    need(z+o == n.bit_length() and o == n.bit_count(), 'byte count fidelity')
    return {'length': z+o, 'counts': [z, o, comb(z, 2), c01,
                                    z*o-c01, comb(o, 2)],
            'twice_max_prefix_discrepancy': max(-lo, hi), 'group': group,
            'group_permutation': perms[group]}


patterns = [''.join(bits) for d in range(1, 5) for bits in product('01', repeat=d)]
checked = 0
for length in range(11):
    for bits in product('01', repeat=length):
        word = ''.join(bits)
        dp = {'': 1, **{p: 0 for p in patterns}}
        balance = discrepancy2 = 0
        for bit in word:
            for p in reversed(patterns):
                if p[-1] == bit:
                    dp[p] += dp[p[:-1]]
            balance += 1 if bit == '1' else -1
            discrepancy2 = max(discrepancy2, abs(balance))
        for p in patterns:
            d = len(p)
            # |N_p - 2^-d binom(length,d)| <= 3 E binom(length,d-1).
            left = 2*abs((1 << d)*dp[p]-comb(length, d))
            right = 3*discrepancy2*(1 << d)*comb(length, d-1)
            need(left <= right, 'prefix-discrepancy subsequence estimate')
        if length and word[0] == '1':
            byte = counts(int(word, 2))
            need(byte['counts'] == [dp[p] for p in ('0','1','00','01','10','11')],
                 'byte subsequence fidelity')
            need(byte['group'] == summary(word)[6], 'byte group fidelity')
        checked += 1
print(json.dumps({'short_words_checked': checked}), flush=True)

sigma = '110'*6+'10'
m, a, b, D = 20, 1594323, 4301599, 545747
parser = argparse.ArgumentParser()
parser.add_argument('--L', type=int, default=8)
parser.add_argument('--R', type=int, default=20000)
parser.add_argument('--F-scale', type=int, default=42)
parser.add_argument('--seeds', type=int, default=3)
args = parser.parse_args()
s, L, R = 64, args.L, args.R
F = args.F_scale*R*L
r = b*pow(2, -(s+m*R*L), D) % D
z0 = next(r+k*D for k in range(6) if (r+k*D) % 6 == 3)
low = -b*pow(D, -1, 1 << s) % (1 << s)
results = []
for seed in range(args.seeds):
    V = (1 << F)+random.Random(seed).getrandbits(F)
    z = z0+6*D*V
    rows = []
    for j in range(L+1):
        S = s+m*R*(L-j)
        numerator = (pow(a, R*j)*z << S)-b
        need(numerator % D == 0, 'integer endpoint')
        n = numerator//D
        need(n > 0 and n % 3 == 1 and n % (1 << s) == low,
             'positive unit endpoint with the guarded rational suffix')
        value = counts(n)
        value['index'] = j
        value['identity_mask_value_01'] = value['counts'][3] if value['group'] == identity else 0
        rows.append(value)
    all_increase = [j for j in range(1, L+1)
                    if all(rows[j]['counts'][k] > rows[j-1]['counts'][k]
                           for k in range(6))]
    good_mask = [j for j in all_increase if rows[j]['group'] == identity]
    for j in good_mask:
        need(rows[j]['identity_mask_value_01'] > rows[j-1]['identity_mask_value_01'],
             'actual identity-mask lower increase')
    result = {'seed': seed, 'all_six_increase_at': all_increase,
              'identity_mask_guaranteed_increase_at': good_mask, 'endpoints': rows}
    results.append(result)
    print(json.dumps({k:v for k,v in result.items() if k != 'endpoints'}), flush=True)

out = {'short_words_checked': checked,
       'sigma': sigma, 'a': a, 'b': b, 'D': D, 's': s, 'L': L, 'R': R,
       'F': F, 'F_scale': args.F_scale, 'z0': z0, 'group_elements': perms,
       'sampling': 'V=2^F+Random(seed).getrandbits(F)', 'results': results}
output_file('subsequence_chains.json').write_text(json.dumps(out, indent=2)+'\n')
need(any(len(row['all_six_increase_at']) == L for row in results),
     'at least one retained sample increases all length-one and two subsequences')
need(any(row['identity_mask_guaranteed_increase_at'] for row in results),
     'actual nontrivial S3 mask accepts an increasing endpoint')
print(json.dumps({'checks': 'PASS'}), flush=True)

raise SystemExit(CHECKER.finish())
