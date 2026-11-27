"""Exact terminal and generalized mixed-area first tests."""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import importlib.util
import json

LEDGER_PATH = Path(__file__).resolve().parents[3] / 'evidence/util/ledger.py'
SPEC = importlib.util.spec_from_file_location('first_loss_ledger', LEDGER_PATH)
L = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(L)
R = L.ROWS
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)



def dependent(v, w):
    return all(v[i]*w[j] == v[j]*w[i] for i in range(len(v)) for j in range(i))


def state(rec, d):
    a, order = rec['a'], rec['order']
    r = [L.rho(x, d) for x in a]
    b = [(x-t)/d for x, t in zip(a, r)]
    B = lambda v: R.apply_A(rec['word'], L.prefix(v, order), rec['m'])
    f = B(b)
    h0 = [rec['y'][i]-2*L.prefix(a, order)[i] for i in range(len(a))]
    h = [x+2*z for x,z in zip(h0, L.prefix(r, order))]
    k = [(x-rec['c'])/(2*d) for x in R.apply_A(rec['word'], h, rec['m'])]
    L.need(f == [-x for x in k], 'full shared-row terminal identity')
    v = [(x-L.rho(x, 2))/2 for x in b]
    w = [(x-L.rho(x, 3))/3 for x in b]
    return dict(d=d, b=b, f=f, h=h, k=k, total=sum(f),
                dependent=dependent(v,w), zero2=not any(v), zero3=not any(w),
                survives12=all(x>=L.rho(x,12*d) for x in a))


def controls():
    result=[]
    for rec in L.main():
        rows=[]
        for d in (1,2,4,8,16,32,64,128,256,512):
            row=state(rec,d)
            if d == 1 or (rec['terminal'] and d == rec['terminal']['d']) or (
                    row['dependent'] and row['survives12']):
                rows.append(row)
        result.append(dict(name=rec['name'],m=rec['m'],c=rec['c'],q=rec['q'],
                           word=rec['word'],a=rec['a'],rows=rows))
        terminal=rec['terminal']
        print(rec['name'],'q',rec['q'],'terminal',terminal,
              'initial',rows[0]['dependent'], 'zeros',[(r['d'],r['zero2'],r['zero3']) for r in rows if r['dependent'] and r['survives12']],flush=True)
    return result


def bounded():
    count=0
    stats={(m,c):dict(words=0,positive_distinct=0,integer=0,terminal_states=0) for m,c in product((3,5),(1,-1))}
    integer=[]
    for K in range(1,9):
        for tup in product(range(1,5),repeat=K):
            count+=1
            word=list(tup)
            if word != min(word[j:]+word[:j] for j in range(K)):
                continue
            for m,c in stats:
                s=stats[m,c]; s['words']+=1
                num,q=R.reduced(*R.cycle(word,m,c))
                if min(num)<=0 or len(set(num))!=K:
                    continue
                s['positive_distinct']+=1
                if q!=1:
                    continue
                s['integer']+=1
                lower=1 if min(num)==1 else 3
                rec=L.source('bounded',word,m,c,lower)
                L.need(all(x>=0 and x.denominator==1 for x in rec['a']),'integer nonnegative rank excess')
                rows=[]; d=1
                while d<=max(1,max(rec['a'])):
                    row=state(rec,d)
                    if max(row['b'])<6:
                        s['terminal_states']+=1
                        L.need(all(x.denominator==1 for x in row['b']),'terminal digits')
                        rows.append(row)
                    d*=2
                integer.append(dict(m=m,c=c,word=word,y=num,rows=rows))
        print('bounded K',K,'raw words',count,flush=True)
    L.need(count==87380,'entire e<=4,K<=8 box')
    print('BOUNDED',stats,flush=True)
    return dict(raw_words=count,stats={str(k):v for k,v in stats.items()},integer=integer)


def main():
    data=dict(controls=controls(),bounded=bounded())
    (OUT/'terminal.json').write_text(json.dumps(data,default=str,indent=2)+'\n')
    return data
