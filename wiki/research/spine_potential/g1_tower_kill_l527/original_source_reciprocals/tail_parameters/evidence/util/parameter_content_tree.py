"""Exact p-adic content trees for all primitive rational parameter directions."""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
from math import gcd,comb
import os,json,time
from flint import fmpz_poly,nmod_poly
import positive_hankel as h
from parameter_ideal import vp


def compose(row,a,b):
    out=[0]*len(row)
    for j,c in enumerate(row):
        for k in range(j+1):out[k]+=c*comb(j,k)*a**(j-k)*b**k
    return out


def tree(record,p,limit=20000):
    started=time.monotonic();cs=[[int(x) for x in row] for row in record['coefficient_matrix']]
    n=record['N'];leaves=[];nodes=0;max_depth=0
    # chart 0: S=1,T=z. chart 1: S=p*z,T=1.
    todo=[(0,0,1,0,cs),(1,0,1,0,[[row[n-k]*p**k for k in range(n+1)] for row in cs])]
    while todo:
        chart,a,mod,base,rows=todo.pop();nodes+=1
        h.require(nodes<=limit,'bounded exact residue tree')
        shift=min(vp(x,p)[0] for row in rows for x in row if x)
        base+=shift;rows=[[x//p**shift for x in row] for row in rows]
        common=nmod_poly([],p)
        for row in rows:common=common.gcd(nmod_poly([x%p for x in row],p))
        h.require(not common.is_zero(),'normalized residue ideal has a unit coefficient')
        roots=[r for r in range(p) if int(common(r))==0]
        max_depth=max(max_depth,mod.bit_length())
        for r in range(p):
            if r in roots:
                new=[compose(row,r,p) for row in rows]
                todo.append((chart,a+mod*r,mod*p,base,new))
            else:
                leaves.append(dict(chart=chart,residue=str(a+mod*r),modulus=str(mod*p),content=base))
    # Each returned leaf is a complete cell on which the content equals base.
    # Exact content evaluation at two nonnegative representatives checks the
    # transformed p-adic recursion without relying on a cached return.
    for leaf in leaves:
        z=int(leaf['residue']);mod=int(leaf['modulus'])
        for k in (0,1):
            zz=z+k*mod;s,t=(1,zz) if leaf['chart']==0 else (p*zz,1)
            vals=[sum(row[j]*s**(n-j)*t**j for j in range(n+1)) for row in cs]
            actual=vp(gcd(*vals),p)[0]
            h.require(actual==leaf['content'],'complete primitive content on a retained p-adic cell')
    result=dict(N=n,prime=p,nodes=nodes,leaves=leaves,max_content=max(l['content'] for l in leaves),
                min_content=min(l['content'] for l in leaves),max_modulus_bits=max_depth,elapsed=time.monotonic()-started)
    print(json.dumps({k:v for k,v in result.items() if k!='leaves'}),flush=True)
    return result


def main():

    data=json.loads((OUTPUT/'parameter_ideal.json').read_text());records=[]
    for r in data['records']:
        n=r['N'];other=int(r['bound_other']);v,rem=vp(other,5)
        h.require(rem==1,'no specialization-content prime outside 2,3,5 in retained resultant bound')
        h.require(v==n*n,'retained nonbinary-nonternary bound is exactly 5^(N^2)')
        for p in (2,3,5):
            records.append(tree(r,p))
            (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=h.CHECKS,records=records),indent=2)+'\n')
    print('PASS',h.CHECKS,'exact p-adic content tree checks',flush=True)

if __name__=='__main__':main()
