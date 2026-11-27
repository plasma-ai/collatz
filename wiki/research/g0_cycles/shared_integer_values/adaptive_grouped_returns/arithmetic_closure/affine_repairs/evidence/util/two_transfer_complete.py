"""All net exponent changes made by at most two unit halving transfers.

This includes overlapping intervals and shared endpoints. Prefix-sum
coefficients turn each ordered two-, three-, or four-cut pattern into a
linear modular lookup, without enumerating four-tuples.
"""
import json
from fractions import Fraction as F
from itertools import permutations
from math import lcm
from pathlib import Path
from defect_surgery import ROOT, setup, numerator, need, domain


def coefficients(changes):
    height=0
    levels=[]
    for change in changes[:-1]:
        height+=change
        levels.append(F(2)**height-1)
    row=[-levels[0]]+[levels[i-1]-levels[i] for i in range(1,len(levels))]+[levels[-1]]
    den=lcm(*(x.denominator for x in row))
    return [int(x*den) for x in row],den


def pattern(es,d,cb,defect,prefix,changes):
    coeff,den=coefficients(changes)
    target=den*defect%d
    n=len(es)
    eligible=[[es[i]+change>=1 for i in range(n)] for change in changes]
    residues=[[c*p%d for p in prefix] for c in coeff]
    table={}
    queries=0
    def verify(cuts):
        trial=list(es)
        for i,delta in zip(cuts,changes):
            trial[i]+=delta
        need(min(trial)>0 and sum(trial)==sum(es),'all transfers preserve positive exponents and counts')
        ct=numerator(trial)
        need((ct-cb)%d==0,'whole determinant, not a selected prime')
        return dict(cuts=list(cuts),changes=list(changes),integer_shift=(ct-cb)//d,target=trial)
    if len(changes)==2:
        for v in range(1,n):
            u=v-1
            if eligible[0][u]:
                table.setdefault(residues[0][u],u)
            if eligible[1][v]:
                queries+=1
                u=table.get((target-residues[1][v])%d)
                if u is not None:
                    return verify((u,v)),queries
    elif len(changes)==3:
        for b in range(1,n-1):
            a=b-1
            if eligible[0][a]:
                table.setdefault(residues[0][a],a)
            if not eligible[1][b]:
                continue
            for c in range(b+1,n):
                if eligible[2][c]:
                    queries+=1
                    a=table.get((target-residues[1][b]-residues[2][c])%d)
                    if a is not None:
                        return verify((a,b,c)),queries
    else:
        need(len(changes)==4,'supported number of changed cuts')
        for c in range(2,n-1):
            b=c-1
            if eligible[1][b]:
                for a in range(b):
                    if eligible[0][a]:
                        table.setdefault((residues[0][a]+residues[1][b])%d,(a,b))
            if not eligible[2][c]:
                continue
            for z in range(c+1,n):
                if eligible[3][z]:
                    queries+=1
                    first=table.get((target-residues[2][c]-residues[3][z])%d)
                    if first is not None:
                        return verify((*first,c,z)),queries
    return None,queries


PATTERNS=[(1,-1),(-1,1),(2,-2),(-2,2)]
PATTERNS+=sorted(set(permutations((2,-1,-1))))
PATTERNS+=sorted(set(permutations((-2,1,1))))
PATTERNS+=sorted(set(permutations((1,1,-1,-1))))


def selfcheck():
    es=[4,3,4,5,3,4]
    d=2**sum(es)-3**len(es)
    weights=[];s=0
    for j,f in enumerate(es):
        weights.append(3**(len(es)-1-j)*2**s);s+=f
    prefix=[0]
    for w in weights[1:]:
        prefix.append(prefix[-1]+w)
    for changes in PATTERNS:
        cuts=list(range(len(changes)))
        trial=list(es)
        for cut,delta in zip(cuts,changes):
            trial[cut]+=delta
        defect=numerator(trial)-numerator(es)
        coeff,den=coefficients(changes)
        need(sum(c*prefix[i] for c,i in zip(coeff,cuts))==den*defect,
             'exact interval coefficient formula')
        result,_=pattern(es,d,numerator(trial),defect,prefix,changes)
        need(result is not None,'every overlap pattern has a constructed positive control')
    print('all 16 transfer patterns pass constructed positive controls',flush=True)


if __name__=='__main__':
    selfcheck()
    words=json.loads((ROOT/'assets/words.json').read_text())
    out={}
    for name in ('coprime_contents_61','sparse_certificates_179'):
        row,es,d,cb,defect,prefix=setup(words[name])
        need(domain(row), 'complete positive distinct missing-43 source')
        trials=[]
        for changes in PATTERNS:
            result,queries=pattern(es,d,cb,defect,prefix,changes)
            trials.append(dict(changes=changes,queries=queries,result=result))
        out[name]=dict(k=len(es),e=sum(es),patterns=trials,
                       repairs=sum(x['result'] is not None for x in trials))
        print(name,'patterns',len(trials),'repairs',out[name]['repairs'],
              'queries',sum(x['queries'] for x in trials),flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
