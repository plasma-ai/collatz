"""Exact tests of one-reset-per-row collapse and its two-column-block repair."""
from math import gcd, log2
from pathlib import Path
import json
from flint import fmpz_mat
import current_value as R

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)

def source_polys(cs):
    a=[]; b=[]; av=0; bv=0
    for k,c in enumerate(cs):
        av=3*av+(1 if k==0 else 0)
        bv=3*bv+(1<<k)*c
        a.append(av); b.append(bv)
    return a,b

def primitive(a,b):
    g=gcd(a,b)
    if not g: return 0,0,0
    a//=g; b//=g
    if a<0 or (a==0 and b<0): a=-a;b=-b
    return a,b,g

def grid(I,J,aa,bb,ww,rho,bits):
    H0=fmpz_mat([[bb[i+j] for j in J] for i in I])
    H1=fmpz_mat([[aa[i+j]+bb[i+j] for j in J] for i in I])
    b=int(H0.det()); a=int(H1.det())-b
    A,B,g=primitive(a,b)
    if not g: return dict(I=I,J=J,zero=True)
    mu,initial=R.assignment([[ww[i+j] for j in J] for i in I])
    raw_clock=sum(I)+sum(J)+len(I)
    prec=raw_clock+mu-R.v2(g)
    val=(A*rho+B)%(1<<bits)
    actual=R.v2(val) if val else bits
    R.need(actual>=prec,'general-grid primitive clock paid')
    if initial: R.need(actual==prec,'general-grid valuation unit certificate')
    return dict(I=I,J=J,zero=False,a=str(A),b=str(B),clock=raw_clock,
                assignment=mu,binary_content=R.v2(g),precision=prec,
                exact_valuation=actual,valuation_capped=(not val),
                gain=actual-log2(abs(A)+abs(B)),
                conservative_gain=prec-log2(abs(A)+abs(B)),
                positive_integer_root=(abs(A)==1 and A*B<0))

def main():
    rows=[]; pure=[]
    for name,blocks in {
        'ramp':[(1,i+2) for i in range(180)],
        'binary_ramp':[(1,i+2+i.bit_count()) for i in range(180)],
        'mixed_ramp':[(1+i%3,i+2) for i in range(180)]}.items():
        N=1024; bits=4096
        cs=R.schedule(blocks,N); ww=R.weights(blocks,N); rho=R.source_residue(blocks,bits)
        aa,bb=source_polys(cs)
        resets=[]; O=0
        for r,d in blocks:
            resets.append(O); O+=d
        for n in [4,6,8]:
            for base in [10,15,20]:
                I=[resets[base+i]-i for i in range(n)]; J=list(range(n))
                out=grid(I,J,aa,bb,ww,rho,bits)
                expected=primitive(aa[I[0]],bb[I[0]])[:2]
                R.need(not out['zero'],'one-reset triangular grid is nonzero')
                R.need((int(out['a']),int(out['b']))==expected,'all later reset factors disappear from primitive polynomial')
                pure.append(dict(family=name,n=n,base=base,**out))
                # A held earlier geometric run is unchanged as long as n fits it.
                I=[resets[8]]+I[1:]
                out=grid(I,J,aa,bb,ww,rho,bits)
                R.need(not out['zero'],'fixed-prefix one-reset grid is nonzero')
                R.need((int(out['a']),int(out['b']))==primitive(aa[I[0]],bb[I[0]])[:2],
                       'increasing matrix order leaves the original constant prefix polynomial')
                pure.append(dict(family=name,n=n,base=base,earlier_run=True,**out))
                # Ordinal zero has early resets in this width. It is NOT a geometric row.
                # Keep its changed polynomial as an honest complete-prefix repair.
                out=grid([0]+I[1:],J,aa,bb,ww,rho,bits)
                rows.append(dict(family=name,n=n,base=base,pinned=True,L=None,**out))
                # Two separated contiguous column groups force additional reset crossings.
                m=n//2; depth=blocks[base][1]
                for L in sorted({depth//2,depth,depth+n,2*depth,3*depth}):
                    if L<m: continue
                    J=list(range(m))+list(range(L,L+m))
                    for pin in [False,True]:
                        II=[resets[base+i]-i for i in range(n)]
                        if pin: II[0]=0
                        out=grid(II,J,aa,bb,ww,rho,bits)
                        rows.append(dict(family=name,n=n,base=base,pinned=pin,L=L,**out))
    data=dict(checks=R.checks,one_reset=pure,two_block=rows)
    for row in rows:
        if not row['zero']:
            R.need(not row['valuation_capped'],'repaired grid valuation is exact')
            R.need(abs(int(row['a']))+abs(int(row['b']))>1<<row['exact_valuation'],
                   'tested repaired-grid price fails by an exact integer comparison')
    data['checks']=R.checks
    (HERE/'reset_grids.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(dict(checks=R.checks,one_reset=len(pure),two_block=len(rows),
                          repaired_nonzero=sum(not r['zero'] for r in rows))))
    for name in ['ramp','binary_ramp','mixed_ramp']:
        for pin in [False,True]:
            candidates=[r for r in rows if r['family']==name and r['pinned']==pin and not r['zero']]
            best=max(candidates,key=lambda r:r['gain']) if candidates else None
            print(json.dumps(dict(family=name,pinned=pin,nonzero=len(candidates),best=best)))

if __name__=='__main__':main()
