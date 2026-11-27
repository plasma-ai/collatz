"""Costed signed quotient channels on complete original integer histories.

Every row uses one original source. Kernels and unit image optima are exact;
odd denominator content, both coefficient rows, and the original clock remain.
This is a new constant-column family, not a raw-bank cost identification.
"""

import json
from fractions import Fraction as Q
from math import gcd, lcm
from .common import output_path, surplus_bounds

from flint import fmpz_mat

from .multijump_test import need, orbit


def kernel(rows, width):
    mat = fmpz_mat([[row[j] for row in rows] for j in range(width)])
    hh, uu = mat.hnf(transform=True)
    rank = mat.rank()
    result = [[int(uu[i, j]) for j in range(width)] for i in range(rank, width)]
    need(all(sum(x*y for x,y in zip(row,b)) == 0 for row in rows for b in result),
         'saturated kernel satisfies every complete row')
    return result


def divisors(n):
    out = [1]
    p = 2
    while p*p <= n:
        if n % p == 0:
            powers = [1]
            while n % p == 0:
                n //= p
                powers.append(powers[-1]*p)
            out = [d*q for d in out for q in powers]
        p += 1
    if n > 1:
        out += [d*n for d in out]
    return sorted(out)


def columns(data, thresholds, start, shift):
    end = start + shift
    den = lcm(*thresholds)
    descriptions = [(a, start, 3) for a in thresholds]
    descriptions += [(a, start-1, 4) for a in thresholds]
    counts = [data[a]['Op'][t+shift]-data[a]['Op'][t] for a,t,b in descriptions]
    omega = max(counts)
    avals, bvals, nvals, details = [], [], [], []
    for (a,t,b), count in zip(descriptions,counts):
        d = data[a]
        j = t+shift
        level = d['a'][j]
        if level < 0 or d['Op'][j] < (b == 3):
            return None
        divisor = a*b*3**level
        residue = d['z'][j] % divisor
        weight = 3**(omega-count)
        mul = Q(den*weight*2**(end+2-j), divisor)
        aa = mul*d['P'][j]
        bb = mul*(d['E'][j]-2**j*residue)
        nn = weight*(d['z'][j]//divisor)
        need(aa.denominator == bb.denominator == 1, 'whole quotient denominator clears')
        aa,bb = int(aa),int(bb)
        need(aa*(d['seed']+1)+bb == den*2**(end+2)*nn, 'literal full column identity')
        avals.append(aa)
        bvals.append(bb)
        nvals.append(nn)
        details.append([a,t,b,level,residue,weight])
    # The literal constant column has no uncharged source term.
    avals.append(0)
    bvals.append(den*2**(end+2))
    nvals.append(1)
    return dict(A=avals,B=bvals,N=nvals,columns=details,omega=omega,M=end+2,D=den)


def full(row, gamma, z0):
    aa,bb,nn = [sum(c*x for c,x in zip(gamma,row[k])) for k in ('A','B','N')]
    need(aa*z0+bb == row['D']*2**row['M']*nn, 'fixed-source image identity')
    content = gcd(aa,bb)
    if not content:
        return dict(pair=['0','0'],value=nn,content='0')
    ap,bp=aa//content,bb//content
    ev=ap*z0+bp
    rec=dict(pair=[str(aa),str(bb)],primitive=[str(ap),str(bp)],value=nn,content=str(content))
    if ev:
        nu=(abs(ev)&-abs(ev)).bit_length()-1
        height=abs(ap)+abs(bp)
        need(2**nu <= z0*height, 'ordinary fixed-source consumer')
        rec.update(precision=nu,primitive_value=str(ev),odd_decoder=str(ev//2**nu),
                   height=str(height),quality=str(Q(2**nu,height)),
                   surplus_bounds=surplus_bounds(nu,height))
    cost=sum(abs(c)*(abs(a)+abs(b)) for c,a,b in zip(gamma,row['A'],row['B']))
    rec.update(coefficient_l1=str(sum(abs(c) for c in gamma)),
               full_charged_cost=str(Q(cost,row['D']*2**row['M'])))
    return rec


def rational_level(z, a):
    level=0
    scale=Q(2*a)
    while z < scale:
        level -= 1
        scale /= 3
    while z >= 3*scale:
        level += 1
        scale *= 3
    return level


def phase_rows(data, palette, start):
    cuts={Q(2),Q(6)}
    for a in palette:
        for q in (Q(a),Q(2*a)):
            while q < 2:
                q *= 3
            while q >= 6:
                q /= 3
            cuts.add(q)
    cuts=sorted(cuts)
    rows=[]
    for left,right in zip(cuts,cuts[1:]):
        z=(left+right)/2
        descriptions=[(a,start,3,z) for a in palette]
        descriptions += [(a,start-1,4,2*z) for a in palette]
        levels=[rational_level(zz,a) for a,t,b,zz in descriptions]
        counts=[-level-data[a]['Op'][t] for (a,t,b,zz),level in zip(descriptions,levels)]
        omega=max(counts)
        vals=[3**(omega-count)*(zz/(a*b*Q(3)**level)).__floor__()
              for (a,t,b,zz),level,count in zip(descriptions,levels,counts)]
        rows.append(vals+[1])
    return cuts,rows


def unit_optimum(row, basis, z0, target_any=False):
    if not basis:
        return dict(image_rank=0)
    scale=gcd(*row['A'])
    need(scale > 0, 'nonempty positive source grid')
    images=[]
    for gamma in basis:
        aa=sum(c*a for c,a in zip(gamma,row['A']))
        nn=sum(c*n for c,n in zip(gamma,row['N']))
        need(aa % scale == 0, 'exact complete source grid')
        images.append([nn,aa//scale])
    mat=fmpz_mat(images)
    rank=mat.rank()
    hh,uu=mat.hnf(transform=True)
    out=dict(image_rank=rank,source_scale=str(scale))
    if rank == 0:
        return out
    gn,k0=int(hh[0,0]),int(hh[0,1])
    out.update(target_multiplier=str(gn),source_offset=str(k0))
    if gn <= 0 or (gn != 1 and not target_any):
        return out
    valuation=(gn & -gn).bit_length()-1
    odd_target=gn//2**valuation
    lifts=[[sum(int(uu[i,j])*basis[j][k] for j in range(len(basis)))
            for k in range(len(row['A']))] for i in range(rank)]
    step=int(hh[1,1]) if rank == 2 else 0
    out['source_step']=str(step)
    need(rank == 1 or (int(hh[1,0]) == 0 and step > 0), 'triangular image lattice')
    candidates={0}
    if step:
        # On each divisor stratum, unnormalized l1 height is convex. Checking
        # neighbors of its kink finds every possible full-content optimum.
        target=(Q(row['D']*2**row['M']*gn,z0*scale)-k0)/step
        for dd in divisors(row['D']*odd_target):
            common=gcd(scale*step,dd)
            if (-scale*k0) % common:
                continue
            period=dd//common
            residue=0 if period == 1 else ((-scale*k0//common)*pow(scale*step//common,-1,period))%period
            kk=((target-residue)/period).__floor__()
            candidates.update(residue+period*(kk+delta) for delta in (-2,-1,0,1,2))
    best=None
    for j in candidates:
        source=scale*(k0+step*j)
        if source == 0:
            continue
        gamma=[v+j*w for v,w in zip(lifts[0],lifts[1])] if step else lifts[0]
        record=full(row,gamma,z0)
        need(record['value'] == gn and int(record['pair'][0]) == source, 'minimal target lattice lift')
        expected=Q(2**(row['M']+valuation)*gcd(source,row['D']*odd_target),
                   abs(source)+abs(row['D']*2**row['M']*gn-z0*source))
        need(Q(record['quality']) == expected, 'all odd content is charged')
        need(expected <= Q(2**row['M']*row['D']*gn,scale), 'fixed-grid target bound')
        if best is None or expected > best[0]:
            best=(expected,gamma,record)
    if best is not None:
        out.update(gamma=list(map(str,best[1])),optimum=best[2])
    return out


def case(seed, palette, start, m, data):
    if start+m >= len(data[1]['z']):
        return None
    rows=[columns(data,palette,start,s) for s in range(m+1)]
    if any(row is None for row in rows):
        return None
    basis=kernel([row['N'] for row in rows[:m]],len(rows[0]['N']))
    output=dict(seed=str(seed),thresholds=palette,start=start,zero_rows=m,
                both_original_pd=all(data[1]['D'][t] == 3*data[1]['d'][t] for t in (start,start-1)),
                kernel_rank=len(basis),row=rows[-1])
    cuts,ideal=phase_rows(data,palette,start)
    output['bank_forces_ideal_null']=all(sum(c*v for c,v in zip(gamma,row)) == 0
                                       for gamma in basis for row in ideal)
    output['ideal_phase_rank']=fmpz_mat(ideal).rank()
    output['unit']=unit_optimum(rows[-1],basis,seed+1)
    selected=output['unit']
    if int(selected.get('target_multiplier','0')) > 1:
        output['nonunit']=unit_optimum(rows[-1],basis,seed+1,True)
        selected=output['nonunit']
    opt=selected.get('optimum')
    if opt:
        gamma=list(map(int,selected['gamma']))
        need(all(full(row,gamma,seed+1)['value'] == 0 for row in rows[:-1]),
             'selected lift annihilates every preceding row')
        output['initial_image']=full(rows[0],gamma,seed+1)
        output['ideal_phase_defect']=[sum(c*v for c,v in zip(gamma,row)) for row in ideal]
        T=start+m
        z=Q(data[1]['z'][T],3**data[1]['a'][T])
        output['at_phase_cut']=z in cuts
        output['even_previous_step']=(data[1]['z'][T-1] % 2 == 1)
        actual=rows[-1]['N']
        if z not in cuts:
            i=next(i for i in range(len(cuts)-1) if cuts[i] < z < cuts[i+1])
            need(actual == ideal[i], 'actual row agrees exactly off all rational phase cuts')
        if not any(output['ideal_phase_defect']):
            need(output['at_phase_cut'] and output['even_previous_step'],
                 'an ideal-null firing needs an exact even power boundary')
        source_floor=2*3**(data[1]['Op'][T]-1)
        need(all(a % source_floor == 0 for a in rows[-1]['A']), 'common ternary source floor')
        completion=Q(data[1]['z'][T]*2**T,data[1]['P'][T])
        need(Q(opt['quality']) <= 3*rows[-1]['D']*completion*abs(opt['value']),
             'fixed palette and target bound every signed primitive image')
        target=abs(opt['value'])
        smooth=1
        for prime in (2,3):
            while target % prime == 0:
                target //= prime
                smooth *= prime
        need(Q(opt['quality']) <= 3*completion*smooth,
             'odd threshold content cannot remove the common ternary source floor')
    return output


def main():
    seeds=[27,23547,837799,1980976057694848447]
    seeds += [7*(3**(3*a+2)-1)//22-1 for a in (6,11,16,31)]
    palettes=[[5**j for j in range(k+1)] for k in (0,1,2,4,6)]
    palettes += [[1,5,7],[1,5,7,11,13,17,19]]
    thresholds=sorted(set(a for p in palettes for a in p))
    records=[]
    for seed in seeds:
        data={a:orbit(seed,'self',a) for a in thresholds}
        end=len(data[1]['z'])-1
        for palette in palettes:
            available=[t for t in range(1,end-20)
                       if all(data[a]['a'][j] >= 0 and data[a]['Op'][j] >= 1
                              for a in palette for j in (t,t-1))
                       and all(data[1]['D'][j] == 3*data[1]['d'][j] for j in (t,t-1))]
            if not available:
                continue
            starts=sorted(set([available[0],available[len(available)//2]]))
            for start in starts:
                lengths=sorted(set([1,2,4,8,16,32,64,128,256,end-4-start]))
                for m in lengths:
                    rec=case(seed,palette,start,m,data)
                    if rec:
                        records.append(rec)
    for seed,start,m in ((27,67,2),(401,9,3)):
        data={1:orbit(seed,'self',1)}
        rec=case(seed,[1],start,m,data)
        need(rec is not None and rec['both_original_pd'], 'positive-boundary actual pd fixture')
        rec['extra_fixture']='positive boundary with original source retained'
        records.append(rec)
    summary=dict(cases=len(records),unit_images=sum('optimum' in r['unit'] for r in records),
                 finite_sources=len(set(seeds+[401])),maximum_threshold=max(thresholds),
                 scope='finite actual-source tests, not a selected cofinal supplier')
    summary['ideal_null_unit_images']=sum('optimum' in r['unit'] and not any(r['ideal_phase_defect']) for r in records)
    summary['banks_forcing_ideal_null']=sum(r['bank_forces_ideal_null'] for r in records)
    summary['additional_nonunit_images']=sum('optimum' in r.get('nonunit',{}) for r in records)
    summary['additional_ideal_null_images']=sum('optimum' in r.get('nonunit',{}) and not any(r['ideal_phase_defect']) for r in records)
    nonunit=sorted((r for r in records if 'optimum' in r.get('nonunit',{})),
                   key=lambda r:Q(r['nonunit']['optimum']['quality']),reverse=True)
    summary['best_nonunit']=[dict(seed=r['seed'],thresholds=r['thresholds'],start=r['start'],
                                zero_rows=r['zero_rows'],ideal_null=not any(r['ideal_phase_defect']),
                                optimum=r['nonunit']['optimum']) for r in nonunit[:5]]
    best=sorted((r for r in records if 'optimum' in r['unit']),
                key=lambda r:Q(r['unit']['optimum']['quality']),reverse=True)[:12]
    summary['best']=[dict(seed=r['seed'],thresholds=r['thresholds'],start=r['start'],
                          zero_rows=r['zero_rows'],
                          optimum=r['unit']['optimum']) for r in best]
    output_path(__file__).write_text(json.dumps(dict(summary=summary,cases=records),indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k not in ('best','best_nonunit')},indent=2))
    print(json.dumps(summary['best'][:1],indent=2))
    print(json.dumps(summary['best_nonunit'][:1],indent=2))


if __name__ == '__main__':
    main()
