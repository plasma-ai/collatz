"""Paid local column-basis repair and two-direction residue wraps.

This tests an enlarged polynomial-column family, not the original
monomial-column selected-minor family.  It does not infer a uniform cover.
"""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import itertools,json

from common import cycle_of,rotate_to_min,first_contraction,tree,req
from common import fixtures,norm
from certificates import CASES,context
from staircase import MASKS,words,stair,det,detq

HERE=Path(__file__).resolve().parent


def basis(name,word):
    z=CASES[name];rows,oldcols=MASKS[name]
    lo,hi=-sum(z['past']),sum(z['future'])-1
    ss,_=stair(word,lo,hi)
    scale=lcm(*(v.denominator for v in ss.values()))
    req(norm(scale)==1,'common staircase clearing contains only 2,3')
    r,delta,_,_=context(z['past'],z['future'])
    h=delta-r
    m=cycle_of(word)[2][0]
    cols=oldcols[:2]
    options=[]
    for col in range(-12,25):
        if col in cols:continue
        cc=cols+[col]
        if min(rows)-max(cc)<lo or max(rows)-min(cc)>hi:continue
        mat=[[int(scale*ss[a-b])for b in cc]for a in rows]
        aa=scale*det([[mat[i][j]-mat[i][0]-mat[0][j]+mat[0][0]
                      for j in (1,2)]for i in (1,2)])
        bb=det(mat)
        options.append((col,aa,bb))
    pair=None
    for x,y in itertools.combinations(options,2):
        gam=x[1]*y[2]-y[1]*x[2]
        if not gam:continue
        u,v=y[2]-y[1]*h,x[1]*h-x[2]
        gg=gcd(u,v)
        req(gam%gg==0,'primitive column combination content')
        u//=gg;v//=gg;gam//=gg
        cost=max(abs(u).bit_length(),abs(v).bit_length(),abs(gam).bit_length())
        if pair is None or cost<pair[0]:pair=(cost,x,y,u,v,gam)
    req(pair is not None,'rank-two local cofactor basis')
    cost,x,y,u,v,gam=pair
    for c in (1,-1,5,7,19):
        for root in (F(1),F(17),m):
            mat=[]
            for rr in rows:
                col1=scale*(root+c*ss[rr-cols[0]])
                col2=scale*(root+c*ss[rr-cols[1]])
                col3=u*scale*(root+c*ss[rr-x[0]])+v*scale*(root+c*ss[rr-y[0]])
                mat.append([col1,col2,col3])
            req(detq(mat)==gam*c*c*(root+h*c),'exact paid column-combination identity')
    # The content is paid by the displayed identity, valid for every ordinary
    # root and forcing on the declared affine rows.  It is not discarded.
    value=m+h
    req(0<value<delta and norm(value)<=value/delta<1,'optimized unit certificate')
    q=m.denominator
    req(norm(q**3*value)==q**3*norm(value)>=1,'degree-three offset clearing')
    for t in range(3):
        root=r+t*delta
        req((root+h)//delta==t+1,'sharp affine ceiling at the least lift')
        req(norm(root+h)>=1,'ordinary local lift not excluded')
    # Every scaled entry is an integer multiple of one actual odd label.
    # Locate its unwrapped odd phase and list every coefficient explicitly.
    k=len(word);b={0:0}
    for i in range(1,hi+3):b[i]=b[i-1]+word[(i-1)%k]
    for i in range(-1,lo-3,-1):b[i]=b[i+1]-word[i%k]
    def label(t):
        i=next(i for i in sorted(b)[:-1] if b[i]<=t<b[i+1])
        factor=scale*F(2)**b[i+1]/F(3)**(i+1)
        req(factor.denominator==1,'integer actual-label coefficient')
        return dict(phase=i+1,coefficient=int(factor))
    raw_rows=[]
    for rr in rows:
        raw_rows.append([label(rr-cols[0]),label(rr-cols[1]),
                         [label(rr-x[0])|dict(weight=u),label(rr-y[0])|dict(weight=v)]])
    # Determinant expansion coefficient l1 bound: three entries per product,
    # with the summed column charged by both absolute weights.
    bounds=[[row[0]['coefficient'],row[1]['coefficient'],
             sum(abs(e['weight'])*e['coefficient']for e in row[2])]for row in raw_rows]
    raw_l1=sum(bounds[0][p[0]]*bounds[1][p[1]]*bounds[2][p[2]]
               for p in itertools.permutations(range(3)))
    return dict(root=m,rows=rows,fixed_columns=cols,moving_columns=[x[0],y[0]],
                cofactor_vectors=[x[1:],y[1:]],column_weights=[u,v],content=gam,
                common_scale=scale,raw_rows=raw_rows,raw_degree=3,raw_coefficient_l1=raw_l1,
                maximum_coefficient_bits=cost,r=r,delta=delta,h=h,cap=r,
                bound=value/delta,norm=norm(value),q=q,
                cleared_norm=q**3*norm(value))


def tr(word,mu=3):
    b=s=0
    for e in word:s=mu*s+2**b;b+=e
    return b,s


def ctx(past,future,mu=3,c=1):
    ef,sf=tr(future,mu);ep,sp=tr(past,mu)
    m2,mp=2**(ef+1),mu**len(past)
    r2=((2**ef-c*sf)*pow(mu**len(future),-1,m2))%m2
    rp=(c*sp*pow(2**ep,-1,mp))%mp
    r=r2+m2*((rp-r2)*pow(m2,-1,mp)%mp)
    return r,m2*mp


def extend(past,future,e,g,mu=3,c=1):
    r,mod=ctx(past,future,mu,c)
    ef,sf=tr(future,mu);ep,sp=tr(past,mu)
    y=(mu**len(future)*r+c*sf)//2**ef
    z=(2**ep*r-c*sp)//mu**len(past)
    us=[u for u in range(2**e)
        if (mu*y+c+2*mu**(len(future)+len(past)+1)*u-2**e)%2**(e+1)==0]
    vs=[v for v in range(mu)
        if (2**g*z-c+2**(g+ep+ef+1)*v)%mu==0]
    req(len(us)==len(vs)==1,'unique two-direction wraps')
    u,v=us[0],vs[0]
    rf,mf=ctx(past,future+[e],mu,c)
    rp,mp=ctx([g]+past,future,mu,c)
    rfp,mfp=ctx([g]+past,future+[e],mu,c)
    req((rf,mf)==(r+mod*u,2**e*mod),'exact future append')
    req((rp,mp)==(r+mod*v,mu*mod),'exact past prepend')
    vf=(rfp-rf)//mf;up=(rfp-rp)//mp
    req(rfp==rf+mf*vf==rp+mp*up,'both seam extensions commute')
    req(u+2**e*vf==v+mu*up,'zero circulation around context square')
    return dict(r=r,modulus=mod,future_wrap=u,past_wrap=v,
                future_then_past=vf,past_then_future=up,r_both=rfp)


def wrap_tests():
    cases=[]
    for name,word,mu,c in fixtures():
        w,m=rotate_to_min(list(word),mu,c)
        k=len(w)
        for f in range(min(k,8)):
            for p in range(min(k,8)):
                z=extend(w[k-p:] if p else [],w[:f],w[f],w[k-p-1],mu,c)
                req((m.numerator-z['r']*m.denominator)%z['modulus']==0,'same closed source')
                if m.denominator==1 and m>0 and z['modulus']>m:
                    req(z['r']==m and z['future_wrap']==z['past_wrap']==0,'ordinary closed freeze')
                if f==p==min(k,8)-1:cases.append(dict(name=name,root=m,mu=mu,c=c,record=z))
    for r,s in itertools.product(range(1,7),repeat=2):
        k=2*r+3*s+1
        core=[1,2]*r+[1,1,2]*s
        w=core+[(3**k).bit_length()-sum(core)]
        m=cycle_of(w)[2][0]
        rr,mod=ctx([],w)
        req(rr==tree(w)[-1]['r']>m,'two-block whole closing-source threshold')
        req(ctx([],w[:2*r])[0]==2**(3*r+1)-5,'two-block first repeated context')
        z=extend(w[-2:],w[:2*r],w[2*r],w[-3])
        req((m.numerator-z['r']*m.denominator)%z['modulus']==0,'mixed two-block source')
    prefix=[1,2,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1]
    req(ctx([],prefix)[0]==27,'ordinary open 27 prefix')
    p27=[extend([],prefix,2,g)for g in (1,2)]
    req(all(z['r']==27 and z['past_wrap']>0 for z in p27),'27 has no ordinary predecessor')
    transfers=[]
    for a,b in (([1,1,3],[1,2,2]),([1,1,1,1,4],[1,1,1,2,3])):
        ra,ma=ctx([],a);rb,mb=ctx([],b)
        req(ma==mb,'adjacent transfer fixed modulus')
        transfers.append(dict(before=a,after=b,r_before=ra,r_after=rb,movement=rb-ra))
    req(transfers[0]['movement']*transfers[1]['movement']<0,'opposite residue movements')
    return dict(closed_controls=cases,two_block_pairs=36,prefix_27=p27,transfers=transfers)
