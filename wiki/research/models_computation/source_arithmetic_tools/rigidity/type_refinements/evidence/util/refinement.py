"""Exact one-type Schur lifts, including their integral order and full price."""
from common import OUT, require
from pathlib import Path
from fractions import Fraction
from math import gcd, lcm
import importlib.util
import json
import sys
from flint import fmpz_mat

sys.set_int_max_str_digits(100000)
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('local_words',HERE/'local_words.py')
local=importlib.util.module_from_spec(spec)
spec.loader.exec_module(local)
core=local.core

def prefix(p,q,s,cap):
    ys,w=[s],[]
    for _ in range(cap):
        e=(-ys[-1])%q
        if e>1:
            break
        w.append(e)
        require((p*ys[-1]+(p-q)*e)%q==0, 'refinement: (p * ys[-1] + (p - q) * e) % q == 0')
        ys.append((p*ys[-1]+(p-q)*e)//q)
    return ys,w

def columns(w,groups,k):
    return [[sum(w[j+i] for j in group) for i in range(k)] for group in groups]

def split_lift(w,groups,k,index,left,right):
    matrix=columns(w,groups,k)
    t=len(groups)
    h=fmpz_mat([row+[int(i==j) for j in range(t)] for i,row in enumerate(matrix)]).hnf()
    rows=core.rows(h)
    hb=[row for row in rows if any(row[:k])]
    v=[sum(w[j+i] for j in right) for i in range(k)]
    residual=list(map(Fraction,v))
    coeff=[]
    for row in hb:
        pivot=next(i for i,a in enumerate(row[:k]) if a)
        c=residual[pivot]/row[pivot]
        coeff.append(c)
        residual=[a-c*b for a,b in zip(residual,row[:k])]
    if any(residual):
        return dict(rank_increase=True,rank_before=len(hb)),None
    d=lcm(*(c.denominator for c in coeff))
    old=[sum(int(d*c)*row[k+j] for c,row in zip(coeff,hb)) for j in range(t)]
    require(all(sum(old[j]*matrix[j][i] for j in range(t))==d*v[i] for i in range(k)), 'refinement: all((sum((old[j] * matrix[j][i] for j in range(t))) == d * v[i] for i in range(k)))')
    row=[0]*sum(map(len,groups))
    for a,g in zip(old,groups):
        for j in g:
            row[j]-=a
    for j in right:
        row[j]+=d
    require(all(sum(row[j]*w[j+i] for j in range(len(row)))==0 for i in range(k)), 'refinement: all((sum((row[j] * w[j + i] for j in range(len(row)))) == 0 for i in range(k)))')
    require(row[right[0]]-row[left[0]]==d, 'refinement: row[right[0]] - row[left[0]] == d')
    return dict(rank_increase=False,rank_before=len(hb),order=d,minimum_split_mass=d*min(len(left),len(right)),
                raw_norm=sum(map(abs,row)),raw_row=row),row

def scan(name,w,n,k,maxell,actual=None):
    groups=[list(range(n))]
    records=[]
    initial=None
    if not any(columns(w,groups,k)[0]):
        row=[1]*n
        initial=dict(row=row,norm=n)
        if actual is not None:
            p,q,chart,ys=actual
            initial['full_price']=core.full_pair(ys,w,row,p,q,chart,k)
    for ell in range(maxell):
        for group in list(groups):
            left=[j for j in group if w[j+ell]==0]
            right=[j for j in group if w[j+ell]==1]
            if not left or not right:
                continue
            index=groups.index(group)
            record,row=split_lift(w,groups,k,index,left,right)
            record.update(ell=ell+1,old_types=len(groups),left=left,right=right)
            if row is not None:
                record['GE_1']={f'{p}/{q}':local.ge(row,p,q,k) for p,q,_ in core.NATIVE}
                if actual is not None:
                    p,q,chart,ys=actual
                    phi=sum(a*y for a,y in zip(row,ys))
                    record['actual_phi']=phi
                    if phi:
                        record['full_price']=core.full_pair(ys,w,row,p,q,chart,k)
            records.append(record)
            groups[index:index+1]=[left,right]
        print(name,'ell',ell+1,'types',len(groups),'finite_order_splits',
              sum(not r['rank_increase'] for r in records),flush=True)
    dependent=[r for r in records if not r['rank_increase']]
    summary=dict(name=name,n=n,k=k,maxell=maxell,final_types=len(groups),
                 dependent_splits=len(dependent),
                 max_order=max((r['order'] for r in dependent),default=0),
                 min_raw_norm=min((r['raw_norm'] for r in dependent),default=None),
                 actual_source=None if actual is None else actual[3][0])
    print('SUMMARY',summary,flush=True)
    return dict(summary=summary,initial=initial,records=records)

def boundary_checks():
    # A primitive congruence row need not be in the exact Hankel kernel.
    p,q,s=9,8,7
    ys,w=prefix(p,q,s,2)
    row=[8,1]
    require(ys==[7,8,9] and w==[1,0], 'refinement: ys == [7, 8, 9] and w == [1, 0]')
    require(sum(a*y for a,y in zip(row,ys))==64, 'refinement: sum((a * y for a, y in zip(row, ys))) == 64')
    require(sum(a*e for a,e in zip(row,w))==8, 'refinement: sum((a * e for a, e in zip(row, w))) == 8')
    require(gcd(*row)==1, 'refinement: gcd(*row) == 1')
    # One finite word does not specify its terminal Cartier residue.
    two=[]
    for s in (8,64):
        ys,w=prefix(9,8,s,1)
        require(w==[0], 'refinement: w == [0]')
        two.append(dict(source=s,endpoint=ys[-1],terminal_residue=ys[-1]%8))
    require([r['terminal_residue'] for r in two]==[1,0], "refinement: [r['terminal_residue'] for r in two] == [1, 0]")
    # At a fixed finite prefix, terminal residues read the still free source
    # quotient. Enumerate depth two for all three ratios without scanning q^2.
    extensions=[]
    for p,q,_ in core.NATIVE:
        M=3
        modulus=q**2
        a=pow(p,M,modulus)
        require(gcd(a,modulus)==1, 'refinement: gcd(a, modulus) == 1')
        for t in (0,1,2,q-1,q,q+1,modulus-1):
            s=q**M*(t+1)
            endpoint=p**M*(t+1)
            require(endpoint%modulus == a*(t+1)%modulus, 'refinement: endpoint % modulus == a * (t + 1) % modulus')
        extensions.append(dict(p=p,q=q,M=M,section_depth=2,unit=a,modulus=modulus))
    # Monomial-feature count is an upper rank bound, not a kernel lower bound.
    K=4
    ys,w=prefix(9,8,8**(K+1),K+1)
    require(w==[0]*(K+1), 'refinement: w == [0] * (K + 1)')
    value=ys[0]**2-ys[1]**2
    require(value!=0 and value%8**K==0, 'refinement: value != 0 and value % 8 ** K == 0')
    return dict(congruence=dict(source=7,word=w[:0]+[1,0],row=[8,1],value=64,missed_contact=8),
                terminal_residues=two,boundary_extensions=extensions,
                polynomial=dict(K=K,N=2,source=ys[0],row=[1,-1],value=value,
                                formal_feature_count=1+K+K*(K-1)//2,rank=1))

def main():
    out=dict(boundaries=boundary_checks(),scans=[])
    d=json.loads((local.BASE/'geometric_rows/evidence/assets/dense_direction.json').read_text())
    out['scans'].append(scan('norm26',list(map(int,d['word'])),65,32,8))
    for p,q,s,chart in ((9,8,891711488,(1,5,2)),(3,2,1,(1,0,1))):
        ys,w=prefix(p,q,s,18)
        for M in (3,8,12,18):
            n=(2*(M+1)+2)//3
            k=M-n+1
            out['scans'].append(scan(f'fixed_{p}_{q}_{M}',w[:M],n,k,
                min(5,k),actual=(p,q,chart,ys[:M+1])))
    core.content_and_cycles()
    (OUT / 'refinement.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
