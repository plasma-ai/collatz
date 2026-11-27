"""Complete bounded inverse grammar with signed-price pruning."""
import time
from .boundary import D,C0,N0,P

def run(j,emax,omax,cap,seconds,shift):
    N=N0+P*j; exponent=N+shift
    if min(j,emax,omax,shift)<0:raise ValueError('nonnegative input bounds')
    # Shifted root H=2^(N+shift)-4, with unchanged original R.
    p3=[3**i for i in range(omax+2)];p2=[2**i for i in range(emax+omax+2)]
    length_cap=emax+omax
    b_bound=(2**length_cap-1)*3**omax
    constant_bound=3**omax*abs(D-C0)+D*(4*2**length_cap+b_bound)
    # Every inverse coefficient b is bounded by b_bound.  These strict
    # bit-length checks justify positivity and lexicographic price signs,
    # including the optimistic price pruning, without constructing 2^N.
    if N<=constant_bound.bit_length() or exponent<=(b_bound+4).bit_length():
        raise ValueError('symbolic leading-term sign domination not proved')
    v=(pow(2,exponent,p3[-1])-4)%p3[-1]
    start=time.monotonic();nodes=0;best=None;hit=None;complete=True
    # word coefficient H'=(2^length*H-b)/3^o; precision keeps an extra trit.
    stack=[(v,0,0,0,'')]
    while stack:
        v,e,o,b,w=stack.pop();nodes+=1;ell=e+o
        if nodes%8192==0 and (nodes>=cap or time.monotonic()-start>seconds):complete=False;break
        u=p2[ell];d=p3[o]
        if w.endswith('O') and v%3:
            # numerator (R-Q)*D*d; compare coefficient of 2^N, then constant.
            L=d*2**36-u*D*2**shift
            K=d*(D-C0)+D*(4*u+b)
            if best is None or u*best[1]<best[0]*d:best=(u,d,w)
            if L>0 or (L==0 and K>0):
                hit=dict(word=w,E=e,O=o,L=L,K=K,shift=shift);break
        if o==omax or v%3==1:continue
        # Even after every remaining O, a worse leading coefficient cannot pay.
        rem=omax-o
        Lbest=p3[omax]*2**36-p2[ell+rem]*D*2**shift
        if Lbest<0:continue
        mod=p3[omax+1-o]
        if e<emax:stack.append(((2*v-1)%mod,e+1,o,2*b+d,w+'E'))
        if v%3==0:stack.append(((2*v//3)%(mod//3),e,o+1,2*b,w+'O'))
    out=dict(j=j,shift=shift,emax=emax,omax=omax,nodes=nodes,complete=complete,hit=hit,seconds=time.monotonic()-start,
             search_status=('payer_found' if hit is not None else 'exhausted' if complete else 'resource_limit'),
             constant_bound_bits=constant_bound.bit_length(),N=N,
             best=None if best is None else dict(u=best[0],d=best[1],word=best[2]),unexplored_stack=len(stack),
             scope='native inverse words with the stated E/O caps; absorbing residue1 and optimistic remaining-O price pruning; no global source coverage')
    return out
