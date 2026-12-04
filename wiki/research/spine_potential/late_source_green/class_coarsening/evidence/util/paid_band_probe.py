"""Diagnostic finite terminal certificates using earlier-time band budgets.

The upper ratio test is the support function of a product of simplices.
Terminal tails are not assumed to converge. Small states have the already
paid bound 256; 1 and 2 have their complete cycle price. Larger states use
the class budgets of the conditional time induction.
"""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path

a,b=2**-.25,1.5**.25
g1=(1+b)/(1-a*b);g2=(1+a)/(1-a*b)
beta={'E0':70.,'E2':95.,'C':95.,'R':129.}
OUT = Path(__file__).resolve().parent.parent / 'output'
OUT.mkdir(exist_ok=True)

def ceil(x):return -((-x.numerator)//x.denominator)
def kind(x):
    if x%4==0:return 'E0'
    if x%2==0:return 'E2'
    M=((x+1)&-(x+1)).bit_length()-1
    return 'C' if (3**M*((x+1)>>M))%4==1 else 'R'
def group(x):
    if x<=1024:return ('base',x)
    return (x.bit_length()-1,kind(x))
def price(k):
    if k[0]=='base':return g1 if k[1]==1 else g2 if k[1]==2 else 256.
    J,X=k;return beta[X]*(2**J+1)
def groups(N):
    sel=defaultdict(list)
    for x in range(ceil(N-1),ceil(2*N-1)):
        if not x&1:continue
        M=((x+1)&-(x+1)).bit_length()-1;v=(x+1)>>M
        if 3**M*v%4==3:sel[M].append((3**M*v-1)//2)
    out={}
    for M,A in sel.items():
        c=F(3,2)**M;NM=(c*N+1)/2
        lo,hi=ceil(NM-1),ceil(2*NM-1)
        O=list(range(lo+(lo%2==0),hi,2))
        out[M]=(A,O,(b/2)**M*(1+(2/3)**M/float(N)))
    return out

def probe(N):
    source=groups(F(N));xs=sorted(set(x for A,O,w in source.values() for x in O))
    rows={x:[x,0.,1.] for x in xs};out=[]
    for h in range(257):
        if h in (40,60,80,96,104,112,120,128,144,160,176,192,224,256) or 97 <= h <= 111:
            upper=0.;terms=[]
            for M,(A,O,wM) in source.items():
                D0=sum(rows[x][1] for x in O)
                A0=wM*3**M*sum(rows[x][1] for x in A)
                den=defaultdict(float);num=defaultdict(float)
                for x in O:den[rows[x][0]]+=rows[x][2]
                for x in A:num[rows[x][0]]+=wM*3**M*rows[x][2]
                def support(eta):
                    mx=defaultdict(float)
                    for y,d in den.items():
                        k=group(y);mx[k]=max(mx[k],num[y]-eta*d)
                    return A0-eta*D0+sum(price(k)*v for k,v in mx.items())
                lo=0.;hi=wM*3**M
                for _ in range(65):
                    mid=(lo+hi)/2
                    if support(mid)>0:lo=mid
                    else:hi=mid
                eta=hi;upper+=eta
                active=[]
                for y,d in den.items():
                    if y>1024 and num[y]-eta*d>1e-14:
                        active.append(y)
                terms.append({'M':M,'eta':eta,'active_nonbase_states':sorted(active),
                              'selected_nonbase_states':sorted(y for y in num if y>1024 and num[y]>0)})
            row={'N':N,'h':h,'upper':upper,'pass':upper<1.35,'terms':terms}
            out.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='terms'}),flush=True)
        if h<256:
            for row in rows.values():
                y,p,w=row;row[1]+=w;row[2]*=b if y&1 else a
                row[0]=(3*y+1)//2 if y&1 else y//2
    return out

data={str(N):probe(N) for N in (615,1024)}
(OUT/'paid_band_probe.json').write_text(json.dumps(data,indent=2)+'\n')
