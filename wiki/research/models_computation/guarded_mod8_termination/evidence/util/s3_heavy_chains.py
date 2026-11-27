"""Exact tests of the conditional S3 heavy-window construction.

Each random upper buffer fixes its outgoing common carry and its input
residue modulo 3. Its own endpoint has a prescribed low 1, immediately
above its heavy zero window. Thus conditioning on every other buffer
leaves an actual arithmetic progression of free upper words.
"""
from itertools import permutations
from pathlib import Path
import json
import random


from support_checks_common import CHECKER, require as need, output_file


P = ((1, 0, 2), (1, 2, 0))
perms = list(permutations(range(3)))
perm_index = {p:i for i,p in enumerate(perms)}


def act(word, state):
    for bit in word:
        state = P[int(bit)][state]
    return state


def edges(bit):
    p = P[bit]
    result = []
    for layer in range(3):
        for q in range(3):
            if bit == 0 or layer != 1:
                result.append((3*layer+q, 3*layer+p[q], 2 if layer == 1 else 1))
            if bit == 1 and layer < 2:
                result.append((3*layer+q, 3*(layer+1)+q, 1))
    return result


EDGES = (edges(0), edges(1))


def value(word):
    vector = [1]+[0]*8
    for bit in word:
        following = [0]*9
        for p,q,weight in EDGES[int(bit)]:
            following[q] += weight*vector[p]
        vector = following
    return vector[0]+vector[7]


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
    width = 128*L+256
    source, offset, carry = 1, 1, (Q-1)//2
    heavy = {}
    upper = {}

    def append(v, length):
        nonlocal source, offset, carry
        need(0 <= v < 1 << length, 'finite block')
        source += v << offset
        offset += length
        carry = (carry+Q*v) >> length

    def candidates(target, modulus, residue):
        low = max(0, -(-(target*(1 << width)-carry)//Q))
        high = min((1 << width)-1,
                   ((target+1)*(1 << width)-carry-1)//Q)
        low += (residue-low) % modulus
        count = (high-low)//modulus+1
        need(count > 0, 'nonempty exact constrained carry interval')
        return low, count

    for i in range(1, L+1):
        d = 9**(L-i)
        low, count = candidates(d, 3, 0)
        v = low+3*(count//2)
        incoming = carry//d
        own_lower = incoming+9**i*v-(1 << width)
        need(0 < own_lower < 1 << width, 'a genuine exit 1 below the heavy window')
        append(v, width)
        need(carry == d, 'fixed entry carry')

        R = 16*3**(i-1)
        cprime = pow(2, -R, 9**i)
        v = ((1 << R)*cprime-1)//9**i
        need(v*9**i == (1 << R)*cprime-1, 'exact zero-window input')
        heavy[i] = (offset, R)
        append(v, R)
        need(carry == cprime*d, 'fixed post-window carry')

        target = carry
        parity = (1-cprime) % 2
        low, count = candidates(target, 6, 3*parity)
        v = low+6*rng.randrange(count)
        own_upper = cprime+9**i*v-cprime*(1 << width)
        need(own_upper % 2 == 1, 'prescribed entry 1 immediately above the heavy window')
        need(v % 3 == 0, 'the random buffer cannot change source residue modulo 3')
        upper[i] = {'offset':offset, 'width':width, 'cprime':cprime,
                    'low':low, 'count':count}
        append(v, width)
        need(carry == target, 'random upper buffer fixes its outgoing carry')

    residue = -source*pow(pow(2, offset, 3), -1, 3) % 3
    low, count = candidates(Q-1, 3, residue)
    append(low+3*(count//2), width)
    need(carry == Q-1, 'fixed final carry')
    need(source.bit_length() == offset and source % 3 == 0 and source % 2 == 1,
         'finite canonical odd source divisible by 3')
    endpoints = [(9**j*source << (9+3*(L-j)))-5 for j in range(L+1)]
    values = []
    accepted = []
    for j,n in enumerate(endpoints):
        word = bin(n)[2:]
        need(guard(n), 'guarded endpoint')
        values.append(value(word))
        if j:
            position,R = heavy[j]
            position += 9+3*(L-j)
            high,low = len(word)-position-R, len(word)-position
            need(word[high:low] == '0'*R and word[high-1] == '1',
                 'exact heavy zeros and immediate upper entry 1')
            exit_distance = word[low:].index('1')
            phase = act(word[:high-1], 0)
            phase = act('0'*(R+exit_distance), phase)
            phase = act(word[low+exit_distance+1:], phase)
            if phase == 1:
                accepted.append(j)
                need(values[j] >= 1 << R, 'designated path contributes its heavy weight')
                need(values[j] > values[j-1], 'accepted heavy endpoint increases')
    for j in range(L):
        n = endpoints[j]
        for bit in (1,1,0):
            need(guard(n) and n % 2 == bit, 'every individual guarded shortcut step')
            n = T(n)
        need(n == endpoints[j+1], 'exact full endpoint connection')

    # Conditional first test on the final upper buffer: only its free value varies.
    data = upper[L]
    fiber_counts = [0]*6
    sampler = random.Random(1000+seed)
    for _ in range(120):
        v = data['low']+6*sampler.randrange(data['count'])
        out = data['cprime']+9**L*v-data['cprime']*(1 << width)
        need(out % 2 == 1 and 0 <= out < 1 << width, 'conditional actual output word')
        word = f'{out >> 1:0{width-1}b}'
        g = tuple(act(word, q) for q in range(3))
        fiber_counts[perm_index[g]] += 1
    return {'L':L, 'seed':seed, 'source_hex':hex(source),
            'source_bits':source.bit_length(), 'buffer_width':width,
            'heavy_lengths':[heavy[i][1] for i in range(1,L+1)],
            'designated_accepted':accepted,
            'strict_increases':[j for j in range(1,L+1) if values[j] > values[j-1]],
            'value_log2_floor':[v.bit_length()-1 for v in values],
            'conditional_group_counts_120':fiber_counts}


input_rows = json.loads((Path(__file__).resolve().parent.parent /
                             'assets' / 's3_chain_inputs.json').read_text())
expected = {(r['L'], r['seed']): r['hex'] for r in input_rows['s3_heavy_chains']}
results = []
for L in (4,6,8):
    for seed in range(3):
        result = build(L,seed)
        need(result['source_hex'] == expected[L,seed], 'regenerated exact finite source matches retained input')
        results.append(result)
        print(json.dumps({k:v for k,v in result.items() if k != 'source_hex'}), flush=True)
need(any(len(r['designated_accepted']) >= 3 for r in results),
     'the retained first test includes three distinct designated increases')
output_file('s3_heavy_chains.json').write_text(json.dumps({
    'checks':'PASS', 'group_elements':perms, 'results':results}, indent=2)+'\n')

raise SystemExit(CHECKER.finish())
