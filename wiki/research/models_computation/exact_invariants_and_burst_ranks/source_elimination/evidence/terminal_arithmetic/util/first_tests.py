"""Exact original-fixed tests; finite outputs are not a coverage theorem."""
from fractions import Fraction as F
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1]/'output'
COUNT=0
def ck(b,s):
    global COUNT
    COUNT+=1
    if not b: raise ArithmeticError(s)
def T(n,m=3,c=1): return (m*n+c)//2 if n%2 else n//2
def v(n,p):
    s=0
    while n%p==0: n//=p;s+=1
    return s
def path(n,cap=10000,m=3,c=1):
    rows=[];a,b,d=1,0,1;w='';seen=set()
    for t in range(cap+1):
        rows.append((n,a,b,d,w))
        if n==1 or n in seen: return rows
        seen.add(n);p=n%2
        if p: a*=m;b=m*b+c*d
        d*=2;w+='O' if p else 'E';n=T(n,m,c)
    raise ArithmeticError('finite orbit cap exhausted')
def form(row):return F(row[1],row[3]),F(row[2],row[3])
def pair_first(k,r):
    x=3**k-1;z=3**(k-r)-1
    pp=path(x);qq=path(z)
    ix={row[0]:s for s,row in reversed(list(enumerate(qq)))}
    for t,row in enumerate(pp):
        if row[0] not in ix:continue
        s=ix[row[0]];other=qq[s]
        A,B=form(row);a,b=form(other)
        lam=F(1,3**r);delta=lam-1
        formal=A==a*lam and B==a*delta+b
        ck(row[0]==other[0],'actual meeting')
        if formal:ck(t==s,'formal unequal-clock impossibility')
        else:
            ck(A!=a*lam,'nonidentical constant maps cannot meet')
            root=(a*delta+b-B)/(A-a*lam)
            ck(root==x,'pointwise affine root')
        return dict(k=k,r=r,t=t,s=s,value=row[0],formal=formal,
                    source_word=row[4],donor_word=other[4])
    # If terminal phases differ, one extra terminal step supplies equality.
    raise ArithmeticError('terminating positive paths should intersect at 1')

def main():
    R=28;small=[q for q in range(2,R,2) if q%3]
    donors={q:path(q-1) for q in small}
    upper=path(62);meet=None
    for t,row in enumerate(upper):
        hits=[(q,s) for q,rows in donors.items() for s,r in enumerate(rows) if r[0]==row[0]]
        if hits:meet=dict(t=t,y=row[0],hits=hits);break
    ck(meet['t']==57 and meet['y']==23,'complete small-source first meeting')
    a=path(242);b=path(26)
    ck((a[3][0],b[3][0])==(91,10),'forced mismatch')
    ck((a[8][0],b[8][0])==(233,1),'second terminal')
    # Direct substitution checks on all actual rectangular clock pairs.
    for rr in a[:65]:
        for ss in b:
            ax,bx=form(rr);az,bz=form(ss)
            lam=az/(9*ax);delta=az*(F(1,9)-1-bx/(9*ax))+bz
            ck(ss[0]==lam*rr[0]+delta,'asynchronous actual relation')
    rows=[]
    for k in range(5,200,6):
        i=1+v(k+1,3);orig=2**i*(2**(k+1)-1)//3**i
        rw=next(r for r in range(1,i+1) if 2**(i+r)>3**i)
        for r in sorted({rw-1,rw,min(k-1,rw+1)}):
            row=pair_first(k,r);row.update(i=i,R=orig,Q=2**(k-r),waiting=r>=rw)
            ck(row['Q']<orig,'original price')
            if row['waiting']:ck(row['Q']<orig//2,'waiting price')
            rows.append(row)
    controls=[]
    for m,c,n in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        p=path(n,m=m,c=c)
        ck(p[-1][0] in {r[0] for r in p[:-1]},'known nontrivial cycle')
        controls.append(dict(m=m,c=c,n=n,cycle=[r[0] for r in p]))
    out=dict(checks=COUNT,R28=meet,power_pairs=rows,controls=controls,
             scope='Exact finite instances and affine identities, no universal occurrence.')
    (OUT/'first_tests.json').write_text(json.dumps(out,indent=2)+'\n')
    print('checks',COUNT,'R28',meet)
    print('power pairs',len(rows),'formal',sum(r['formal'] for r in rows),
          'unequal-clock',sum(r['t']!=r['s'] for r in rows))
    print('first rows',[(r['k'],r['r'],r['t'],r['s'],r['formal']) for r in rows[:12]])
if __name__=='__main__':main()
