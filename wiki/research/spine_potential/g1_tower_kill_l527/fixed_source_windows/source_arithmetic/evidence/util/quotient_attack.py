"""Trace actual binary reduction quotients and ternary images.

Tests the literal native coefficients against the fixed-source profile twin.
The all-pair common-lift obstruction is proved in the accompanying report.
No unrestricted pair search is performed: two canonical adjacent directions
are selected by a fixed rule and their specified affine target is paid.
"""

from pathlib import Path
from fractions import Fraction as F
from math import gcd, isqrt, log2
import importlib.util
import json
import sys
from flint import fmpz_mat

sys.set_int_max_str_digits(0)
from common import OUT as HERE
from common import ROOT, BASE, model
from planar import pair_shape
need=model.need


def vp(x,p):
    return model.vp(x,p)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def build(r, carries):
    m,n=3*r,2*r;L=m+n+1
    E=m*(m+1)//2+m*n+18*L
    c=[];s=0
    for i in range(L+n+3):
        s+=isqrt(i);c.append(i*(i-1)//2+s)
    h=[j*(m+n-j) for j in range(n+1)]
    B=model.identity(n+1);obligations=[]
    for k in range(m+1,L):
        vals=[m*j+c[k-j] for j in range(n+1)]
        v=min(vals);bits=E-18*k-v
        if bits<=0:continue
        modulus=2**bits
        row=[0 if vals[j]-v>=bits else
             (2**(vals[j]-v)*carries[k-j]*pow(3,-h[j]-c[k-j],modulus))%modulus
             for j in range(n+1)]
        B=model.congruence(B,row,2,bits)
        obligations.append((row,bits))
    raw=[[int(B[i,j]) for j in range(n+1)] for i in range(n+1)]
    rows=[x[:] for x in raw];traces=[]
    for i in range(n,-1,-1):
        reductions=[]
        for j in range(i+1,n+1):
            q=model.nearest(F(rows[i][j],rows[j][j]))
            need(abs(q)*2**(j-i)<=3**(j-i),'universal small reduction quotient bound')
            before=rows[i][j]
            rows[i]=[a-q*b for a,b in zip(rows[i],rows[j])]
            need(-rows[j][j]<=2*rows[i][j]<rows[j][j],'canonical half-open remainder')
            reductions.append(dict(j=j,quotient=str(q),before=str(before)))
        traces.append(dict(i=i,reductions=reductions))
    w=[F(2**((m+18)*j),3**(h[j]+17*j)) for j in range(n+1)]
    H=max(h[j]+c[m-j]+17*m for j in range(n+1))
    G=H-(n*(m+17)-16)
    prefix=[F()]
    for i in range(m+1):
        prefix.append(prefix[-1]+carries[i]*F(2**(c[i]+18*i),3**(c[i]+17*i)))
    pcols=[w[j]*prefix[m-j+1] for j in range(n+1)]
    need(all((3**H*x).denominator==1 for x in pcols),'whole ternary denominator')
    ell=[int(3**H*x) for x in pcols]
    acols=[int(3**(H+16)*x) for x in w]
    ev=[dot(row,ell) for row in rows]
    eraw=[dot(row,ell) for row in raw]
    for tr in traces:
        i=tr['i']
        need(ev[i]==eraw[i]-sum(int(x['quotient'])*ev[x['j']] for x in tr['reductions']),
             'exact ternary image recurrence with all integer quotients')
    W=[sum((abs(a)*b for a,b in zip(row,w)),F()) for row in rows]
    return dict(r=r,m=m,n=n,L=L,E=E,c=c,h=h,H=H,G=G,raw=raw,rows=rows,
                traces=traces,w=w,ell=ell,acols=acols,ev=ev,W=W,
                R=raw[n][n]*w[n],obligations=obligations)


def case(r,label,carries,source,rows_native,banks):
    d=build(r,carries);n=d['n'];M=3**d['G']
    L=d['L'];P,C,K=model.compose(3,rows_native[:L])
    need(3**P*source+C==2**K*banks[L],'one unchanged complete endpoint')
    source_real=3**16*F(C,3**P)
    need(0<source_real<3**16,'full real source bound, not just the numerator')
    lift=[]

    def form(a):
        Ar,Br=dot(a,d['acols']),dot(a,d['ell'])
        Q=sum((x*y for x,y in zip(a,d['w'])),F())
        Pv=F(Br,3**d['H'])
        endpoint=3**d['H']*Q*F(3**16,3**P)*2**K*banks[L]
        residual=3**d['H']*(Q*source_real-Pv)
        need(Ar*source+Br==endpoint-residual,'both original residuals')
        need(vp(endpoint,2)>=d['E'] and vp(residual,2)>=d['E'], 'complete precision before content')
        need((Ar*source+Br)%2**d['E']==0,'ordinary source quotient is an integer')
        z=(Ar*source+Br)//2**d['E']
        need((2**d['E']*z-Br)%M==0,'common rescaled ternary image')
        W=sum((abs(x)*y for x,y in zip(a,d['w'])),F())
        bound=(source+1)*F(3**(d['H']+16),2**d['E'])*W
        need(abs(z)<=bound,'integer-lift height with entire numerator cost')
        return Ar,Br,z,endpoint,residual,W

    for i,a in enumerate(d['rows']):
        Ar,Br,z,_,_,W=form(a)
        lift.append(dict(i=i,lift=str(z),ell=str(Br),ell_mod=str(Br%M),logW=model.lg(W)))
    units=[i for i in range(1,n+1) if d['ev'][i]%3]
    need(bool(units),'ternary image ideal has a unit')
    i=units[0];j=i+1 if i<n else i-1
    U,V=d['W'][i],d['W'][j]
    target=3**(d['G']-1)-d['ev'][0]
    shape=pair_shape(d['ev'][i],d['ev'][j],M,U,V,target)
    x,y=shape['correction']
    a=[b+x*v+y*w for b,v,w in zip(d['rows'][0],d['rows'][i],d['rows'][j])]
    Ar,Br,z,end,res,W=form(a)
    need(Br%M==3**(d['G']-1),'specified affine target')
    g=gcd(Ar,Br);A,Bb=Ar//g,Br//g
    need(A%3==0 and Bb%3 and A*source+Bb!=0,'whole primitive integer nonroot')
    precision=d['E']-vp(g,2)
    need(vp(end/g,2)>=precision and vp(res/g,2)>=precision,'both residuals after full gcd')
    gain=precision-log2(max(abs(A),abs(Bb)))
    need(F(2)**precision<=max(abs(A),abs(Bb))*(source+1),'fixed integer gain obstruction')
    # A short common lift creates an exact kernel vector for every unit pair.
    zi,zj=int(lift[i]['lift']),int(lift[j]['lift'])
    need((d['ev'][i]*zj-d['ev'][j]*zi)%M==0,'all-pair mechanism: cross-lift kernel')
    need(zi!=0,'unit image has a nonzero lift')
    small=F(3**(d['H']+16),2**d['E'])*(source+1)
    need(U*U*zj*zj+V*V*zi*zi<=2*small*small*U*U*V*V,'cross-lift weighted height')
    # This is the retained T plus alpha; T itself has one further ternary digit.
    Tplus=d['E']-log2(3)*(d['H']+16-d['G'])
    lower_eta=Tplus-.5*log2(M)-.5*(model.lg(U)+model.lg(V))-log2(source+1)-.5
    return dict(label=label,r=r,source_bits=source.bit_length(),G=d['G'],E=d['E'],
                canonical_indices=[i,j],shape=shape,paid_gain=gain,
                all_pair_eta_lower_for_selected_weights=lower_eta,
                traces=d['traces'],images=lift,
                primitive=dict(A=str(A),B=str(Bb),content=str(g),precision=int(precision)),
                correction=[str(x),str(y)],coefficients=[str(x) for x in a],
                maximum_reduction_quotient=max((abs(int(x['quotient'])) for t in d['traces'] for x in t['reductions']),default=0),
                binary_diagonal=[str(d['raw'][i][i]) for i in range(n+1)])


def main():
    twin=json.loads((BASE/'pade_flags/evidence/assets/profile_twin.json').read_text())
    twinrows=[tuple(map(int,r)) for r in twin['rows']]
    twinbanks=list(map(int,twin['banks']))
    depths=[16+i+isqrt(i) for i in range(83)]
    nativerows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    rho,anchors=model.source(nativerows,depths)
    nativebanks=[a[2] for a in anchors]
    records=[]
    for r in [2,4,8,16]:
        nr=case(r,'native', [1]*82,rho,nativerows,nativebanks)
        tr=case(r,'fixed_source_twin',[row[1] for row in twinrows],7,twinrows,twinbanks)
        need(nr['binary_diagonal']==tr['binary_diagonal'],'identical binary profile')
        need(tr['paid_gain']<=3+1e-8,'twin blocks every guarded source gain')
        for rec in [nr,tr]:
            records.append(rec)
            print({k:rec[k] for k in ('label','r','G','canonical_indices','maximum_reduction_quotient','paid_gain','all_pair_eta_lower_for_selected_weights')}|
                  {'shape_loss':rec['shape']['shape_loss']},flush=True)
        (HERE/'quotient_attack.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':
    main()
