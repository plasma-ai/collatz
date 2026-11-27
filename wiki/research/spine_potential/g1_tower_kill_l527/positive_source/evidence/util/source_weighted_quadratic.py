"""Exact source-node quadratic pairs and paid weighted congruence reduction."""
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import itertools
import json

from flint import fmpz_mat
from source_moments import CHECKER, OUTPUT, ramp_nodes, burst_nodes, orbit_nodes, check, val, bits


def floorlog(q):
    q=Q(q)
    k=q.numerator.bit_length()-q.denominator.bit_length()
    if q<Q(2)**k:
        k-=1
    check(Q(2)**k<=q<Q(2)**(k+1), 'exact dyadic norm scale')
    return k


def source_residue(rows,H,p=3):
    modulus=2**H
    return sum(c*pow(2,s,modulus)*pow(pow(p,s,modulus),-1,modulus) for s,e,c in rows if e+s<H)%modulus


def weighted_basis(w,H):
    t=val(w[0],2)
    target=max(H-t,0)
    modulus=2**target
    rel=[wi/w[0] for wi in w]
    check(all(val(x,2)>=0 for x in rel),'first source valuation is least')
    residues=[x.numerator*pow(x.denominator,-1,modulus)%modulus for x in rel]
    lattice=[[modulus]+[0]*(len(w)-1)]
    for i in range(1,len(w)):
        row=[-residues[i]]+[0]*(len(w)-1)
        row[i]=1
        lattice.append(row)
    exponents=[floorlog(wi)//2 for wi in w]
    scales=[2**(e-min(exponents)) for e in exponents]
    reduced=fmpz_mat([[x*s for x,s in zip(row,scales)] for row in lattice]).lll()
    out=[]
    for i in range(len(w)):
        row=[]
        for j in range(len(w)):
            a=int(reduced[i,j])
            check(a%scales[j]==0,'exact weighted lattice recovery')
            row.append(a//scales[j])
        check(sum(residues[j]*row[j] for j in range(len(w)))%modulus==0,'linear source congruence')
        out.append(row)
    return out


def candidates(basis):
    out=set()
    for i,a in enumerate(basis):
        out.add(tuple(a))
        for b in basis[i+1:]:
            for sign in (-1,1):
                out.add(tuple(x+sign*y for x,y in zip(a,b)))
    return sorted(out)


def certify(name,rows,z,H,p=3,seed=None,sign=1,kind='reduced'):
    L=len(z)
    w=[c*Q(2,p)**s for s,e,c in rows[:L]]
    F=sum(w,Q(0)); S=sum((a*b for a,b in zip(w,z)),Q(0))
    D=sum((a*b*b for a,b in zip(w,z)),Q(0))
    check(D>0,'nonzero weighted vector')
    C=sum((w[i]*w[j]*(z[i]-z[j])**2 for i in range(L) for j in range(i+1,L)),Q(0))
    check(C==F*D-S*S and C>=0,'complete weighted variance identity')
    r=C/D
    a,b=r.numerator,r.denominator
    check(gcd(a,b)==1 and a>=0 and b>0,'primitive positive pair')
    cap=rows[-1][0]+rows[-1][1]
    residue=source_residue(rows,cap,p)
    observed=(a-b*residue)%(2**cap)
    V=cap if observed==0 else val(observed,2)
    if seed is not None:
        Y=(p-2)*seed+sign
        check((Y+sign*residue)%(2**cap)==0,'one actual seed source')
        value=b*Y+sign*a
        check(value%2**V==0,'actual original value precision')
        if sign==1:
            check(0<value<=max(1,Y)*(a+b),'original positive integer ceiling')
    else:
        value=None
    return dict(name=name,L=L,H=H,kind=kind,z=z,V=V,
                height_bits=bits(a+b),gain_bits=V-bits(a+b),
                S_order=val(S,2),D_order=val(D,2),
                pair=[str(b),str(sign*a)],actual_value=None if value is None else str(value))


def main():
    records=[]
    cases=[('ramp',ramp_nodes(40),3,None,1),('curved',burst_nodes(100),3,None,1),
           ('seed27',orbit_nodes(27,100),3,27,1),('seed7',orbit_nodes(7,100),3,7,1),
           ('minus5',orbit_nodes(5,100,3,-1),3,5,-1),
           ('quinary7',orbit_nodes(7,100,5,1),5,7,1)]
    for name,rows,p,seed,sign in cases:
        for L in (3,5,7,10,14):
            w=[c*Q(2,p)**s for s,e,c in rows[:L]]
            T=rows[L][0]+rows[L][1]
            for H in sorted({max(1,T//4),max(1,T//2),max(1,3*T//4),T}):
                B=weighted_basis(w,H)
                for z in candidates(B):
                    records.append(certify(name,rows,z,H,p,seed,sign))
            # Native-coordinate box tests without a congruence selection.
            if L<=7:
                for z in itertools.product((-1,0,1),repeat=L):
                    if z[0]!=1:
                        continue
                    records.append(certify(name,rows,z,None,p,seed,sign,'node_box'))
            local=[x for x in records if x['name']==name and x['L']==L]
            best=max(local,key=lambda r:r['gain_bits'])
            print(json.dumps({k:v for k,v in best.items() if k not in ('pair','actual_value')}),flush=True)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(records,indent=2)+'\n')
    print('PASS:',len(records),'complete node-coordinate quadratic pairs and controls')


if __name__=='__main__':
    main()

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
