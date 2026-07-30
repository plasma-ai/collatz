#!/usr/bin/env python3
"""Clean-room certified band-92/93 wedge and X*(93) computation.

No survey wedge code is imported. Transcendental comparisons use rational
fixed-point intervals and integer cross-products only.
"""
import argparse,json
from fractions import Fraction

Q43=205632218873398596256; P43=325919355854421968365
Q42=127940101513462006853; P42=202780263237295321099
X0=2**71-1
CNUM,CDEN=924,625  # 1.4784 exactly
EXPECTED92=[(1,0),(6,-8),(3,-3),(8,-11),(5,-6),(2,-1),(7,-9),(4,-4),(6,-7)]

def ceildiv(a,b): return -((-a)//b)

def log_atanh_interval(a,b,N,S):
    """Integer lo,hi with lo/S <= log((b+a)/(b-a)) <= hi/S."""
    lo=hi=0
    for n in range(N):
        e=2*n+1
        num=2*S*pow(a,e); den=e*pow(b,e)
        lo += num//den; hi += ceildiv(num,den)
    e=2*N+1
    # tail <= 2 z^e/[e(1-z^2)]
    num=2*S*pow(a,e)*b*b
    den=e*pow(b,e)*(b*b-a*a)
    hi += ceildiv(num,den)
    return lo,hi

def frac_floor_scaled(x,S): return (x.numerator*S)//x.denominator
def frac_ceil_scaled(x,S): return ceildiv(x.numerator*S,x.denominator)

def exp_interval_fixed(xlo,xhi,S):
    """Integer lo,hi with lo/S <= exp(x) <= hi/S for x in [xlo,xhi]."""
    assert 0 <= xlo <= xhi
    ylo=frac_floor_scaled(xlo,S); yhi=frac_ceil_scaled(xhi,S); r=0
    while yhi>S:
        ylo//=2; yhi=ceildiv(yhi,2); r+=1
    tlo=thi=S; slo=shi=S
    N=240
    for k in range(1,N+1):
        tlo=(tlo*ylo)//(S*k)
        thi=ceildiv(thi*yhi,S*k)
        slo+=tlo;shi+=thi
    nxt=ceildiv(thi*yhi,S*(N+1))
    shi += 2*nxt  # y<=1 => tail after next < next/(1-1/(N+2)) < 2 next
    for _ in range(r):
        slo=(slo*slo)//S
        shi=ceildiv(shi*shi,S)
    return slo,shi

def log_intervals(P=120,N=500):
    S=10**P
    # ln2: z=(2-1)/(2+1)=1/3; ln3: z=1/2
    l2=log_atanh_interval(1,3,N,S)
    l3=log_atanh_interval(1,2,N,S)
    return S,l2,l3

def lam_interval(A,K,l2,l3):
    return A*l2[0]-K*l3[1], A*l2[1]-K*l3[0]

def kceil_bounds(m,S,l2,l3):
    lo=Fraction(CNUM*m*pow(l3[0],m),CDEN*pow(l2[1],m))
    hi=Fraction(CNUM*m*pow(l3[1],m),CDEN*pow(l2[0],m))
    return lo,hi

def coeff_bounds(m,S,l2,l3):
    _,Ku=kceil_bounds(m,S,l2,l3)
    la42=lam_interval(P42,Q42,l2,l3)
    la43=lam_interval(P43,Q43,l2,l3)
    assert la42[1]<0 and la43[0]>0
    s42=Fraction(-la42[0],l2[0])
    s43=Fraction(la43[1],l2[0])
    theta=Fraction(m*S,X0*l2[0])
    xb=Ku*s42+Q42*theta
    yb=Ku*s43+Q43*theta
    return ceildiv(xb.numerator,xb.denominator),ceildiv(yb.numerator,yb.denominator)

def wedge(m,S,l2,l3):
    xb,yb=coeff_bounds(m,S,l2,l3)
    rows=[];uncertain=[]
    for x in range(-xb,xb+1):
      for y in range(-yb,yb+1):
        K=x*Q43+y*Q42;A=x*P43+y*P42
        if K<Q43:continue
        # certify K < Kceil by integer cross-product; detect ambiguity loudly
        left_hi=K*CDEN*pow(l2[1],m); right_lo=CNUM*m*pow(l3[0],m)
        left_lo=K*CDEN*pow(l2[0],m); right_hi=CNUM*m*pow(l3[1],m)
        if left_hi < right_lo: pass
        elif left_lo >= right_hi: continue
        else: uncertain.append(('Kceil',x,y));continue
        lo,hi=lam_interval(A,K,l2,l3)
        if lo>0 and hi*X0 < m*S:
            rows.append(dict(x=x,y=y,K=K,A=A,lambda_lo_num=lo,lambda_hi_num=hi,lambda_den=S))
        elif hi<=0 or lo*X0>=m*S:
            continue
        else: uncertain.append(('wedge',x,y,lo,hi))
    assert not uncertain,uncertain
    rows.sort(key=lambda r:r['K'])
    return xb,yb,rows

def log_rational_interval(num,den,S,l2,terms=160):
    """Certified log(num/den), reduced to [1,2) and the atanh series."""
    assert num>den>0
    e=0
    while num >= 2*den:
        den *= 2
        e += 1
    # log(num/den) with 1 <= num/den < 2 has z in [0,1/3).
    a=num-den; b=num+den
    lo,hi=log_atanh_interval(a,b,terms,S)
    return e*l2[0]+lo,e*l2[1]+hi

def premise_holds(m,m2,K,X,S,l2,l3):
    """Certify the L183 premise at integer floor X by an upper bound."""
    lnY=log_rational_interval(162*X,97,S,l2)
    # S(m2)=(delta^m2-1)/(delta-1), all endpoint choices outward.
    sup=Fraction(pow(l3[1],m2)-pow(l2[0],m2),
                 pow(l2[0],m2-1)*(l3[0]-l2[1]))
    log2Y=Fraction(lnY[1],l2[0])
    lhs=sup*log2Y
    rhs=Fraction(m2*K,m)
    return lhs <= rhs, lhs, rhs

def xstar93(Slog,l2,l3,Pexp=100):
    m=93;K=Q43
    lamlo,lamhi=lam_interval(P43,Q43,l2,l3)
    Se=10**Pexp
    # downscale Lambda outward to exp scale
    Llo=(lamlo*Se)//Slog; Lhi=ceildiv(lamhi*Se,Slog)
    wlo=whi=0; term_rows=[]; cumulative=[]
    for ell in range(1,m):
        # x = v_l ln2 = (ell*K/m)*(L3-L2)*L2^ell/(L3^ell-L2^ell)
        xlo=Fraction(ell*K*(l3[0]-l2[1])*pow(l2[0],ell),m*Slog*(pow(l3[1],ell)-pow(l2[0],ell)))
        xhi=Fraction(ell*K*(l3[1]-l2[0])*pow(l2[1],ell),m*Slog*(pow(l3[0],ell)-pow(l2[1],ell)))
        assert 0<xlo<xhi
        if xlo>500:
            tlo=0;t_hi=ceildiv(Se,pow(2,500)-1)
            mode='tail-bound'
        else:
            elo,ehi=exp_interval_fixed(xlo,xhi,Se)
            assert elo>Se
            tlo=(Se*Se)//(ehi-Se)
            t_hi=ceildiv(Se*Se,elo-Se)
            mode='exp-interval'
        wlo+=tlo;whi+=t_hi
        cumulative.append((wlo,whi))
        if ell>=84:
            term_rows.append(dict(ell=ell,x_lo_num=frac_floor_scaled(xlo,Se),x_hi_num=frac_ceil_scaled(xhi,Se),x_den=Se,term_lo_num=tlo,term_hi_num=t_hi,term_den=Se,mode=mode))
    options=[]
    for m2,(c_wlo,c_whi) in enumerate(cumulative,1):
        Wlo=Llo-c_whi;Whi=Lhi-c_wlo
        if Whi<=0:
            options.append(dict(m2=m2,positive_margin=False))
            continue
        if Wlo<=0:
            raise AssertionError(("margin interval straddles zero",m2,Wlo,Whi))
        if m2==m-1:
            cnum,cden=1,1
        else:
            cnum,cden=97*(m-m2)+73,162
        ceil_low=ceildiv(cnum*Se,cden*Whi)
        ceil_high=ceildiv(cnum*Se,cden*Wlo)
        assert ceil_low==ceil_high,(m2,ceil_low,ceil_high,Wlo,Whi)
        X=ceil_low
        kill=(cnum*Se <= X*cden*Wlo)
        stall=((X-1)*cden*Whi < cnum*Se)
        assert kill and stall
        premise,plhs,prhs=premise_holds(m,m2,K,X,Slog,l2,l3)
        options.append(dict(m2=m2,positive_margin=True,X=X,
                            c_num=cnum,c_den=cden,premise=premise,
                            W_lo_num=Wlo,W_hi_num=Whi))
    admissible=[o for o in options if o.get('positive_margin') and o['premise']]
    best=min(admissible,key=lambda o:o['X'])
    assert best['m2']==90,best
    X=best['X']; Wlo=best['W_lo_num'];Whi=best['W_hi_num']
    cnum,cden=best['c_num'],best['c_den']
    return dict(X=X,m2=best['m2'],c_num=cnum,c_den=cden,scale=Se,
                lambda_lo_num=Llo,lambda_hi_num=Lhi,
                wsum_lo_num=cumulative[best['m2']-1][0],
                wsum_hi_num=cumulative[best['m2']-1][1],
                W_lo_num=Wlo,W_hi_num=Whi,
                kill_cross_product=dict(lhs=cnum*Se,rhs=X*cden*Wlo,holds=True),
                stall_cross_product=dict(lhs=(X-1)*cden*Whi,rhs=cnum*Se,holds=True),
                options=options,terms=term_rows)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bands',choices=['92,93'],required=True);ap.add_argument('--log-digits',type=int,choices=[120],required=True);ap.add_argument('--log-terms',type=int,choices=[500],required=True);ap.add_argument('--output',required=True)
    a=ap.parse_args();S,l2,l3=log_intervals(a.log_digits,a.log_terms)
    out={'log_scale':S,'ln2':l2,'ln3':l3,'bands':{}}
    for m in (92,93):
        xb,yb,rows=wedge(m,S,l2,l3)
        out['bands'][str(m)]={'coefficient_bounds':[xb,yb],'count':len(rows),'rows':rows}
    got92=[(r['x'],r['y']) for r in out['bands']['92']['rows']]
    out['L227_pairs_reproduced']=got92==EXPECTED92
    assert out['L227_pairs_reproduced'],got92
    out['xstar93']=xstar93(S,l2,l3)
    json.dump(out,open(a.output,'w'),indent=2)
    print(json.dumps({'band92_count':out['bands']['92']['count'],'band93_count':out['bands']['93']['count'],'band92_pairs':got92,'band93_pairs':[(r['x'],r['y']) for r in out['bands']['93']['rows']],'Xstar93':out['xstar93']['X'],'coeff_bounds92':out['bands']['92']['coefficient_bounds'],'coeff_bounds93':out['bands']['93']['coefficient_bounds']}))
if __name__=='__main__':main()
