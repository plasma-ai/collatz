"""First actual-source test of threshold palettes chosen at even-step boundaries.

Negative levels use an explicit ternary numerator. There is no free rational
residue: the complete integer coefficient pair and odd decoder are retained.
The displayed image lift is a witness, not a whole-content optimum.
"""

import json
from fractions import Fraction as Q
from math import gcd, lcm
from .common import output_path

from flint import fmpz_mat

from .multijump_test import need, orbit
from .multithreshold_test import full, kernel, rational_level


def levels(base,a):
    ell=[rational_level(Q(z),a) for z in base['z']]
    return dict(a=ell,Op=[o-l for o,l in zip(base['O'],ell)])


def row(base,data,palette,start,s):
    T=start+s
    D=lcm(*palette)
    descriptions=[(a,start,3) for a in palette]+[(a,start-1,4) for a in palette]
    counts=[data[a]['Op'][t+s]-data[a]['Op'][t] for a,t,b in descriptions]
    omega=max(counts)
    A=[]; B=[]; N=[]; detail=[]
    for (a,t,b),count in zip(descriptions,counts):
        j=t+s
        ell=data[a]['a'][j]
        need(data[a]['Op'][j] >= (b == 3), 'available original ternary source division')
        num=3**max(0,-ell)
        den=a*b*3**max(0,ell)
        residue=(num*base['z'][j])%den
        quotient=(num*base['z'][j])//den
        lam=3**(omega-count)
        mul=Q(D*lam*2**(T+2-j),den)
        aa=mul*num*base['P'][j]
        bb=mul*(num*base['E'][j]-2**j*residue)
        need(aa.denominator == bb.denominator == 1, 'all numerator and denominator costs clear')
        A.append(int(aa)); B.append(int(bb)); N.append(lam*quotient)
        detail.append([a,t,b,ell,num,den,residue,lam])
    A.append(0); B.append(D*2**(T+2)); N.append(1)
    need(all(a*(base['seed']+1)+b == D*2**(T+2)*n for a,b,n in zip(A,B,N)),
         'complete original-source integer row')
    floor=2*3**(base['Op'][T]-1)
    need(all(a%floor == 0 for a in A), 'same ternary floor after numerator repair')
    return dict(A=A,B=B,N=N,D=D,M=T+2,columns=detail)


def boundary_threshold(base,j):
    if base['z'][j-1]%2 != 1:
        return None
    z=base['z'][j]
    if z%4 == 2:
        a=z//2
    elif z%2 and z%3 == 0:
        a=z
    else:
        return None
    while a%3 == 0:
        a //= 3
    need(a%6 in (1,5), 'selected denominator is coprime to six')
    return a


def case(base,start,m,include_target):
    palette=[1]
    for j in range(start+1,start+m+int(include_target)):
        a=boundary_threshold(base,j)
        if a is not None and a not in palette:
            palette.append(a)
    if len(palette) > 24:
        return None
    data={a:levels(base,a) for a in palette}
    rows=[row(base,data,palette,start,s) for s in range(m+1)]
    basis=kernel([r['N'] for r in rows[:-1]],len(rows[0]['N']))
    result=dict(seed=str(base['seed']),start=start,zero_rows=m,include_target=include_target,
                thresholds=list(map(str,palette)),kernel_rank=len(basis),
                original_pd=all(base['D'][j] == 3*base['d'][j] for j in (start,start-1)))
    if not basis:
        return result
    last=rows[-1]
    scale=gcd(*last['A'])
    images=[[sum(c*n for c,n in zip(g,last['N'])),sum(c*a for c,a in zip(g,last['A']))//scale]
            for g in basis]
    mat=fmpz_mat(images)
    H,U=mat.hnf(transform=True)
    rank=mat.rank()
    result['image_rank']=rank
    if rank == 0:
        return result
    target,k0=int(H[0,0]),int(H[0,1])
    result['target_multiplier']=str(target)
    if target <= 0:
        return result
    step=int(H[1,1]) if rank == 2 else 0
    lifts=[[sum(int(U[i,j])*basis[j][k] for j in range(len(basis)))
            for k in range(len(last['N']))] for i in range(rank)]
    choices={0}
    if step:
        near=((Q(last['D']*2**last['M']*target,(base['seed']+1)*scale)-k0)/step).__floor__()
        choices.update((near-1,near,near+1,near+2))
    best=None
    for q in choices:
        gamma=[a+q*b for a,b in zip(lifts[0],lifts[1])] if step else lifts[0]
        witness=full(last,gamma,base['seed']+1)
        if int(witness['pair'][0]) == 0:
            continue
        need(witness['value'] == target, 'minimal target is retained')
        need(all(full(r,gamma,base['seed']+1)['value'] == 0 for r in rows[:-1]),
             'one coefficient lift kills the complete actual prefix')
        if best is None or Q(witness['quality']) > best[0]:
            best=(Q(witness['quality']),gamma,witness)
    if best:
        T=start+m
        K=Q(base['z'][T]*2**T,base['P'][T])
        smooth=1
        remaining=target
        for prime in (2,3):
            while remaining%prime == 0:
                remaining//=prime; smooth*=prime
        need(best[0] <= 3*K*smooth, 'smooth target bound survives negative levels')
        result.update(gamma=list(map(str,best[1])),witness=best[2],last_row=last,
                      negative_levels=sum(column[3] < 0 for r in rows for column in r['columns']))
    return result


def main():
    seeds=[27,23547,837799,1980976057694848447]
    seeds += [7*(3**(3*a+2)-1)//22-1 for a in (6,11,16,31)]
    cases=[]
    for n in seeds:
        base=orbit(n,'self',1)
        available=[t for t in range(1,len(base['z'])-34)
                   if min(base['Op'][t],base['Op'][t-1]) >= 1
                   and all(base['D'][j] == 3*base['d'][j] for j in (t,t-1))]
        if not available:
            continue
        for t in sorted(set([available[0],available[len(available)//2]])):
            for m in (4,8,12,16,24,32):
                for include in (False,True):
                    record=case(base,t,m,include)
                    if record:
                        cases.append(record)
    histogram={}
    for rec in cases:
        value=rec.get('target_multiplier','no image')
        histogram[value]=histogram.get(value,0)+1
    summary=dict(cases=len(cases),target_histogram=histogram,
                 witnesses=sum('witness' in r for r in cases),
                 with_negative_levels=sum(r.get('negative_levels',0)>0 for r in cases),
                 scope='finite actual-source first tests with full numerator charge; no cofinal assertion')
    output_path(__file__).write_text(json.dumps(dict(summary=summary,cases=cases),indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__ == '__main__':
    main()
