"""Replay retained witnesses without their discovery procedures."""
from fractions import Fraction as F
from pathlib import Path
import json
from .model import analyze, eligible, least, need, numerator, repaired_cost, trace, valuation

ASSETS = Path(__file__).resolve().parents[1] / 'assets/words.json'


def fixtures():
    return json.loads(ASSETS.read_text())


def check_words():
    rows = fixtures()
    words = rows['run_occupancy_words']
    need(len(words) == 83, '83 retained run-occupancy words')
    raw_passes = repaired_passes = 0
    for number, word in enumerate(words + [r['word'] for r in rows['search_words']]):
        data = analyze(word)
        y, k, t, rho = data['y'], data['K'], data['t'], data['rho']
        need(eligible(data) and min(data['exposures']) > 1, 'eligible all-steep word')
        need(bool(data['bad']), 'literal source cost rejects the word')
        if number < 83:
            ordered = sorted(y)
            need(all(z >= 2*j+5 for j, z in enumerate(ordered)), 'rank minorants')
            need(all(b-a >= 2 for a, b in zip(ordered, ordered[1:])), 'odd gap minorants')
            need(rho**6 > F(3, 2*k+3), 'unit product minorant')
            for i in range(k):
                if word[i] != 1 or word[i-1] == 1:
                    continue
                length = 0
                while word[(i+length) % k] == 1:
                    length += 1
                need(y[i] >= (1 << (length+1))-1, 'every ascent-run source size')
            first = next((h for h in range(1, 9) if any(
                least([word[(i+j) % k] for j in range(h)]) > y[i] for i in range(k))), None)
            need(first in (5, 6, 7, 8), 'first literal-window failure depth')
        else:
            need(len(data['bad']) == rows['search_words'][number-83]['violations'], 'saved search word count')
        raw = repaired = rho
        for block, r in zip(data['blocks'], data['r']):
            raw *= F(3*r+1, 3*r)
            rr = repaired_cost(block)
            need(rr < 3*(1 << (sum(block)+1)), 'repaired source upper bound')
            repaired *= F(3*rr+1, 3*rr)
        raw_passes += raw <= 1
        repaired_passes += repaired <= 1
    need((raw_passes, repaired_passes) == (70, 85), '85 exact product tests')
    small_word = [1, 2]
    for run in (4, 6, 9, 14, 21):
        small_word += [1]*run+[2]
    small_word += [3, 2]*16+[2]
    need(small_word in words, 'explicit 94-letter counterexample retained')
    small = analyze(small_word)
    need((small['K'], small['E'], small['t'], small['records']) == (94,149,13,[0]), 'small witness parameters')
    need(least([3,2,3,2,2]) == 5165 and small['y'][89] < 5165, 'small witness local rejection')
    for name in ('tuned_middle', 'product_counterexample', 'record_middle'):
        row = rows[name]
        data = analyze(row['word'])
        need(eligible(data) and min(data['exposures']) > 1, 'all-steep construction')
        need(data['records'] == row['records'] and len(data['bad']) == row['violations'], 'construction scope')
        for block, r in zip(data['blocks'], data['r']):
            trace(r, block)
        if name == 'product_counterexample':
            need((data['K'],data['E'],data['t']) == (306,485,18), 'product witness cell')
            need(repaired_cost(data['blocks'][0]) == 31, 'product witness literal source')
            need(94*3**306 > 93*(1 << 485), 'first factor alone refutes the product bound')
            need(data['bad'][0] == 1 and 2237 < min(data['y']) < 2238, 'product witness failure')
        else:
            need(all(data['r'][i] <= data['y'][i]
                     for i in list(range(15))+list(range(data['K']-18, data['K']))), 'protected prefix and suffix windows')
            trace(77671, row['word'][:32])
            end = 77671
            for e in reversed(row['word'][-18:]):
                end, remainder = divmod((1 << e)*end-1, 3)
                need(remainder == 0 and end > 0 and end % 2, 'literal inverse suffix')
            if name == 'tuned_middle':
                need(0 < data['y'][0]-77671 < F(1,10**15), 'fine source tuning')
                need(data['bad'][0] == 16 and 2222 < min(data['y']) < 2223, 'misplaced record witness')
            else:
                need((data['K'],data['E'],data['t']) == (3113,4934,18), 'record witness cell')
                need(77700 < data['y'][0] < 77701 and 77263 < min(data['y']) < 77264, 'record witness source interval')
                need(data['bad'][0] == 286, 'record witness first bad middle window')


def check_carries():
    for word in fixtures()['run_occupancy_words']:
        data = analyze(word)
        k, t, y, r, mod = data['K'], data['t'], data['y'], data['r'], data['M']
        total = F(0)
        for i, e in enumerate(word):
            j = (i+1) % k
            s, rem = divmod(3*r[i]+1, 1 << e)
            a, rem2 = divmod(s-r[j], mod[i] >> e)
            need(rem == rem2 == 0, 'integral actual window carry')
            need(1-(1 << word[(i+t) % k]) <= a <= 2, 'carry range')
            need((1 << e)*(y[j]-r[j])-3*(y[i]-r[i]) == mod[i]*a, 'shared-vertex carry equation')
            total += F(mod[i]*a, 3)/data['u'][i]
        need(total == (1/data['rho']-1)*(y[0]-r[0]), 'weighted cyclic identity')
    y, word = [31], []
    while y[-1] != 1:
        raw = 3*y[-1]+1
        e = valuation(raw)
        word.append(e)
        y.append(raw >> e)
    word += [2]*10
    y += [1]*10
    rs = [least(word[i:i+4]) for i in range(len(word)-3)]
    ms = [1 << (sum(word[i:i+4])+1) for i in range(len(rs))]
    hs = []
    for z,r,m in zip(y,rs,ms):
        h,rem = divmod(z-r,m)
        need(rem == 0 and h >= 0, 'actual ordinary transient carries')
        hs.append(h)
    need((y[5],rs[5],ms[5],hs[5]) == (121,121,128,0), 'transient birth source')
    need((y[6],rs[6],ms[6],hs[6]) == (91,27,64,1), 'transient born carry')
    need((y[30],rs[30],ms[30],hs[30]) == (3077,3077,8192,0), 'transient return')
    need(all(h > 0 for h in hs[6:30]), 'positive intervening carries')
    for n, expected_peak in ((32,61445),(64,17673600661),(128,1462120274412782355590)):
        k=n+1
        last=(3**k).bit_length()-n
        word=[1]*n+[last]
        data=analyze(word)
        t=data['t']
        need(eligible(data) and data['records'] == [0] and min(data['exposures']) > 1, 'auxiliary underlying word')
        h=[0]
        for _ in range(n-t):
            h.append((3*h[-1]+2)//2)
        h += [0]*(t+1)
        shifted=word[t:]+word[:t]
        need(len(h) == k+1 and h[0] == h[-1] == 0, 'closed auxiliary carries')
        for i,e in enumerate(shifted):
            a=(1 << e)*h[i+1]-3*h[i]
            need(1-(1 << e) <= a <= 2, 'auxiliary carry range')
        need(max(h) == expected_peak and max(h) > 3**(t-1)*data['H']/(data['H']-1), 'large auxiliary excursion')
        need(data['r'][0] > data['y'][0], 'auxiliary values are not actual window carries')


def check_envelopes():
    for k,e,hfloor,sharpfloor in ((306,485,99831,72058),(3113,4934,128086,92358)):
        rho=F(3**k, 1 << e)
        sharp=(rho+sum((F(3**j, 1 << (3**j).bit_length()) for j in range(1,k)), F(0)))/(3*(1-rho))
        height=F(k,3)/(1-rho)
        need(hfloor < height < hfloor+1 and sharpfloor < sharp < sharpfloor+1, 'exact source envelopes')
        sums=[0]+[e-(3**(k-j)).bit_length() for j in range(1,k)]+[e]
        word=[b-a for a,b in zip(sums,sums[1:])]
        need(min(word)>=1, 'extremal positive exponents')
        need(F(numerator(word),(1 << e)-3**k)==sharp, 'exact extremal source')
        need(all(3**j*(1 << e)>3**k*(1 << sums[j]) for j in range(1,k)), 'extremal record')


def check_controls():
    for seed,m,q in ((1,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),(187,3,5),(217,3,59)):
        values,word,seen=[],[],set()
        y=seed
        while y not in seen:
            need(len(word)<10000, 'control closes')
            seen.add(y); values.append(y)
            e=valuation(m*y+q);word.append(e);y=(m*y+q) >> e
        need(y==seed, 'native periodic control')
        for t in (1,2,5,13):
            for i,y in enumerate(values):
                block=[word[(i+j) % len(word)] for j in range(t)]
                r=least(block,m,q)
                need(r<=y, 'native source bound')
                trace(r,block,m,q)
