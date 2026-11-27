"""Exact tests of legal boundary deletion/exchange in positive-word gap sets."""
from fractions import Fraction
from itertools import combinations
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
P = HERE/"output"
inputs = json.loads((P/'geometry.json').read_text())['farey_first_returns']

def check(test, msg):
    if not test:
        raise ArithmeticError(msg)

def decode(ee, k, a):
    ai = pow(a, -1, k)
    idx = {(-n*ai)%k:n for n in ee}
    return [(idx[(i+1)%k]-idx[i]+a)//k for i in range(k)]

def values(es, a, b):
    k, aa = len(es), sum(es)
    d, c, s = 2**aa-a**k, 0, 0
    for i,e in enumerate(es):
        c += a**(k-1-i)*2**s
        s += e
    x = Fraction(b*c,d)
    xs = []
    for e in es:
        xs.append(x)
        x = (a*x+b)/2**e
    check(x == xs[0], 'rational closure')
    return xs

def legal(gaps, k, t):
    return 0 not in gaps and all(n-d < 0 or n-d in gaps for n in gaps for d in (k,t))

def reps(gaps, k):
    ee = []
    for r in range(k):
        n = r
        while n in gaps:
            n += k
        ee.append(n)
    return ee

results = []
for row in inputs:
    k, aa, a, b = row['K'], row['A'], row['a'], row['b']
    if k == 1:
        continue
    t = aa-k
    d = abs(2**aa-a**k)
    modulus = d//gcd(d,b)
    ee = [n-min(row['E']) for n in row['E']]
    rep = {n%k:n for n in ee}
    gaps = {n for n in range(max(ee)) if n < rep[n%k]}
    check(legal(gaps,k,t), 'source gap closure')
    orig = values(decode(ee,k,aa),a,b)
    check(all(x.denominator==1 and x>0 for x in orig), 'source integral')
    result = {'label':row['label'], 'K':k,'A':aa,'modulus':modulus,
              'gaps':sorted(gaps), 'source_maximum':int(max(orig)),
              'delete_tested':0, 'delete_hits':[], 'exchange_tested':0,'exchange_hits':[]}
    if a == 3 and b == -1:
        source_es = decode(ee,k,aa)
        neg = [-x for x in orig]
        check(all(3*neg[i]+1 == 2**source_es[i]*neg[(i+1)%k]
                  for i in range(k)), 'negative ordinary control')
        result['negative_ordinary_control'] = [int(x) for x in neg]
    if modulus == 1:
        result['unit_modulus'] = True
        results.append(result)
        continue
    j = pow(aa,-1,k)
    h = (j*aa-1)//k
    tau = pow(a,j,modulus)*pow(pow(2,h,modulus),-1,modulus)%modulus
    check(sum(pow(tau,n,modulus) for n in ee)%modulus==0,'source admission')
    check(gcd(tau-1,modulus)==1, 'alpha-1 is a unit')
    for size in (1,2):
        for removed in combinations(sorted(gaps),size):
            gp = gaps-set(removed)
            if not legal(gp,k,t):
                continue
            result['delete_tested'] += 1
            if sum(pow(tau,n,modulus) for n in removed)%modulus:
                continue
            es = decode(reps(gp,k),k,aa)
            check(min(es)>0,'deleted gap creates invalid word')
            xs = values(es,a,b)
            check(all(x.denominator==1 and x>0 for x in xs),'admitted deletion integral')
            result['delete_hits'].append({'removed':removed, 'word':es,
                                          'maximum':int(max(xs)),
                                          'lower_rank':max(xs)<max(orig)})
    # Add one gap and remove one: all finite legal single exchanges.
    # Every gap is <= K*t-K-t, since the complement contains <K,t>.
    for added in range(1,max(0,k*t-k-t)+1):
        if added in gaps:
            continue
        for removed in gaps:
            gp = (gaps-{removed})|{added}
            if not legal(gp,k,t):
                continue
            result['exchange_tested'] += 1
            if (pow(tau,added,modulus)-pow(tau,removed,modulus))%modulus:
                continue
            es = decode(reps(gp,k),k,aa)
            xs = values(es,a,b)
            check(min(es)>0 and all(x.denominator==1 and x>0 for x in xs),'admitted exchange integral')
            result['exchange_hits'].append({'removed':removed,'added':added,
                                            'word':es,'maximum':int(max(xs)),
                                            'lower_rank':max(xs)<max(orig)})
    results.append(result)
(P/'boundary.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps([{k:v for k,v in r.items() if k!='gaps'} for r in results],indent=2))
