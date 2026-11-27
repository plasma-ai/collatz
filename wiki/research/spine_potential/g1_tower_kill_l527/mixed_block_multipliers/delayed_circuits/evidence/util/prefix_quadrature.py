"""Exploratory quadrature of exact full-prefix phase-disintegration formulas.

No quadrature output is certified. Exact source identification is separately
checked by the main evidence. The integral identities are proved in L11129.
"""
import argparse,json,time
import numpy as np
from scipy.special import j0,k1
from numpy.polynomial.legendre import leggauss

p=argparse.ArgumentParser();p.add_argument('--angular',type=int,default=256);p.add_argument('--radial',type=int,default=256);p.add_argument('--tail',type=float,default=28)
a=p.parse_args(); began=time.monotonic()
Ks=np.array([0,1,2,3,4,8,12,16,20,24,32,64,128,256])
thetas=2*np.pi*(np.arange(a.angular)+0.2718281828)/a.angular
w=np.exp(1j*thetas);z=np.exp(1j*thetas)
A=1-w**2;B=1-w**4;D=w*(1-w**5);G=1-w
core=abs(A[:,None]+B[:,None]*z[None,:]+D[:,None]*z[None,:]**2)
absA,absB,absD,absG=map(abs,(A,B,D,G))
x,wt=leggauss(a.radial);ts=(x+1)*a.tail/2;wt=wt*a.tail/2
vals=np.zeros((len(Ks),4))
for t,weight in zip(ts,wt):
    ja,jb,jd,jg=(j0(t*v) for v in (absA,absB,absD,absG))
    q=j0(t*core).mean(axis=1)
    pref=ja[:,None]*jg[:,None]**(Ks[None,:]+1)
    old=pref*(ja*jb)[:,None]
    base=(old*(1-jd)[:,None]).mean(axis=0)
    credit=(pref*((ja*jb*jd)-q)[:,None]).mean(axis=0)
    oldmass=(1-old).mean(axis=0)
    actualmass=(1-pref*q[:,None]).mean(axis=0)
    vals+=2*weight*k1(t)*np.stack([oldmass,base,credit,actualmass],axis=1)
rows=[]
for K,row in zip(Ks,vals):
    old,base,credit,actual=map(float,row)
    if abs(actual-old-base-credit)>=1e-11:
        raise ValueError('quadrature bookkeeping failed')
    rows.append({'K':int(K),'source_rank_checked':bool(K<=24),'old_mass':old,'baseline':base,'signed_credit':credit,'complete_increment':base+credit,'new_mass':actual,'K2_credit':int(K*K)*credit,'K_baseline':int(K)*base})
print(json.dumps({'certified':False,'angular':a.angular,'radial':a.radial,'tail':a.tail,'seconds':time.monotonic()-began,'rows':rows},indent=2))
