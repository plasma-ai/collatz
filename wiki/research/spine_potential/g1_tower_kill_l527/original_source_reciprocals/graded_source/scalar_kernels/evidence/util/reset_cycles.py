"""Coupled interval cores and ordinary/sign/quinary source controls."""
from fractions import Fraction as Q
from math import gcd, log2
from pathlib import Path
import json
import reset_cores as core
from reset_cores import need,source,residue,polynomial,interval_core,R,v2

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def forced_columns(D):
    rows=list(range(len(D)));cols=list(range(len(D[0])))
    removed=[]
    while True:
        choice=None
        for j in cols:
            support=[i for i in rows if D[i][j]]
            if len(support)==1:
                choice=(support[0],j);break
        if choice is None:break
        i,j=choice;rows.remove(i);cols.remove(j);removed.append([i,j])
    return dict(rows=rows,cols=cols,removed=removed,
                edges=sum(bool(D[i][j]) for i in rows for j in cols))


def selected(blocks,n,b,pin=True,mode=0):
    # Skip alternating resets to force several complete resets in each crossing.
    rs=[];O=0
    for r,d in blocks:rs.append(O);O+=d
    I=[rs[b+2*j] for j in range(n)]
    if pin:I[0]=0
    L=blocks[b+2*(n-1)][1]+1 if mode==2 else blocks[b][1]
    J=[j*L for j in range(n)]
    if mode==1:
        J=[0]+[j*L+j*(j-1)//2 for j in range(1,n)]
    cs,_=source(blocks,max(I)+max(J))
    y,S,D,u,ab,prim=interval_core(cs,I,J)
    if prim==(0,0):return dict(n=n,b=b,mode=mode,zero=True)
    A,B=prim
    bits=2*(max(I)+max(J))+512
    rho=residue(blocks,bits)
    value=(A*rho+B)%(1<<bits)
    need(value!=0,'coupled core evaluated precision is exact')
    e=v2(value);norm=abs(A)+abs(B)
    gain_sign=(1<<e)>norm
    if mode==2:
        need((1<<e)<norm,'tested fully coupled gain is negative by exact integer comparison')
    raw,_=polynomial(cs,I,J)
    g=gcd(*raw)
    odd=g>>v2(g)
    support=[i for i,x in enumerate(u) if x]
    return dict(n=n,b=b,mode=mode,zero=False,I=I,J=J,cofactor_support=support,
                forced=forced_columns(D),original_head_retained=(0 in support),
                primitive_a=str(A),primitive_b=str(B),exact_v=e,
                norm_bits=norm.bit_length(),gain=e-log2(norm),positive_gain=gain_sign,
                raw_content_bits=g.bit_length(),raw_odd_content_bits=odd.bit_length(),
                primitive_positive_root=(A==1 and B<0))


def actual_source(start,N,p=3,eta=1):
    cs=[0]*(N+1);x=start;E=O=0
    while O<=N:
        if x%2:
            x=(p*x+eta)//2;O+=1
        else:
            cs[O]+=1<<E;E+=1;x//=2
    return cs


def actual_controls():
    rows=[]
    for p,eta,start in [(3,1,7),(3,1,27),(3,1,871),(3,-1,10),(5,1,8)]:
        C=(p-2)*start+eta
        cs=actual_source(start,100,p,eta)
        for I,J in [([0,1,2],[0,1,2]),([0,3,7],[0,4,9]),
                    ([0,5,17,30],[0,7,14,21]),([0,12,26],[0,12,25])]:
            y,S,D,u,ab,prim=interval_core(cs,I,J,p,eta)
            A,B=prim;value=A*C+B
            if value:
                e=v2(value)
                need((1<<e)<=(C+1)*(abs(A)+abs(B)),
                     'every nonzero ordinary-source value pays the integer height ceiling')
            else:e=None
            rows.append(dict(p=p,eta=eta,start=start,C=C,I=I,J=J,
                             a=str(A),b=str(B),root=(value==0),exact_v=e))
    need(any(r['root'] and r['p']==3 and r['eta']==-1 and (r['a'],r['b'])==('1','-9') for r in rows),
         'the signed-three cycle retains its original root')
    need(any(r['root'] and r['p']==5 and (r['a'],r['b'])==('1','-25') for r in rows),
         'the five-map cycle retains its original root')
    return rows


def main():
    rows=[]
    families={'unit':[(1,k+2) for k in range(200)],
              'binary':[(1,k+2+k.bit_count()) for k in range(200)],
              'mixed':[(1+k%3,k+2) for k in range(200)]}
    for family,blocks in families.items():
        for n,b,mode in [(3,8,0),(4,10,0),(6,12,0),(8,16,0),(4,10,1),(6,12,1),
                         (3,8,2),(4,10,2),(6,12,2),(8,16,2)]:
            row=selected(blocks,n,b,mode=mode);row['family']=family;rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ('primitive_a','primitive_b')}),flush=True)
    controls=actual_controls()
    need(sum(r.get('positive_gain',False) for r in rows)==1,
         'retain the one positive narrow binary-ramp case, without extrapolation')
    cs,_=source(families['unit'],120)
    y,S,D,u,ab,prim=interval_core(cs,[0,65,90],[0,15,30])
    need(u[0]/(y[90]*y[104])==Q(-5,9),'first genuine cycle has exactly its stated curvature factor')
    need(all(x.numerator*pow(x.denominator,-1,5)%5==0 for x in u),
         'the factor five belongs to every complete cofactor in this fixture')
    raw,_=polynomial(cs,[0,65,90],[0,15,30]);g=gcd(*raw)
    need(g>>v2(g)==45,'complete raw odd content is 45, including both ternary factors')
    factor=dict(I=[0,65,90],J=[0,15,30],curvature_ratio='-5/9',raw_odd_content=45)
    (HERE/'reset_cycles.json').write_text(json.dumps(dict(checks=core.CHECKS,rows=rows,controls=controls,
                                                 first_cycle=factor),indent=2)+'\n')
    print(json.dumps(dict(checks=core.CHECKS,rows=len(rows),controls=len(controls))))


if __name__=='__main__':main()
