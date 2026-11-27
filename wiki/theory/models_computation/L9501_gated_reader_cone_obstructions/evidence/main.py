"""Replay exact gated-reader duals and guarded branching-core pruning.

Run from the repository root:
uv run --no-sync python wiki/theory/models_computation/L9501_gated_reader_cone_obstructions/evidence/main.py
Quick mode has full coverage. Exact integer and rational arithmetic; no solver.
Expected runtime: a few seconds. The finite duals exclude only the defined
feature cones; the proof supplies their extension to finite lexicographic tuples.
"""
import json
import math
from fractions import Fraction
from pathlib import Path
from tools import Checker, evidence_parser

ASSETS=Path(__file__).resolve().parent/'assets'

def require(condition,message):
    if not condition:
        raise RuntimeError(message)

def sign(n):
    return 1 if n % 128 == 1 else -1 if n % 128 == 127 else 0

def image(n):
    s = sign(n)
    require(n > 1 and n % 115 == 98 and s, 'failed: n > 1 and n % 115 == 98 and s')
    return (243 * n - 115 * s) // 128

def literal(n):
    y = image(n)
    require((18 * n - 269) % 115 == 0 and (18 * y - 269) % 115 == 0, 'failed: (18 * n - 269) % 115 == 0 and (18 * y - 269) % 115 == 0')
    x = (18 * n - 269) // 115
    target = (18 * y - 269) // 115
    require(x > 1 and x % 18 == 13, 'failed: x > 1 and x % 18 == 13')
    z = x
    word = []
    for _ in range(7):
        require(z > 1, 'failed: z > 1')
        word.append(str(z % 2))
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    require(z == target, 'failed: z == target')
    require(''.join(word) == ('1110110' if sign(n) > 0 else '1101110'), "failed: ''.join(word) == ('1110110' if sign(n) > 0 else '1101110')")
    return y

def context(n, k):
    key = 0
    for _ in range(k):
        s = sign(n)
        if not s:
            return None
        key = 2 * key + int(s < 0)
        n = image(n)
    return key

def val2(n):
    require(n > 0, 'failed: n > 0')
    return (n & -n).bit_length() - 1

def linear(n):
    s = sign(n)
    u = n >> 7
    require(s and u > 0, 'failed: s and u > 0')
    codes = [c for c in range(64) if (c & 1) + (c >> 1 & 1) <= 1 and (c >> 2 & 1) + (c >> 3 & 1) <= 1]
    require(len(codes) == 36, 'failed: len(codes) == 36')
    bits = [int(b) for b in bin(u)[2:][::-1]]
    out = [len(bits)]
    for c0 in codes:
        for c1 in codes:
            x, y = (1, 0)
            for bit in bits:
                c = c1 if bit else c0
                x, y = ((c & 1) * x + (c >> 1 & 1) * y + (c >> 4 & 1), (c >> 2 & 1) * x + (c >> 3 & 1) * y + (c >> 5 & 1))
            require(0 <= x <= len(bits) + 1 and 0 <= y <= len(bits) + 1, 'failed: 0 <= x <= len(bits) + 1 and 0 <= y <= len(bits) + 1')
            out.extend((x, y))
    out.extend((1, val2(n - s), val2(n - s) // 7))
    require(len(out) == 2596, 'failed: len(out) == 2596')
    zero = [0] * len(out)
    return out + zero if s > 0 else zero + out

def pattern(n, k, d, lookahead):
    key = context(n, lookahead)
    require(key is not None, 'failed: key is not None')
    tail = n >> 7 * lookahead
    require(tail > 0, 'failed: tail > 0')
    word = bin(tail)[2:][::-1]
    out = []
    for orientation in (0, 1):
        ww = word[::-1] if orientation else word
        for size in range(1, k + 1):
            for value in range(2 ** size):
                w = format(value, f'0{size}b')
                positions = [j + 1 for j in range(len(ww) - size + 1) if ww[j:j + size] == w]
                for degree in range(d + 1):
                    out.append(sum((p ** degree for p in positions)))
    out.extend((1, val2(n - sign(n)), val2(n - sign(n)) // 7))
    result = [0] * (len(out) * 2 ** lookahead)
    result[key * len(out):(key + 1) * len(out)] = out
    return result

def truncated_depth(n, k):
    count = 0
    while count < k and sign(n):
        count += 1
        n = image(n)
    return count

def full_feature(n, j):
    group, index = divmod(j, 8196)
    if group != int(sign(n) < 0):
        return 0
    if index == 8193:
        return 1
    if index == 8194:
        return val2(n - sign(n))
    if index == 8195:
        return val2(n - sign(n)) // 7
    u = n >> 7
    if index == 0:
        return u.bit_length()
    pair, output = divmod(index - 1, 2)
    c0, c1 = divmod(pair, 64)
    x, y = (1, 0)
    for bit in bin(u)[2:][::-1]:
        c = c1 if bit == '1' else c0
        x, y = ((c & 1) * x + (c >> 1 & 1) * y + (c >> 4 & 1), (c >> 2 & 1) * x + (c >> 3 & 1) * y + (c >> 5 & 1))
    return (x, y)[output]

SPECS=[('linear_registers.json','linear',0,1,5192,59),
       ('patterns3.json','patterns',3,1,174,34),
       ('patterns5.json','patterns',5,1,750,110),
       ('combined.json','combined',5,1,5942,130),
       ('lookahead2.json','patterns',5,2,1500,153)]

def dual(spec):
    filename,family,m,k,columns,count=spec
    rec=json.loads((ASSETS/filename).read_text())
    require((rec['family'],rec['max_pattern'],rec['degree'],rec['lookahead'],rec['columns'])
            ==(family,m,2,k,columns),'feature specification')
    edges=rec['edges']
    require(len(edges)==count and len({r['source'] for r in edges})==count,'distinct complete edge set')
    weights=[Fraction(row['weight']) for row in edges]
    require(min(weights)>0 and sum(weights)==1,'positive normalized dual')
    den=math.lcm(*(w.denominator for w in weights))
    integer=[int(w*den) for w in weights]
    def values(n):
        if family=='linear':return linear(n)
        v=pattern(n,m,2,k)
        return v+linear(n) if family=='combined' else v
    residual=[0]*columns;flow=[0]*2**k
    for row,w in zip(edges,integer):
        n=row['source'];y=literal(n)
        require(y==row['target'] and y>n,'literal increasing edge')
        c0,c1=context(n,k),context(y,k)
        require(c0 is not None and c1 is not None,'whole lookahead guards')
        flow[c0]+=w;flow[c1]-=w
        a,b=values(n),values(y)
        require(len(a)==len(b)==columns,'all feature columns')
        for j,(x,z) in enumerate(zip(a,b)):residual[j]+=w*(x-z)
    require(max(residual)==0 and all(x==0 for x in flow),'exact nonpositive columns and context balance')
    return count

def cores():
    data=json.loads((ASSETS/'branching_cores.json').read_text())
    require(len(data)==2,'both finite branching instances')
    for rec,(expected,left) in zip(data,((339,331),(640,639))):
        src=rec['sources']
        require(len(src)==len(set(src))==expected,'finite core source count')
        for n in src:
            y=literal(n)
            require(sign(y)!=0,'both endpoints in D')
        live=list(range(len(src)))
        for raw in rec['stages']:
            chosen={int(i):j for i,j in raw.items()}
            require(set(chosen)<=set(live),'pruning acts only on remaining rows')
            for i,j in chosen.items():
                require(0<=j<16392 and full_feature(src[i],j)>full_feature(image(src[i]),j),
                        'strictly positive pruning witness')
            for j in set(chosen.values()):
                require(all(full_feature(src[i],j)>=full_feature(image(src[i]),j) for i in live),
                        'pruning feature nonnegative on the entire remaining core')
            live=[i for i in live if i not in chosen]
        require(len(live)==left==rec['remaining'],'exact unresolved-core size')
    return True

def gates_and_controls():
    count=0
    for n in range(98,2000000,115):
        if not sign(n):continue
        y=image(n)
        for k in (1,2,3):
            a,b=truncated_depth(n,k),truncated_depth(y,k)
            require((a==b==k) or a==b+1,'truncated exit-depth identity')
            count+=1
    require(count==816,'complete stated gate check window')
    margins=[]
    for a,b,start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        n=start;cycle=[]
        while n not in cycle:
            require(n>1 and len(cycle)<100,'nonterminal bounded native cycle')
            cycle.append(n);n=(a*n+b)//2 if n%2 else n//2
        require(n==start,'closed native cycle')
        margins.append(sum(n%2 for n in cycle))
    require(margins==[2,7,3,3],'positive native odd margins')
    require((243-115)//128==1 and 1%115!=98,'excluded positive fixed point')
    return True

def main():
    evidence_parser(__doc__).parse_args()
    cc=Checker()
    for spec in SPECS:
        cc.check(f"{spec[0]}: all {spec[4]} columns on {spec[5]} exact edges",dual(spec)==spec[5])
    cc.check('literal branching inputs and exact forced-zero pruning, not a feasibility verdict',cores())
    cc.check('truncated gates, fixed-point guard and native cycle controls',gates_and_controls())
    return cc.finish()

if __name__=='__main__':
    raise SystemExit(main())
