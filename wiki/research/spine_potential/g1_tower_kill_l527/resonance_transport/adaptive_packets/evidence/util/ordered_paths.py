"""Ordered packet paths and a precisely scoped merging obstruction.

Run support_search.py and enumeration.py first.
The first part consumes their exact, freshly generated support lists;
the merging theorem's witnesses and checks are generated independently.
"""

from __future__ import annotations

from .validation import OUTPUT, require

import json
import math
from fractions import Fraction
from pathlib import Path

from .support_search import controls, cube_root_floor, normalize, nonzero_subsums, prefix, value
from .enumeration import monotone_path, pole_fixture

HERE = OUTPUT


def ratio(row,state):
    return Fraction(state['P']**3,1 << (2*row['K']-row['D']))


def least_loss_path(rows):
    """Minimum accumulated negative quality increments, not net loss.

    Q-Q_terminal=-log2(R)/2. A downward quality step contributes
    log2(max(1,R_new/R_old))/2. Minimize the exact product of those
    factors over ALL states. The returned rational product and concrete
    signed supports certify the optimum in the finite identity graph.
    """
    active=[(Fraction(1),Fraction(1),[])]
    for row in reversed(rows[:-1]):
        next_states=[]
        grouped={}
        for state in row['states']:
            r=ratio(row,state)
            grouped.setdefault(r,[]).append(state)
        for r,witnesses in grouped.items():
            options=[]
            for oldr,cost,path in active:
                factor=max(Fraction(1),r/oldr)
                options.append((cost*factor,path,factor))
            if not options:
                continue
            best,path,factor=min(options,key=lambda x:x[0])
            witness=min(witnesses,key=lambda s:(s['b'],s['width'],tuple(tuple(t) for t in s['terms'])))
            next_states.append((r,best,path+[dict(j=row['j'],ratio=str(r),
                                    loss_factor=str(factor),state=witness)]))
        if not next_states:
            return dict(status='empty endpoint class',j=row['j'])
        active=next_states
    _,cost,path=min(active,key=lambda x:x[1])
    return dict(scope=least_loss_path.__doc__,status='complete',
                exact_debt_factor=str(cost),path=path)


def negative_gain_floor(rows,achieved_factor):
    """A first dip below terminal quality costs at least -that quality.

    In the strict-envelope, zero-bank-shift class, P is a positive
    integer prime to six. This gives a representation-independent
    discrete lower bound for any such dip, at each bank.
    """
    floors=[]
    for row in rows[:-1]:
        m=2*row['K']-row['D']
        require((m>0), 'ordered_paths: m>0')
        p=cube_root_floor(1 << m)+1
        while math.gcd(p,6)!=1:
            p+=1
        factor=Fraction(p**3,1 << m)
        require((factor>achieved_factor), 'ordered_paths: factor>achieved_factor')
        floors.append(dict(j=row['j'],m=m,first_possible_P=p,loss_floor=str(factor)))
    return dict(scope=negative_gain_floor.__doc__,floors=floors,
                achieved_factor=str(achieved_factor),no_negative_gain_path_can_improve=True)


def certify_same_orbit(suffix):
    fixture=suffix['fixture']
    a0,C0,N0=fixture['a'],fixture['C'],fixture['N']
    _,_,_,prefixes=prefix(fixture['depths'],fixture['gaps'])
    for row,(Dj,Kj,Aj) in zip(suffix['states'],[(0,0,0)]+prefixes):
        require((row['a']==a0-Dj), "ordered_paths: row['a']==a0-Dj")
        require((row['N']==N0-Kj), "ordered_paths: row['N']==N0-Kj")
        require((C0-3**(a0-Dj)*Aj==(1 << Kj)*row['C']), "ordered_paths: C0-3**(a0-Dj)*Aj==(1 << Kj)*row['C']")
        require((pow(2,row['N'],3**row['a'])==row['C']%3**row['a']), "ordered_paths: pow(2,row['N'],3**row['a'])==row['C']%3**row['a']")
        require((row['N']>row['C'].bit_length()), "ordered_paths: row['N']>row['C'].bit_length()")
        for st in row['states']:
            require((sum(value(t) for t in st['terms'])==st['b']*row['C']), "ordered_paths: sum(value(t) for t in st['terms'])==st['b']*row['C']")
            require((st['P']==st['b']*math.prod(abs(t[0]) for t in st['terms'])), "ordered_paths: st['P']==st['b']*math.prod(abs(t[0]) for t in st['terms'])")
    for j,(row,nxt) in enumerate(zip(suffix['states'],suffix['states'][1:])):
        g=fixture['gaps'][j]
        k=g+fixture['depths'][j+1]
        require((row['C']==3**nxt['a']*((1 << g)-1)+(1 << k)*nxt['C']), "ordered_paths: row['C']==3**nxt['a']*((1 << g)-1)+(1 << k)*nxt['C']")


def partitions(n,k):
    """All set partitions into at most k blocks, without ordered duplicates."""
    blocks=[]
    def rec(i):
        if i==n:
            yield tuple(tuple(b) for b in blocks)
            return
        for b in blocks:
            b.append(i)
            yield from rec(i+1)
            b.pop()
        if len(blocks)<k:
            blocks.append([i])
            yield from rec(i+1)
            blocks.pop()
    yield from rec(0)


def literal_terms(depths,gaps):
    """Exact correction C, one term per reset plus terminal pole offset."""
    _,_,_,rows=prefix(depths,gaps)
    D=sum(depths[:-1])
    a=D+depths[-1]
    terms=[]
    Dj=Kj=0
    for j,(d,g) in enumerate(zip(depths,gaps)):
        Dj+=d
        terms.append(normalize(((1 << g)-1)*(1 << Kj)*3**(a-Dj)))
        Kj=rows[j][1]
    terms.append((1,Kj,0))
    return terms


def width_five_repair(suffix):
    """Keep all old states, plus exact four-correction constructions.

    These additions are not an exhaustive width-five search.
    """
    rows=[]
    fixture=suffix['fixture']
    for row in suffix['states']:
        row=dict(row,states=list(row['states']))
        ds=fixture['depths'][row['j']:]
        gs=fixture['gaps'][row['j']:]
        atoms=literal_terms(ds,gs)
        seen=set()
        extra=[]
        for part in partitions(len(atoms),4):
            sums=[sum(value(atoms[j]) for j in group) for group in part]
            if any(n==0 for n in sums):
                continue
            terms=tuple(sorted(normalize(n) for n in sums))
            if terms in seen:
                continue
            seen.add(terms)
            P=math.prod(abs(t[0]) for t in terms)
            envelope=max(row['a'],*(t[2] for t in terms))
            if envelope!=row['a'] or P**3>=1 << (2*row['K']-row['D']):
                continue
            require((sum(sums)==row['C'] and nonzero_subsums(terms)), "ordered_paths: sum(sums)==row['C'] and nonzero_subsums(terms)")
            require((row['N']>(row['C']+sum(abs(n) for n in sums)).bit_length()), "ordered_paths: row['N']>(row['C']+sum(abs(n) for n in sums)).bit_length()")
            extra.append(dict(b=1,terms=terms,P=P,width=1+len(terms),envelope=envelope))
        if row['j']==0:
            # A nonlocal support from the four-reset ramp, then one extension.
            terms=((-35,3,13),(1,22,7),(1,30,0),(17,0,23))
            require((sum(value(t) for t in terms)==row['C']), "ordered_paths: sum(value(t) for t in terms)==row['C']")
            require((nonzero_subsums(terms)), 'ordered_paths: nonzero_subsums(terms)')
            require((595**3 < 1 << (2*row['K']-row['D'])), "ordered_paths: 595**3 < 1 << (2*row['K']-row['D'])")
            extra.append(dict(b=1,terms=terms,P=595,width=5,envelope=row['a']))
        row['states']+=extra
        row['construction_count']=len(extra)
        rows.append(row)
    repaired=dict(fixture=fixture,states=rows)
    certify_same_orbit(repaired)
    return dict(scope=width_five_repair.__doc__,states=rows,
                monotone_path=monotone_path(rows),least_loss=least_loss_path(rows))


def ramp_atoms(r):
    require((r>=4), 'ordered_paths: r>=4')
    D=r*(r+3)//2
    K=r*(r+7)//2
    a=(r*r+5*r+4)//2
    H=a-20
    atoms=[(17,0,H+16),(-35,3,H+6),(1,22,H)]
    for j in range(5,r+1):
        Kj=j*(j+7)//2
        Hj=(j*j+5*j-36)//2
        atoms.append((1,Kj,H-Hj))
    require((all(atoms[i][1]<atoms[i+1][1] and atoms[i][2]>atoms[i+1][2]
               for i in range(len(atoms)-1))), 'ordered_paths: all(atoms[i][1]<atoms[i+1][1] and atoms[i][2]>atoms[i+1][2] for i in range(len(atoms)-1))')
    _,_,A,_=prefix(list(range(2,r+3)),[1]*r)
    C=3**(r+2)*A+(1 << K)
    require((sum(value(t) for t in atoms)==C), 'ordered_paths: sum(value(t) for t in atoms)==C')
    return dict(r=r,D=D,K=K,a=a,H=H,C=C,atoms=atoms)


def merging_barrier_tests():
    # Uniform signed separation for every subset of the atoms.
    B=280*3**6
    first=17*3**16
    t4=Fraction(1 << 22)
    t5=Fraction(1 << 30,3**7)
    t6=Fraction(1 << 39,3**15)
    q=Fraction(1 << 10,3**9)
    require((first>2*B and t4>Fraction(3*B,2) and t5>Fraction(3*B,2)), 'ordered_paths: first>2*B and t4>Fraction(3*B,2) and t5>Fraction(3*B,2)')
    require((t6/(1-q)<Fraction(B,2)), 'ordered_paths: t6/(1-q)<Fraction(B,2)')
    output=[]
    for r in range(4,13):
        row=ramp_atoms(r)
        integer_fixture=pole_fixture('merged_ramp_'+str(r),list(range(2,r+3)),[1]*r)
        require((integer_fixture['C']==row['C'] and integer_fixture['a']==row['a']), "ordered_paths: integer_fixture['C']==row['C'] and integer_fixture['a']==row['a']")
        atoms=row['atoms']
        vs=[value(t) for t in atoms]
        require((integer_fixture['N']>(row['C']+sum(abs(n) for n in vs)).bit_length()), "ordered_paths: integer_fixture['N']>(row['C']+sum(abs(n) for n in vs)).bit_length()")
        for mask in range(1,1 << len(atoms)):
            indices=[i for i in range(len(atoms)) if mask>>i&1]
            s=sum(vs[i] for i in indices)
            require((2*abs(s)>=abs(vs[indices[0]])), 'ordered_paths: 2*abs(s)>=abs(vs[indices[0]])')
        gaps=[atoms[i][2]-atoms[i+1][2] for i in range(len(atoms)-1)]
        counts=0
        minima={}
        standard=relaxed=0
        best_states={}
        for part in partitions(len(atoms),3):
            ts=[normalize(sum(vs[j] for j in group)) for group in part]
            k=len(ts)
            P=math.prod(abs(t[0]) for t in ts)
            require((all(t[2]<=row['a'] for t in ts)), "ordered_paths: all(t[2]<=row['a'] for t in ts)")
            span=sum(atoms[min(group)][2]-atoms[max(group)][2] for group in part)
            lower=atoms[0][2]-sum(sorted(gaps,reverse=True)[:k-1])
            require((span>=lower and 2*P>=3**span), 'ordered_paths: span>=lower and 2*P>=3**span')
            if r>=9 and k<=3:
                require((2*P>=3**(row['D']-r-5)), "ordered_paths: 2*P>=3**(row['D']-r-5)")
            counts+=1
            if k not in minima or P<minima[k]:
                minima[k]=P
                best_states[k]=dict(partition=part,terms=ts,P=P)
            standard+=P**3 < 1 << (2*row['K']-row['D'])
            relaxed+=P**6 < 1 << (5*row['K']-row['D'])
        # Concrete fixed-frontier repair by merging the entire remaining tail.
        tail=sum(vs[2:])
        fixed=[atoms[0],atoms[1],normalize(tail)]
        fixed_P=math.prod(abs(t[0]) for t in fixed)
        if r==5:
            require((fixed_P==1453585 and fixed_P**6 < 1 << 130), 'ordered_paths: fixed_P==1453585 and fixed_P**6 < 1 << 130')
        if r==6:
            require((fixed_P==9614959025 and fixed_P**6 > 1 << 168), 'ordered_paths: fixed_P==9614959025 and fixed_P**6 > 1 << 168')
        result=dict(r=r,D=row['D'],K=row['K'],C=row['C'],atoms=atoms,integer_fixture=integer_fixture,
                    partition_count=counts,minima=minima,best_states=best_states,
                    standard_positive=standard,relaxed_positive=relaxed,
                    fixed_frontier_price=fixed_P)
        output.append(result)
        print('all merges',r,'partitions',counts,'minP',minima,
              'gaining',standard,relaxed,flush=True)
    return dict(signed_tail_bound=str(t6/(1-q)),negative_atom=B,
                rows=output,controls=controls())


def main():
    source=json.loads((HERE/'enumeration.json').read_text())
    output=dict(scope=__doc__,ordered=[])
    for row in source['suffixes']:
        certify_same_orbit(row)
        result=least_loss_path(row['states'])
        result['name']=row['fixture']['name']
        if result['name']=='perturbed':
            result['negative_gain_guard']=negative_gain_floor(row['states'],
                                               Fraction(result['exact_debt_factor']))
        output['ordered'].append(result)
        print('ordered',result['name'],result['status'],result.get('exact_debt_factor'),flush=True)
    repair=width_five_repair(source['suffixes'][-1])
    output['width_five']=repair
    print('width five',repair['least_loss']['status'],repair['least_loss'].get('exact_debt_factor'),
          [x['status'] for x in repair['monotone_path']],flush=True)
    output['merging']=merging_barrier_tests()
    (HERE/'ordered_paths.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
