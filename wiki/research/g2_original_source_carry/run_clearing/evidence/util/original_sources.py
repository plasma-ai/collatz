"""Exact checks for original-source constructions: native controls, depth-paid graph, and run stripping.
Finite positive lifts are each distinct originals; no infinite B9/8 source is
claimed. All failures are raised explicitly, including under python -O.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
import json
OUT=Path(__file__).resolve().parents[1]/'output'
I='110'; J='101'
from core import require as req
def dep(w):
    c=0
    for i,b in enumerate(w):c=3*c if b=='1' else c+2**i
    return c
def affine(w,a=3,c=1):
    A,B=F(1),F(0)
    for bit in w:
        if bit=='1':A,B=a*A/2,(a*B+c)/2
        else:A,B=A/2,B/2
    return A,B
def z_affine(w):return F(3**w.count('1'),2**len(w)),F(dep(w),2**len(w))
def comp(f,g):return f[0]*g[0],f[0]*g[1]+f[1]
def zstep(z):return 3*z//2 if not z%2 else (z+1)//2
def literal(z,w):
    for bit in w:
        req((not z%2)==(bit=='1'),('literal',z,bit))
        z=zstep(z)
    return z
def lift(w,z3=1):
    mod=2**len(w);r=(-dep(w)*pow(3**w.count('1'),-1,mod))%mod
    while r<2 or r%3!=z3:r+=mod
    return r
def d(z):return (z&-z).bit_length()-1
def height(z):return z**9//2**(8*d(z))
def fullD(z):
    bound=15*z.bit_length()+1;score=0
    for t in range(bound):score=max(score,3*d(z)-2*t);z=zstep(z)
    return score
def floor_check(z,w):
    h=height(z)
    for bit in w:
        if height(z)<h:return False
        z=literal(z,bit)
    return height(z)>=h

def controls():
    out=[]
    for a,c,origins in ((3,-1,(1,5,17)),(5,1,(1,13,17))):
        for n in origins:
            x=n; seen={};w='';xs=[]
            while x not in seen:
                req(len(xs)<100,'cycle cap')
                seen[x]=len(xs);xs.append(x);w+=str(x%2)
                x=(a*x+c)//2 if x%2 else x//2
            k=seen[x];word=w[k:];gain=F(a**word.count('1'),2**len(word))
            out.append(dict(a=a,c=c,n=n,word=word,gain=str(gain),cycle=xs[k:]))
    req([r['gain'] for r in out]==['3/2','9/8','2187/2048','25/32','125/128','125/128'],'native gains')
    # H_z=(5z+12)/2 is H_x=(5x+15)/2. Keep the literal plus constants.
    H=(F(5,2),F(15,2));res=[]
    for a,c in ((3,1),(3,-1),(5,1)):
        rows=[]
        for u,v in ((I,I),(J,'011')):
            l=comp(H,affine(u,a,c));r=comp(affine(v,a,c),H)
            rows.append([str(l[j]-r[j]) for j in (0,1)])
        res.append(dict(a=a,c=c,residuals=rows))
    req(res[0]['residuals']==[['0','0'],['0','0']],'native graph identity')
    req(all(any(v!='0' for row in r['residuals'] for v in row) for r in res[1:]),'controls obstruct unchanged graph')
    return out,res

def paid_graph():
    H=(F(5,2),F(6))
    for u,v in ((I,I),(J,'011')):req(comp(H,z_affine(u))==comp(z_affine(v),H),'H intertwines')
    rows=[];rng=Random(434)
    for k in (1,2,5,8,12,16,17,18,24):
        for z3 in (1,2):
            labels=[rng.randrange(2) for _ in range(25)]
            word=I*k+J+I+''.join((I,J)[j] for j in labels)
            Z=lift(word+'0'*(4*len(word)),z3)
            U=literal(Z,I*k);V=F(5,6)*(U+4)-1
            # source p at the deep exit: p+1=(5/6)(9/8)^k(Z+4)-1
            V=F(5,6)*F(9,8)**k*(Z+4)-1
            req(V.denominator==1 and V>1,'deep exit integrality')
            V=int(V);req(d(V)==5,'deep exit depth five')
            h0=int(H[0]*Z+H[1]);Y=literal(h0,I*k+'0')
            req(3*V//2==Y and V%2==0,'one paid odd inverse')
            rest='1'+ '11' + I + ''.join((I,'011')[j] for j in labels[:-1])
            # Directly validate the original output for the retained finite future.
            literal(V,rest)
            ratio=F(height(V),height(Z))
            req((ratio<1)==(k<=17),'delay threshold on large positive lifts')
            rows.append(dict(k=k,zmod3=z3,input_bits=Z.bit_length(),input_full_D=fullD(Z),
                             source_depth=d(V),cheap=ratio<1,ratio_num=str(ratio.numerator),ratio_den=str(ratio.denominator),
                             prefix_floor=floor_check(Z,I*k+J+I)))
    # Uniform sufficient bound for 1<=k<=17. Input I^k J I gives Z+4=8^k u,
    # u=6 mod8 and u>=6. Hence Z>=6*8^k-4. Use the worst value for b>0.
    for k in range(1,18):
        low=6*8**k-4
        a=F(5,6)*F(9,8)**k;b=4*a-1
        req((a+b/low)**9 < 2**24,('uniform threshold',k))
    req((F(5,6)*F(9,8)**18)**9 > 2**24,'failure for k>=18')
    return rows

def stripping():
    rows=[]
    for k,r,ell in product((1,2,8,16),(1,2,4,8),(1,4,16)):
        head=I*k+J*r+I*ell+J
        Z=lift(head+'0'*(4*len(head)))
        u=(Z+4)//8**k
        req(Z+4==8**k*u and u%8==6,'initial run guard')
        M=2**(2*k-1)*u
        req(d(M)==2*k and height(M)<height(Z),'run-stripped original price')
        X=literal(Z,I*k);Y=literal(M,'1'*(2*k))
        req(F(X,2)+2==Y,'first original comparison')
        Xe=literal(X,J*r);Ye=literal(Y,'0'+'1'*(3*r-1))
        req(Ye==F(3**(r-1),2)*(Xe+6),'first changed-count return')
        row=dict(k=k,r=r,ell=ell,input_bits=Z.bit_length(),source_bits=M.bit_length(),
                 input_D=fullD(Z),source_D=fullD(M),floor=floor_check(Z,head),
                 first_return_slope=str(F(3**(r-1),2)), first_return_offset=str(3**r))
        if r==1:
            Xf=literal(Xe,I*ell);Yf=literal(Ye,'0'*(3*ell))
            req(Yf==1+F(Xf+4,2*9**ell),'long I shadow')
            row['next_slope']=str(F(1,2*9**ell));row['next_offset']=str(1+F(2,9**ell))
        rows.append(row)
    return rows

def fixed_convergent_floor(k=18):
    # k>=8 makes the original forward J9 floor hold throughout the displayed
    # B9/8 head. A fixed cofactor is chosen at ell0=1; every ell=1+period*h
    # has the same residue and the same literal source endpoint.
    ell=1;mod=9**(k+1);v=2*pow(8,-(ell+1),mod)%mod
    while v%8!=6:v+=mod
    while (8**k*((8**(ell+1)*v-2)//mod)-4)%3!=1:v+=8*mod
    u=(8**(ell+1)*v-2)//mod
    req(8**(ell+1)*v-2==mod*u,'family acquisition')
    req((8**(ell+1)*v-2)%(3*mod)==2*mod and u%3==2,'correct original ternary residue')
    Z=8**k*u-4;M=2**(2*k-1)*u
    endpoint=v//2;w=I*k+J+I*ell
    req(height(M)<height(Z) and floor_check(Z,w),'family price and floor')
    req(literal(M,'1'*(2*k)+'011'+'0'*(3*ell))==endpoint+1,'fixed native endpoint')
    trace=[];x=endpoint
    while x!=1 and len(trace)<10000:
        trace.append(x);x=(3*x+1)//2 if x%2 else x//2
    req(x==1,'fixed source cofactor converges')
    period=2*3**(2*k+1)
    req(pow(8,period,3*mod)==1,'all-ell residue period and original three-divisibility')
    # Universal sufficient forward floor: only depth-three locations can
    # reduce relative J9; their first one is at t=3k+2 with gain=(3/4)(9/8)^k.
    req((F(3,4)*F(9,8)**k)**9>=2**8,'all-head floor at first depth-three cut')
    return dict(k=k,ell0=ell,ell_period=period,v=v,endpoint=endpoint,cofactor_steps=len(trace),
                Z=str(Z),M=str(M),input_full_D_sample=fullD(Z),source_full_D_sample=fullD(M),
                fullD_family='unproved; only the sample is computed',
                future='all family sources converge through the same fixed cofactor',trace=trace+[1])

if __name__=='__main__':
    cycles,residuals=controls();p=paid_graph();s=stripping();f=fixed_convergent_floor()
    result=dict(cycles=cycles,control_residuals=residuals,paid_graph=p,stripping=s,fixed_cofactor_family=f)
    (OUT/'original_sources.json').write_text(json.dumps(result,indent=2)+'\n')
    print('native controls:',[(r['n'],r['a'],r['c'],r['gain']) for r in cycles])
    print('graph control residuals:',residuals)
    print('paid graph rows',len(p),'cheap for k<=17; initial floor rows',sum(r['prefix_floor'] for r in p))
    print('stripping rows',len(s),'finite floor rows',sum(r['floor'] for r in s))
    print('fixed convergent source family:',{k:v for k,v in f.items() if k!='trace'})
