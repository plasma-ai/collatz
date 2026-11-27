"""Repair the native Hermite pair in its original coefficient metric."""
import json
import sys
from pathlib import Path
from math import gcd, log2
from flint import fmpz_poly
import native_contact as nc

HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(exist_ok=True)
sys.path.insert(0,str(nc.SOURCE_UTIL))
from guarded_pair_lattice import gauss,guarded


def run(row):
    polys=[list(map(int,r['polynomial'])) for r in row['outputs']]
    d=max(map(len,polys))-1
    polys=[r+[0]*(d+1-len(r)) for r in polys]
    left,right,steps=gauss([1,0],[0,1],polys)
    candidates=[]
    all_raw=[]
    coords=[(1,0),(0,1),tuple(left),tuple(right)]
    coords += [(u*left[0]+v*right[0],u*left[1]+v*right[1])
               for u in range(-4,5) for v in range(-4,5) if gcd(u,v)==1]
    for a,b in coords:
            raw=[a*x+b*y for x,y in zip(*polys)];content=gcd(*raw)
            pp=[x//content for x in raw]
            while pp and not pp[-1]:pp.pop()
            if len(pp)<=1:continue
            if pp[-1]<0:pp=[-x for x in pp]
            guard,roots=guarded(pp)
            all_raw.append((pp,content,a,b,guard))
    prec=max(sum(map(abs,pp)).bit_length() for pp,_,_,_,_ in all_raw)+256
    xi,terms=nc.p.fast_source('thue',prec)
    for pp,content,a,b,guard in all_raw:
        ev=int(fmpz_poly(pp)(xi)%(1<<prec))
        nc.check(bool(ev),'reduced actual valuation decided')
        V=nc.valuation(ev,2);norm=sum(map(abs,pp));deg=len(pp)-1
        v7=fmpz_poly(pp)(7)
        nc.check(not v7 or 2**nc.valuation(int(v7),2)<=norm*7**deg,
                 'one-integer source-seven ceiling')
        candidates.append(dict(polynomial=list(map(str,pp)),degree=deg,V=V,
                               norm_bits=norm.bit_length(),gain=(V-log2(norm))/deg,
                               content=str(content),coordinates=[str(a),str(b)],guard=guard))
    best=max((r for r in candidates if r['guard']),key=lambda r:r['gain'],default=None)
    basis=candidates[2:4]
    nc.check(fmpz_poly(list(map(int,basis[0]['polynomial']))).resultant(
             fmpz_poly(list(map(int,basis[1]['polynomial']))))!=0,
             'reduced pair remains coprime')
    result=dict(start=row['start'],n=row['n'],degree=row['degree'],steps=steps,
                candidates=len(candidates),source_precision=prec,best=best,
                paired_gain=min(r['gain'] for r in basis),
                reduced_pair=[{k:v for k,v in r.items()
                               if k not in ('polynomial','content','coordinates')} for r in basis])
    print(json.dumps({**{k:v for k,v in result.items() if k!='best'},
                     'best':({k:v for k,v in best.items()
                             if k not in ('polynomial','content','coordinates')}
                             if best else None)}),flush=True)
    return result


if __name__=='__main__':
    source=json.loads((HERE/'nonlinear_contact.json').read_text())
    rows=[]
    for row in source['rows']:
        rows.append(run(row))
        (HERE/'reduced_nonlinear.json').write_text(json.dumps(
            dict(checks=nc.CHECKS,rows=rows),indent=2)+'\n')
    print('PASS',nc.CHECKS,flush=True)
