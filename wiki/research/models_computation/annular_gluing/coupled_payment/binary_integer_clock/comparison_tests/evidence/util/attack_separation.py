"""Exact first tests of repeated-window and past-residue source separation.

This reads the retained minimizers as witnesses; it does not recompute minima.
"""
from fractions import Fraction as F
import json
import sys
import random
from pathlib import Path

P, Q, R = 243, 128, 115
FIXTURE = Path(__file__).resolve().parents[3] / 'evidence/assets/height_minima.json'
OUT = Path(sys.argv[1]) / 'attack_separation.json'


def need(test, label):
    if not test:
        raise AssertionError(label)


def source(word):
    n = len(word)
    modulus = Q**n
    carry = sum(int(e) * Q**i * P**(n-1-i) for i, e in enumerate(word))
    residue = -R * carry * pow(P, -n, modulus) % modulus
    return residue + modulus * ((106-residue) * pow(modulus, -1, R) % R)


def encode(x):
    return [x.numerator, x.denominator]


def inspect(y0, word, detailed=False):
    need(y0 > 0 and y0 % R == 106, 'native positive integer')
    ys = [y0]
    offsets = [F(0)]
    for e in word:
        e = int(e)
        need(ys[-1] % Q == (-e) % Q, 'literal source phase')
        ys.append((P * ys[-1] + R*e) // Q)
        offsets.append((P * offsets[-1] + R*e) / Q)
    n = len(word)
    best = F(0)
    sharp = F(0)
    where = None
    checks = 0
    for i in range(n):
        for j in range(i+1, n):
            length = 0
            while j + length < n and word[i+length] == word[j+length]:
                length += 1
            if not length:
                continue
            bound = F(Q**(length+j), P**j)
            stronger = (Q**length - offsets[j] + offsets[i]) / (F(P,Q)**j-F(P,Q)**i)
            need(y0+1 > bound and y0 >= stronger, 'repeat source inequality')
            if bound > best:
                best, where = bound, [i,j,length]
            sharp = max(sharp, stronger)
            for b in range(length+1):
                a = length-b
                delta = ys[j+b]-ys[i+b]
                need(delta % (Q**a * P**b) == 0, 'two-sided divisibility')
                need(delta * Q**b == P**b * (ys[j]-ys[i]), 'transport collapse')
                need(F(Q**a*P**b) * F(Q,P)**(j+b) == bound, 'same lower bound at every split')
                checks += 1
    past_count = 0
    for t in range(1,n+1):
        carry = sum(int(e) * Q**i * P**(t-1-i) for i,e in enumerate(word[:t]))
        z = R * carry * pow(Q,-t,P**t) % P**t
        need(ys[t] % (P**t) == z, 'past residue')
        if Q**t > y0+1:
            need(ys[t] == z, 'least past residue beyond original height')
            past_count += 1
    target = Q*64**(n-1)-1
    out = {'N': n, 'y': y0, 'word': word, 'best_repeat_bound_for_y_plus_one': encode(best),
           'sharp_repeat_bound_for_y': encode(sharp), 'maximizing_repeat': where,
           'repeat_implies_GH': best >= target+1 or sharp >= target,
           'two_sided_checks': checks, 'least_past_residue_count': past_count}
    if detailed:
        out['trajectory'] = ys
    return out


rows = json.loads(FIXTURE.read_text())
tests = [inspect(row['least_y'], row['delta_word'], detailed=True) for row in rows]
rng = random.Random(7107)
samples = []
for _ in range(300):
    n = rng.randrange(8,43)
    word = ''.join(str(rng.randrange(2)) for _ in range(n))
    samples.append(inspect(source(word),word))
report = {'minimizers': tests, 'random_survivors': samples,
          'minimizers_imply_GH': [r['N'] for r in tests if r['repeat_implies_GH']],
          'total_two_sided_checks': sum(r['two_sided_checks'] for r in tests+samples),
          'total_least_past_checks': sum(r['least_past_residue_count'] for r in tests+samples)}
OUT.write_text(json.dumps(report, indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('minimizers','random_survivors')}))
for n in [3,5,10,18,30,42]:
    row = tests[n-1]
    bound = F(*row['sharp_repeat_bound_for_y'])
    print(n, row['word'], 'source_bits', row['y'].bit_length(), 'sharp_repeat', encode(bound),
          'repeat_location', row['maximizing_repeat'], 'past_checks', row['least_past_residue_count'])
