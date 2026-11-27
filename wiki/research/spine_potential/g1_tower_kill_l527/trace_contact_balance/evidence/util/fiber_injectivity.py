"""Reduced exact binary system for the complete contact kernel and fiber parity."""
import sys,json
from pathlib import Path
from common import *

def run(k):
    T,r,c,b,h=params(k); mod=M.MODULI[r]
    powers=[1]
    for i in range(1,T):powers.append(M.mul(powers[-1],2,mod,r))
    require(M.mul(powers[-1],2,mod,r)==1 and len(set(powers))==T, 'fiber_injectivity: M.mul(powers[-1], 2, mod, r) == 1 and len(set(powers)) == T')
    def tr(x):
        z=0
        for _ in range(r):z^=x;x=M.mul(x,x,mod,r)
        require(z in (0,1), 'fiber_injectivity: z in (0, 1)')
        return z
    # beta=sum q_j alpha^-j, the first r variables; tau then 2b free coordinates.
    masks=[sum(tr(M.mul(1<<v,powers[t],mod,r))<<v for v in range(r)) for t in range(T)]
    free=list(range(b))+list(range(c+1,h+1)); freeindex={j:i+r+1 for i,j in enumerate(free)}
    qr=[(1<<freeindex[j]) if j in freeindex else masks[(c+j)%T]|(1<<r) for j in range(h+1)]
    cons=[1<<v for v in range(r)];parity=0
    for j,row in enumerate(qr):
        parity^=row
        powj=powers[-j%T]
        for v in range(r):
            if (powj>>v)&1:cons[v]^=row
    cons.append(parity)
    n=2**k+1
    fibers=[0]*n
    for j,row in enumerate(qr):fibers[j%n]^=row
    base_rank=M.binary_rank(cons); augmented=M.binary_rank(cons+fibers)
    expected_vars=r+1+2*b
    require(expected_vars-base_rank==4*k+42, 'fiber_injectivity: expected_vars - base_rank == 4 * k + 42')
    if k>=7:require(augmented==expected_vars, 'fiber_injectivity: augmented == expected_vars')
    out={'k':k,'T':T,'contact_dimension':expected_vars-base_rank,'fiber_map_rank':augmented-base_rank,'fiber_map_nullity':expected_vars-augmented,
    'untouched_even_fiber_run':2**(k-1)-b+1,'required_trace_run':r,
    'odd_count_untouched_fibers':2**(k-1)-b}
    print(json.dumps(out),flush=True)
    return out
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [4,5,6,7]):run(k)
