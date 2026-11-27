"""Independent complete recurrence for small constant fibers."""
from functools import lru_cache
from .family import need
from .late import affine

def fiber(C,r,cap=300000):
    count=0
    @lru_cache(None)
    def go(C,r):
        nonlocal count
        count+=1
        if count>cap:raise RuntimeError('fiber state cap')
        if r==0:return ((0,''),) if C==0 else ()
        if C==0:return ((r,'O'*r),)
        if C<0:return ()
        v=(C&-C).bit_length()-1
        if v:
            if v>=r:return ()
            return tuple((a+v,'O'*v+w) for a,w in go(C>>v,r-v))
        if not (1<<r)-1<=C<=3**(r-1):return ()
        out={}
        if C>=1<<(r-1):
            for a,w in go(C-(1<<(r-1)),r-1):out[a]=w+'E'
        if C%3==0:
            for a,w in go(C//3,r-1):
                need(a+1 not in out,'constant-fiber uniqueness')
                out[a+1]=w+'O'
        return tuple(sorted(out.items()))
    opts=dict(go(C,r))
    for a,w in opts.items():need(affine(w)==(a,C),'independent affine fiber replay')
    return opts,count
