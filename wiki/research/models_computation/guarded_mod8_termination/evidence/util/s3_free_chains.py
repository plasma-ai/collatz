"""Finite S3 first test, avoiding exponentially long whole rational periods.

All values and guarded segments are replayed on actual positive integers.
The heavy block changes carry, instead of requiring a return to the same carry.
"""
from pathlib import Path
import json
import random


from support_checks_common import CHECKER, require as need, output_file


def edges(bit):
    p = (1, 0, 2) if bit == '0' else (1, 2, 0)
    e = []
    for layer in (0, 1, 2):
        for q in range(3):
            if bit == '0' or layer != 1:
                e.append((3*layer+q, 3*layer+p[q], 2 if layer == 1 else 1))
            if bit == '1' and layer < 2:
                e.append((3*layer+q, 3*(layer+1)+q, 1))
    return e


EDGES = {bit: edges(bit) for bit in '01'}


def forward(word):
    v = [1]+[0]*8
    for bit in word:
        z = [0]*9
        for p, q, w in EDGES[bit]:
            z[q] += w*v[p]
        v = z
    return v


def backward(word):
    v = [0]*9
    v[0] = v[7] = 1
    for bit in reversed(word):
        z = [0]*9
        for p, q, w in EDGES[bit]:
            z[p] += w*v[q]
        v = z
    return v


def T(n):
    return (3*n+1)//2 if n & 1 else n//2


def guard(n):
    if n <= 0 or n % 3 == 0:
        return False
    for _ in range(5):
        if n % 8 == 7:
            return False
        n = T(n)
    return True


def build(L, seed):
    rng = random.Random(seed)
    Q = 9**L
    width = Q.bit_length()+28
    carry = (Q-1)//2
    value, offset = 1, 1
    heavy = {}

    def append(v, length):
        nonlocal value, offset, carry
        need(0 <= v < 1 << length, 'finite input block')
        value += v << offset
        offset += length
        carry = (carry+Q*v) >> length

    def tail(target, residue=None):
        lo = max(0, -(-(target*(1 << width)-carry)//Q))
        hi = min((1 << width)-1, ((target+1)*(1 << width)-carry-1)//Q)
        if residue is None:
            v = rng.randrange(lo, hi+1)
        else:
            lo += (residue-lo) % 3
            v = lo+3*rng.randrange((hi-lo)//3+1)
        append(v, width)
        need(carry == target, 'prescribed common carry')

    for i in range(1, L+1):
        Ci = 9**(L-i)
        tail(Ci)
        tail(Ci)  # exit-side random tail, below the heavy block
        R = 160*i
        d = 9**i
        cprime = pow(2, -R, d)
        v = ((1 << R)*cprime-1)//d
        need(v*d == (1 << R)*cprime-1, 'zero-block exact divisibility')
        heavy[i] = (offset, R)
        append(v, R)
        need(carry == cprime*9**(L-i), 'heavy block changes carry exactly')
        tail(carry)  # entrance-side random tail, above the heavy block
    final_residue = (-value*pow(pow(2, offset, 3), -1, 3)) % 3
    tail(Q-1, final_residue)
    t = value
    need(t.bit_length() == offset and t % 3 == 0 and t & 1, 'canonical unit-compatible source')
    xs = [(9**j*t << (9+3*(L-j))) - 5 for j in range(L+1)]
    vals, accepted = [], []
    for j, n in enumerate(xs):
        need(guard(n), 'guarded endpoint')
        word = bin(n)[2:]
        row = forward(word)
        vals.append(row[0]+row[7])
        if j:
            pos, R = heavy[j]
            pos += 9+3*(L-j)
            hi, lo = len(word)-pos-R, len(word)-pos
            need(word[hi:lo] == '0'*R, 'heavy output on actual numeral')
            left, right = forward(word[:hi]), backward(word[lo:])
            acc = any(left[3+p] and right[3+p] for p in range(3))
            if acc:
                need(vals[-1] >= 1 << R, 'accepted heavy lower bound')
                need(vals[-1] > vals[-2], 'accepted endpoint is a strict increase')
                accepted.append(j)
    for j in range(L):
        n = xs[j]
        for parity in (1, 1, 0):
            need(guard(n) and n % 2 == parity, 'every finite shortcut step guarded')
            n = T(n)
        need(n == xs[j+1], 'exact endpoint replay')
    return {'L': L, 'seed': seed, 't_hex': hex(t), 't_bits': t.bit_length(),
            'heavy_lengths': [heavy[j][1] for j in range(1, L+1)],
            'accepted': accepted,
            'strict_increases': [j for j in range(1, L+1) if vals[j] > vals[j-1]],
            'Y_hex': [hex(v) for v in vals],
            'Y_log2_floor': [v.bit_length()-1 for v in vals]}


input_rows = json.loads((Path(__file__).resolve().parent.parent /
                             'assets' / 's3_chain_inputs.json').read_text())
expected = {(r['L'], r['seed']): r['hex'] for r in input_rows['s3_free_chains']}
results = []
for L in (8, 10, 12):
    counts = []
    for seed in range(8):
        row = build(L, seed)
        need(row['t_hex'] == expected[L,seed], 'regenerated exact finite source matches retained input')
        results.append(row)
        counts.append(len(row['accepted']))
    print(json.dumps({'L': L, 'accepted_counts': counts,
                      'example_bits': results[-1]['t_bits'],
                      'example_logs': results[-1]['Y_log2_floor']}), flush=True)
output_file('s3_free_chains.json').write_text(json.dumps(results, indent=2)+'\n')

raise SystemExit(CHECKER.finish())
