"""Exact counted-grammar and native retiming checks; no asymptotic inference."""
import itertools
import json
from pathlib import Path

B = Path(__file__).resolve().parents[1] / 'output'


CHECK_COUNT = 0


def need(ok, label):
    global CHECK_COUNT
    CHECK_COUNT += 1
    if not ok:
        raise RuntimeError(label)


def step(x, m=3, c=1):
    return (m * x + c) // 2 if x & 1 else x // 2


def trace(x, cap=10000, m=3, c=1):
    xs = [x]
    word = []
    while x != 1 and len(word) < cap:
        word.append('O' if x & 1 else 'E')
        x = step(x, m, c)
        xs.append(x)
    need(x == 1, 'finite termination certificate')
    return {'start': xs[0], 'values': xs, 'word': ''.join(word),
            't': len(word), 'o': word.count('O')}


def decode(k, d):
    if k == -1:
        return [([], e) for e in range(1 + (d >= 2))] if d >= 1 else []
    if k <= 0:
        return []
    ans = []
    q = 1
    while 3 ** (q + 1) - 2 ** (q + 2) <= k:
        r = k + 3 ** q
        indices = []
        for s in range(q):
            if r <= 0:
                break
            j = (r & -r).bit_length() - 1
            if j < 2 or j >= d or (indices and j <= indices[-1]):
                break
            indices.append(j)
            r -= 3 ** (q - 1 - s) * 2 ** j
        if len(indices) == q and r == 0:
            ans.extend((indices, e) for e in (0, 1))
        q += 1
    return ans


checks = 0
for d in range(1, 12):
    actual = set()
    for bits in itertools.product((0, 1), repeat=d-1):
        word = (0,) + bits  # E at index zero: odd grammar constant.
        m = 0
        for i, bit in enumerate(word):
            m = 3*m if bit else m + 2**i
        k = m - 2**d
        actual.add((k, sum(word)))
    predicted = set()
    for k, _ in actual:
        predicted.update((k, len(js)+e) for js, e in decode(k, d))
    need(predicted == actual, 'count-aware normal form')
    for k in range(-1, max(x[0] for x in actual)+1, 2):
        predicted_k = {(k, len(js)+e) for js, e in decode(k, d)}
        need(predicted_k == {p for p in actual if p[0] == k}, 'complete decoder')
    checks += 1

source = trace(719)
need((source['t'], source['o']) == (35, 16), 'R320 source count')
need(step(319) == 479 and step(479) == 719, 'R320 entrance')
power = {f: trace(3**f-1) for f in range(1, 9)}
J = 2*6 + 2*source['o'] - source['t']
need(J == 9, 'source phase invariant')
for f, row in power.items():
    row['J'] = 2*f + 2*row['o'] - row['t']
    need(row['J'] != J, 'all cheap powers excluded')
checks += 1

need(9**19 > 8**20, 'rigidity growth bound')
for H in range(1, 50):
    N = 60*H-3
    need(23 * 2**N * 9**H > 44 * 6**H, 'small-q separation')
    need(27*9**H > 11*6**H, 'large-q divisibility separation')
checks += 1

examples = []
for A in range(6, 99, 4):
    x = 3**A-10
    K = -10
    o = 0
    source_word = ''
    for i in range(120):
        prior = K
        letter = 'O' if x & 1 else 'E'
        source_word += letter
        if letter == 'O':
            K = 3*K + 2**i
            o += 1
        x = step(x)
        reps = decode(K, i+1)
        if not reps:
            continue
        need(2**(i+1)*x == 3**(A+o)+K, 'source affine identity')
        chosen = []
        for js, e in reps:
            b = len(js)+e
            F = A+o-b
            if F < 1:
                continue
            z = 3**F-1
            dw = ''
            for t in range(i+1):
                dw += 'O' if z & 1 else 'E'
                z = step(z)
            need(z == x and dw.count('O') == b, 'native constructed merger')
            if letter == 'O' and js and js[-1] < i:
                j = js[-1]
                need((i-j)%2 == 0, 'retiming parity')
                k0 = prior + (2**i-2**j)//3
                need((2**i-2**j)%3 == 0, 'integer retiming')
                need(any(j0 == js[:-1] for j0,_ in decode(k0,j)), 'retimed prefix')
                chosen.append({'F':F,'b':b,'j':j,'k0':k0,'indices':js,'epsilon':e,'donor_word':dw})
        if chosen:
            examples.append({'A':A,'clock':i+1,'Ocount':o,'K':K,'previous_K':prior,
                             'endpoint':x,'source_word':source_word,'donors':chosen})
        break
checks += 1

controls = []
for m,c,seed in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    x = seed
    xs = [x]
    for _ in range(1000):
        x = step(x,m,c)
        xs.append(x)
        if x == seed:
            break
    need(x == seed and 1 not in xs, 'nontrivial control cycle')
    controls.append({'m':m,'c':c,'seed':seed,'cycle':xs})
checks += 1

shadow = []
for h in [4,8,16,32,64,128,256]:
    A = 2 + 2**h
    L = h+2
    x = (pow(3,A,2**L)-10) % 2**L
    bits = []
    for _ in range(L):
        bits.append(x&1)
        x = step(x)
    need(all(bits), 'native arbitrary long O shadow')
    shadow.append({'A':str(A),'O_prefix':L})
checks += 1

result = {'checks':checks,'grammar_exhaustive_max_length':11,
          'R320_source':source,'R320_power_exits':power,
          'native_creation_examples':examples,'cycles':controls,'negative_shadow':shadow}
(B/'repair_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'checks':checks, 'creation_examples':[
    {k:r[k] for k in ['A','clock','K','previous_K']} for r in examples],
    'first_creation_detail': examples[0] if examples else None,
    'cycles':controls},indent=2))
