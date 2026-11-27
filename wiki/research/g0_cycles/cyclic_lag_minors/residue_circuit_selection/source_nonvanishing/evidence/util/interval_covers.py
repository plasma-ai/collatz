"""Paid primitive-pair interval covers and mixed-parity transport first tests.

No word census: the five previously declared windows and all 31 native
controls. Source labels enter only after graph/interval selection.
"""
from nonvanishing_paths import OUTPUT, ROOT, SUPPORT
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = ROOT
HERE = OUTPUT
UTIL = SUPPORT
sys.path.insert(0, str(UTIL))
import circuit_paths
circuit_paths.OUTPUT = HERE
from audit import source, ASSET
from residue_circuits import shortcut
from refined_and_signed import mass_bins
from local_charges import affine_rows
from packing import context_residues, graph_cycles, form
from native_circuits import from_bits, norm

sys.set_int_max_str_digits(0)


def interval(row, modulus):
    a, b = row
    require((a), 'interval_covers: a')
    x, y = (-modulus-b)/a, (modulus-b)/a
    return min(x, y), max(x, y)


def difference(rows, i, j):
    return tuple(rows[i][k]-rows[j][k] for k in (0, 1))


def root_class(bits, left, right, mu=3, forcing=1):
    require((left<=0<=right), 'interval_covers: left<=0<=right')
    p,s=1,0
    for j in range(right):
        if bits[j%len(bits)]:
            p,s=mu*p,mu*s+forcing*(1<<j)
    u=1<<right
    r2=-s*pow(p,-1,u)%u if u>1 else 0
    s=t=0
    for j in range(-left):
        if bits[(left+j)%len(bits)]:
            s,t=mu*s+forcing*(1<<j),t+1
    v=mu**t
    r3=s*pow(1<<(-left),-1,v)%v if v>1 else 0
    r=r2+u*((r3-r2)*pow(u,-1,v)%v) if v>1 else r2
    return r,u*v


def native_divisor(row, r, Q, mu=3):
    a,b=row
    x,y=a*r+b,a*Q
    require((x.denominator==y.denominator==1), 'interval_covers: x.denominator==y.denominator==1')
    g=math.gcd(x.numerator,y.numerator)
    if not g:
        return 0,0
    native=1
    for p in (2,mu):
        while g%p==0:
            native*=p
            g//=p
    return native,g


def minimum_pair_ratio_at(x, rows, candidates):
    vals={i:a*x+b for i,(a,b) in rows.items()}
    scale=math.lcm(*(v.denominator for v in vals.values()))
    vals={i:int(v*scale) for i,v in vals.items()}
    best_num=best_M=None
    for r in candidates.values():
        i,j=r['phases']
        n=abs(vals[i]-vals[j])
        if best_num is None or n*best_M<best_num*r['M']:
            best_num,best_M=n,r['M']
    return F(best_num,scale*best_M)


def merge_intervals(intervals):
    """Open intervals: a touching endpoint must not silently disappear."""
    merged = []
    for left, right, witness in sorted(intervals, key=lambda r: (r[0], r[1])):
        if merged and left < merged[-1][1]:
            if right > merged[-1][1]:
                merged[-1][1] = right
                merged[-1][2].append(witness)
        else:
            merged.append([left, right, [witness]])
    return merged


def native_controls(data):
    controls=[(name,shortcut(w),mu,c) for name,w,mu,c in data['sources'] if len(w)<=10]
    controls += [('interleaving '+str(i+1),list(map(int,bits)),3,1)
        for i,bits in enumerate(data['controls']['short_interleaved_words'])]
    r=data['controls']['high_control']
    controls += [('offset 5077565',list(map(int,r['word'])),3,r['c'])]
    return controls


def test_transport(indices, bits, rows, residues, h, t, lo, hi):
    M=(1<<h)*3**t
    mid=(lo+hi)/2
    weights={i:rows[i][0]*mid+rows[i][1] for i in indices}
    cycles, _ = graph_cycles(indices, residues, weights)
    eligible=[]
    for coeff in cycles:
        odd={i:c for i,c in coeff.items() if bits[i%len(bits)]}
        require((sum(odd.values())==0), 'interval_covers: sum(odd.values())==0')
        if len(odd)!=2 or sorted(odd.values())!=[-1,1] or len(odd)==len(coeff):
            continue
        i,j=sorted(odd)
        require((residues[i][0]==residues[j][0]), 'interval_covers: residues[i][0]==residues[j][0]')
        O=form(odd, rows)
        P=form(coeff, rows)
        shifted={i+1:c for i,c in coeff.items()}
        T=form(shifted, rows)
        require((tuple(2*x for x in T)==tuple(P[k]+2*O[k] for k in (0,1))), 'interval_covers: tuple(2*x for x in T)==tuple(P[k]+2*O[k] for k in (0,1))')
        delta=residues[i][1]-residues[j][1]
        odd_divisor=(1<<h)*math.gcd(3**t,delta)
        transported=math.gcd(M//2,odd_divisor)
        bounds=[]
        for polynomial,mod in [(P,M),(T,transported),(O,odd_divisor)]:
            bounds.append(max(abs(polynomial[0]*lo+polynomial[1]),
                abs(polynomial[0]*hi+polynomial[1]))/mod)
        root=None if not P[0] else -P[1]/P[0]
        risky_root=(root is not None and root.denominator==1 and lo<=root<=hi)
        same_root=bool(P[0] and O[0] and P[0]*O[1]==P[1]*O[0])
        left=min([0]+[residues[k][2][0] for k in coeff])
        right=max([0]+[residues[k][2][1] for k in coeff])
        r,Q=root_class(bits,left,right)
        exact=[]
        for poly,old in [(P,M),(T,transported)]:
            modulus,cofactor=native_divisor(poly,r,Q)
            if not modulus:
                require((poly==(0,0)), 'interval_covers: poly==(0,0)')
                modulus=old
            require((modulus%old==0), 'interval_covers: modulus%old==0')
            bound=max(abs(poly[0]*lo+poly[1]),abs(poly[0]*hi+poly[1]))/modulus
            exact.append({'modulus':str(modulus),'bound':str(bound),
                'non_native_cofactor_bits':cofactor.bit_length()})
        eligible.append({'support':sorted(coeff.items()), 'odd_pair':[i,j],
            'M':M,'odd_divisor':odd_divisor,'transported_divisor':transported,
            'bounds':list(map(str,bounds)), 'root':str(root),
            'integer_root_in_interval':risky_root,'same_root_as_odd_pair':same_root,
            'independent_affine_forms':bool(P[0]*T[1]-P[1]*T[0]),
            'joint_strict':max(bounds[:2])<1,
            'primitive_common_root_strict':bool(same_root and bounds[0]<1),
            'transport_rescues_integer_root':bool(risky_root and (max(bounds[:2])<1 or (same_root and bounds[0]<1))),
            'complete_window':[left,right],'complete_precision_bits':Q.bit_length(),
            'complete_divisors':exact,
            'complete_joint_strict':all(F(v['bound'])<1 for v in exact)})
    best=min(eligible,key=lambda r:max(map(F,r['bounds'][:2]))) if eligible else None
    complete_best=min(eligible,key=lambda r:max(F(v['bound']) for v in r['complete_divisors'])) if eligible else None
    return {'basis_cycles':len(cycles),'eligible_odd_pair_cycles':len(eligible),
        'best_joint':best,'joint_strict_count':sum(r['joint_strict'] for r in eligible),
        'primitive_common_root_strict_count':sum(r['primitive_common_root_strict'] for r in eligible),
        'rescued_integer_roots':[r for r in eligible if r['transport_rescues_integer_root']],
        'complete_best':complete_best,
        'complete_joint_strict_count':sum(r['complete_joint_strict'] for r in eligible),
        'complete_integer_root_rescues':[r for r in eligible if r['complete_joint_strict'] and r['integer_root_in_interval']]}


def stress(name,w,left,right,h0,t0):
    D,odd=source(w)
    cut=min(range(len(w)),key=odd.__getitem__)
    wr=w[cut:]+w[:cut]
    D,odd=source(wr)
    bits=shortcut(wr)
    lo,hi=mass_bins(wr,16)
    indices=list(range(left,right+1))
    rows=affine_rows(bits,list(range(left,right+2)))
    require((len({i%len(bits) for i in indices})==len(indices)), 'interval_covers: len({i%len(bits) for i in indices})==len(indices)')
    # Identical phase/power family to the preceding single-pair attempt.
    candidates={}
    for h,t in [(h,t) for h in (2,4,6,8) for t in (0,2,4)]:
        M=(1<<h)*3**t
        groups={}
        for i in indices:
            u,v,window=context_residues(bits,i,h,t)
            groups.setdefault((u,v),[]).append((i,window))
        for group in groups.values():
            for z,(i,wi) in enumerate(group):
                for j,wj in group[z+1:]:
                    if (i,j) in candidates and candidates[i,j]['M']>=M:
                        continue
                    a,b=difference(rows,i,j)
                    require((a), 'interval_covers: a')
                    lower,upper=interval((a,b),M)
                    candidates[i,j]={'phases':[i,j],'h':h,'t':t,'M':M,
                        'a':a,'b':b,'interval':(lower,upper),
                        'full_window':[min(0,wi[0],wj[0]),max(0,wi[1],wj[1])]}
    relevant=[(r['interval'][0],r['interval'][1],r['phases'])
        for r in candidates.values() if r['interval'][1]>lo and r['interval'][0]<hi]
    merged=merge_intervals(relevant)
    covers=any(a<lo and hi<b for a,b,_ in merged)
    gaps=[]
    cursor=lo
    for a,b,_ in merged:
        if a>=cursor:
            gaps.append((cursor,min(hi,a)))
        cursor=max(cursor,b)
        if cursor>hi:
            break
    if cursor<=hi:
        gaps.append((cursor,hi))
    gaps=[(max(a,lo),min(b,hi)) for a,b in gaps if max(a,lo)<=min(b,hi)]
    require((covers == (not gaps)), 'interval_covers: covers == (not gaps)')
    # Any uncovered point is a rigorous obstruction to every product of
    # these individual pair gaps with their already-certified moduli.
    witnesses=[]
    for a,b in gaps:
        x=(a+b)/2
        ratio=minimum_pair_ratio_at(x,rows,candidates)
        require((ratio>=1), 'interval_covers: ratio>=1')
        witnesses.append({'point':str(x),'minimum_pair_ratio':str(ratio),
            'point_float':float(x),'minimum_pair_ratio_float':float(ratio)})
    residues={i:context_residues(bits,i,h0,t0) for i in indices}
    transport=test_transport(indices,bits,rows,residues,h0,t0,lo,hi)
    # Source labels only replay the already-selected intervals and transport.
    z=F(odd[0],D)
    require((lo<z<hi), 'interval_covers: lo<z<hi')
    actual_covered=any(a<z<b for a,b,_ in merged)
    require((len(set(odd))==len(odd)), 'interval_covers: len(set(odd))==len(odd)')
    best_value=minimum_pair_ratio_at(z,rows,candidates)
    result={'name':name,'A':len(bits),'K':len(wr),'phase_window':[left,right],
        'precision_family':[[h,t] for h in (2,4,6,8) for t in (0,2,4)],
        'paid_interval':list(map(str,(lo,hi))), 'pair_count':len(candidates),
        'relevant_intervals':len(relevant),'cover':covers,
        'merged_intervals':[{'interval':list(map(str,(a,b))),'extending_pairs':c} for a,b,c in merged],
        'uncovered_intervals':[list(map(str,g)) for g in gaps],
        'uncovered_witnesses':witnesses,'actual_rational_is_covered':actual_covered,
        'actual_best_pair_ratio':str(best_value),'actual_best_pair_ratio_float':float(best_value),
        'transport':transport}
    print(name,'pairs',len(candidates),'cover',covers,'gaps',len(gaps),
        'actual',actual_covered,'actual best',float(best_value),
        'transport eligible',transport['eligible_odd_pair_cycles'],
        'joint strict',transport['joint_strict_count'],
        'complete strict',transport['complete_joint_strict_count'],flush=True)
    return result


def controls(data):
    pair_checks=cycle_checks=transport_checks=0
    wrong_prime_example=None
    zero_joint=[]
    for name,bits,mu,c in native_controls(data):
        xs,forcing=from_bits(bits,mu,c)
        require((len(set(xs))==len(xs)), 'interval_covers: len(set(xs))==len(xs)')
        for h,t in [(2,1),(4,2),(6,3)]:
            M=(1<<h)*mu**t
            indices=list(range(len(bits)))
            residues={i:context_residues(bits,i,h,t,mu,forcing) for i in indices}
            for i in indices:
                u,v,_=residues[i]
                require((xs[i]%(1<<h)==u and xs[i]%(mu**t)==v), 'interval_covers: xs[i]%(1<<h)==u and xs[i]%(mu**t)==v')
                for j in range(i):
                    if residues[i][:2]==residues[j][:2]:
                        d=xs[i]-xs[j]
                        require((d and d%M==0 and abs(d)>=M and norm(d,mu)>=1), 'interval_covers: d and d%M==0 and abs(d)>=M and norm(d,mu)>=1')
                        pair_checks+=1
            cycles,_=graph_cycles(indices,residues,dict(enumerate(xs)))
            for coeff in cycles:
                P=sum(c*xs[i] for i,c in coeff.items())
                odd={i:c for i,c in coeff.items() if bits[i]}
                O=sum(c*xs[i] for i,c in odd.items())
                T=sum(c*xs[(i+1)%len(bits)] for i,c in coeff.items())
                require((sum(odd.values())==0), 'interval_covers: sum(odd.values())==0')
                require((2*T==P+(mu-1)*O and P%M==0), 'interval_covers: 2*T==P+(mu-1)*O and P%M==0')
                cycle_checks+=1
                if len(odd)!=2 or sorted(odd.values())!=[-1,1] or len(odd)==len(coeff):
                    continue
                i,j=sorted(odd)
                require((residues[i][0]==residues[j][0]), 'interval_covers: residues[i][0]==residues[j][0]')
                odd_divisor=(1<<h)*math.gcd(mu**t,residues[i][1]-residues[j][1])
                transported=math.gcd(M//2,(mu-1)//2*odd_divisor)
                require((O%odd_divisor==0 and T%transported==0), 'interval_covers: O%odd_divisor==0 and T%transported==0')
                require((P or T), 'interval_covers: P or T')
                transport_checks+=1
                if T%(mu**t) and wrong_prime_example is None:
                    wrong_prime_example={'name':name,'mu':mu,'forcing':forcing,
                        'bits':bits,'labels':xs,'h':h,'t':t,'M':M,
                        'support':sorted(coeff.items()),'odd_pair':[i,j],
                        'F':P,'O':O,'F_next':T,'odd_divisor':odd_divisor,
                        'transported_divisor':transported}
    require((len(native_controls(data))==31), 'interval_covers: len(native_controls(data))==31')
    return {'sources':31,'pair_checks':pair_checks,'cycle_checks':cycle_checks,
        'transport_checks':transport_checks,'false_prime_preservation':wrong_prime_example}


def main():
    data=json.loads(ASSET.read_text())
    words={name:w for name,w,mu,c in data['sources']}
    words.update({'long trial '+str(r['trial']):r['word'] for r in data['long']})
    specs=[('original 306',0,24,8,6),('modified 306',-208,59,6,8),
           ('third 306',-168,96,10,6),('long trial 1',-610,20,4,8),
           ('long trial 3',-46,22,8,6)]
    output={'stress':[]}
    for name,left,right,h,t in specs:
        output['stress'].append(stress(name,words[name],left,right,h,t))
        (HERE/'interval_covers.json').write_text(json.dumps(output,indent=2)+'\n')
    output['controls']=controls(data)
    (HERE/'interval_covers.json').write_text(json.dumps(output,indent=2)+'\n')
    print('PASS',output['controls'],flush=True)


if __name__=='__main__':
    main()
