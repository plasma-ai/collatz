"""Exploratory full-prime Haar integration and product-model illustrations.

These deterministic-seed samples give means and standard errors, not certified
intervals. The exact identities and non-orbit mass proof are in the owning
coupled_return.md and mahler_costs.md pages. No output file is written here.
"""
from fractions import Fraction as F
from math import pi, sqrt

import numpy as np


def step(x):
    return x // 2 if x % 2 == 0 else (3*x+1)//2


def factors(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0)+1
    return out


def free_increment(B, P):
    a = 1+abs(B)**2+abs(P)**2
    b2 = abs(B*P)**2
    return np.log((a+np.sqrt(np.maximum(a*a-4*b2, 0)))/2)-np.log1p(abs(B)**2)


def native(seed, samples=1_500_000, batch=25_000):
    n, old, new = 1934, 63, 70
    xs = [n]
    for _ in range(new):
        xs.append(step(xs[-1]))
    fs = [factors(x+1) for x in xs[:new]]
    ps = sorted({2,3}|{p for f in fs for p in f})
    pidx = {p:j+1 for j,p in enumerate(ps)}
    E = np.zeros((new, len(ps)+1))
    E[:,0] = np.arange(new)
    for t,f in enumerate(fs):
        for p,e in f.items():
            E[t,pidx[p]] = e
    labels = ['MZ_old','MZ_new','MZ_increment','MR_old','MR_new','MR_increment',
              'coboundary_increment','Z_free','Z_signed_credit',
              'log_Mah_R_old','log_Mah_R_new','negative_log_R_old','negative_log_R_new']
    total = np.zeros(len(labels))
    square = total.copy()
    rng = np.random.default_rng(seed)
    done = 0
    while done < samples:
        count = min(batch, samples-done)
        angles = rng.random((count,len(ps)+1))*2*pi
        terms = np.exp(1j*(angles@E.T))
        B = terms[:,:old].sum(axis=1)
        P = terms[:,old:].sum(axis=1)
        Z = B+P
        w = np.exp(1j*(angles[:,0]+angles[:,pidx[3]]-angles[:,pidx[2]]))
        R0,R1 = (1-w)*B,(1-w)*Z
        mz0,mz1 = np.log1p(abs(B)**2),np.log1p(abs(Z)**2)
        mr0,mr1 = np.log1p(abs(R0)**2),np.log1p(abs(R1)**2)
        l0,l1 = np.log(abs(R0)),np.log(abs(R1))
        free = free_increment(B,P)
        cols = np.stack([mz0,mz1,mz1-mz0,mr0,mr1,mr1-mr0,
                         (mz1-mz0)-(mr1-mr0),free,mz1-mz0-free,
                         l0,l1,np.maximum(-l0,0),np.maximum(-l1,0)],axis=1)
        total += cols.sum(axis=0)
        square += (cols*cols).sum(axis=0)
        done += count
    mean = total/done
    se = np.sqrt(np.maximum(square/done-mean*mean,0)/done)
    return {'source':n,'old_cut':old,'new_cut':new,'seed':seed,'samples':done,
            'prime_coordinates':ps,'values':{k:[float(m),float(e)] for k,m,e in zip(labels,mean,se)},
            'certified':False}


def cube_model(seed=41, samples=200_000, batch=10_000):
    counts = [1,2,4,8,16,32,64,128,256]
    rng = np.random.default_rng(seed)
    total = np.zeros((len(counts),4))
    square = total.copy()
    done = 0
    while done < samples:
        count = min(batch,samples-done)
        angles = rng.random((count,max(counts)))*pi
        logf = np.log(2*abs(np.cos(angles)))
        partial = np.cumsum(logf,axis=1)
        for j,r in enumerate(counts):
            L = partial[:,r-1]
            cols = np.stack([L,np.maximum(-L,0),np.logaddexp(0,2*L),L*L],axis=1)
            total[j] += cols.sum(axis=0)
            square[j] += (cols*cols).sum(axis=0)
        done += count
    mean = total/done
    se = np.sqrt(np.maximum(square/done-mean*mean,0)/done)
    return {'seed':seed,'samples':done,'is_orbit':False,'certified':False,'rows':[
        {'r':r,'sampled_log_Mahler':[float(mean[j,0]),float(se[j,0])],
         'negative_log':[float(mean[j,1]),float(se[j,1])],
         'mass':[float(mean[j,2]),float(se[j,2])],
         'second_log_moment':[float(mean[j,3]),float(se[j,3])],
         'proved_mass_lower_bound':pi*sqrt(r)/(6*sqrt(1+14/(5*r))),
         'factor_trial_each_norm_at_half':str(F(4,3)**r)} for j,r in enumerate(counts)]}
