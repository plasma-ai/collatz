"""First tests of positive-difference kernel selection; exact witnesses only."""
import os
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import warnings
from fractions import Fraction as F
from math import gcd, lcm

from scipy.optimize import linprog
from slab_checks import kernel, R, delta, convolution, words, original, replay, need
from window_checks import value, product_word
from hankel_paid import native


def linear_program(*args,**kw):
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Unrecognized options detected')
        return linprog(*args,method='highs',options={'threads':1},**kw)


def cone_witness(e,h,J):
    D=[[e[i+j+1]-e[i+j] for j in range(J-1)] for i in range(h)]
    A=D+[[1]*(J-1)]
    result=linear_program([0]*(J-1),A_eq=A,b_eq=[0]*h+[1],bounds=(0,None))
    if result.success:
        support=[j for j,x in enumerate(result.x) if x>1e-8]
        K=kernel([[row[j] for j in support] for row in D])
        need(len(K)==1,'extreme positive circuit has one-dimensional kernel')
        b0=K[0]
        if max(b0)<=0:
            b0=[-x for x in b0]
        need(min(b0)>=0 and max(b0)>0,'exact positive cone witness')
        b=[0]*(J-1)
        for j,x in zip(support,b0):
            b[j]=x
        c=convolution([-1,1],b)
        need(all(R(c,e,i)==0 for i in range(h)),'all rows, positive difference kernel')
        return dict(kind='positive',b=b,c=c,delta=delta(c),mass=sum(b))
    # Infeasibility alone is not retained as proof; construct the exact dual.
    out=linear_program([0]*h,A_ub=[[-D[i][j] for i in range(h)] for j in range(J-1)],
                       b_ub=[-1]*(J-1),bounds=(None,None))
    need(out.success,'Gordan alternative found')
    w=[F(float(x)).limit_denominator(10**8) for x in out.x]
    clear=lcm(*(x.denominator for x in w))
    w=[int(clear*x) for x in w]
    g=gcd(*w)
    w=[x//g for x in w]
    need(all(sum(w[i]*D[i][j] for i in range(h))>0 for j in range(J-1)),
         'exact strictly increasing sliding-window score')
    return dict(kind='strict_dual',w=w)


def finite_windows():
    out=[]
    tapes=words(320)
    for name in ('thue_morse','sqrt_two_fractional_bits','lcg_high_bit'):
        e=tapes[name]
        v=original(e,9,8,0)
        Z=replay(v,e,9,8,0)
        for h in (4,8,12,16,24,32):
            for width in (2,4):
                J=width*h
                row=cone_witness(e,h,J)
                row.update(tape=name,h=h,J=J,source=v)
                if row['kind']=='positive':
                    c=row['c']
                    phi=value(c,9,8)
                    S=sum(a*b for a,b in zip(c,Z))
                    upper=F(v+1)*phi+F(row['delta'])*F(8,9)**h
                    need(phi>0 and S>0 and S%8**h==0,'positive nonzero source evaluation')
                    need(upper>=S>=8**h,'full original price paid')
                    cap=(F(8**h)-F(row['delta'])*F(8,9)**h)/phi
                    row.update(phi_num=phi.numerator,phi_den=phi.denominator,
                               S=S,cap_num=cap.numerator,cap_den=cap.denominator)
                out.append(row)
    return out


def known_periodic_cone():
    out=[]
    for periods,ell in (([3],13),([7,11,13],17)):
        D=len(periods)*(1+sum(P-1 for P in periods))*ell
        h=D-1
        e,c=product_word(periods,ell,h+D)
        b=[]
        s=0
        for x in c[:-1]:
            s-=x
            b.append(s)
        need(convolution([-1,1],b)==c and min(b)>=0 and max(b)>0,
             'known residue barrier admits a positive-difference certificate')
        out.append(dict(periods=periods,ell=ell,D=D,h=h,mass=sum(b),delta=delta(c)))
    return out
