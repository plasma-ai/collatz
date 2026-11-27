"""Complete tail-divisibility contact lattices, then direct positive images.

No source seed is an input to construction, restriction, or selection.
All operations use complete integer bases; no coefficient norm is charged
to the final affine-image consumer. Only a finite image candidate set is
selected, so failures of selection are not upper bounds.
"""
from image_context import *
from flint import fmpz_mat, fmpq

def rows(mat):
    return [[int(mat[i,j]) for j in range(mat.ncols())] for i in range(mat.nrows())]

def norm(v):
    return sum(x*x for x in v)

def gauss_lift(images,lifts):
    u,v = images; a,b = lifts
    if norm(u)>norm(v):
        u,v,a,b = v,u,b,a
    while True:
        d = norm(u); dot = sum(x*y for x,y in zip(u,v))
        k = (2*dot+d)//(2*d)
        v = [y-k*x for x,y in zip(u,v)]
        b = [y-k*x for x,y in zip(a,b)]
        if norm(v)>=norm(u):
            return [u,v],[a,b]
        u,v,a,b = v,u,b,a

def original_image(U,n,m):
    vals=[m**n * p(fmpq(2,m)) for p in U]
    check(all(v.denominator==1 for v in vals),'all odd denominators cleared')
    return tuple(int(v) for v in vals)

def prepare(cs,n,N,m=3):
    F = fmpq_poly(cs)
    pairs = H.contacts(F,n,N)
    B = fmpz_mat(H.rows(pairs,n))
    E = fmpz_mat([list(original_image(U,n,m)) for U in pairs])
    nz = [(k,valuation(c)) for k,c in enumerate(cs) if c]
    def kap(u):
        return next(k+v for k,v in nz if k>=u)
    alpha = [j+kap(N-j) for j in range(n+1)]
    return B,E,alpha

def impose(Z,B,alpha,t,n):
    r = B.nrows()
    for j in range(n+1):
        s = max(0,t-alpha[j])
        if not s:
            continue
        m = 1 << s
        col = fmpz_mat([[B[i,j]] for i in range(r)])
        v = Z*col
        vv = fmpz_mat([[int(v[i,0])%m] for i in range(r)])
        if not any(vv[i,0] for i in range(r)):
            continue
        hh,uu = vv.hnf(transform=True)
        check(uu*vv == hh, 'unimodular congruence reduction')
        check(abs(int(uu.det()))==1, 'unimodular transform determinant')
        nonzero = [i for i in range(r) if hh[i,0]]
        check(len(nonzero)==1, 'one congruence pivot')
        k = nonzero[0]
        factor = m//math.gcd(m,int(hh[k,0]))
        for l in range(r):
            uu[k,l] *= factor
        Z = (uu*Z).hnf()
    return Z

def select(B,E,Z,alpha,n,N,t,cs,m=3):
    image = Z*E
    hh,uu = image.hnf(transform=True)
    check(uu*image == hh and abs(int(uu.det()))==1, 'complete integer image projection')
    ix = [i for i in range(hh.nrows()) if hh[i,0] or hh[i,1]]
    check(len(ix)<=2, 'rank at most two')
    im = [[int(hh[i,j]) for j in range(2)] for i in ix]
    lifts = rows(uu*Z)
    lifts = [lifts[i] for i in ix]
    if len(im)==2:
        im,lifts = gauss_lift(im,lifts)
        combs = [(i,j) for i in range(-5,6) for j in range(-5,6) if math.gcd(i,j)==1]
    elif len(im)==1:
        combs = [(1,)]
    else:
        return None, 0
    best = None
    for cc in combs:
        A0,B0 = [sum(c*im[i][j] for i,c in enumerate(cc)) for j in range(2)]
        if A0*B0<0 or not A0+B0:
            continue
        if A0+B0<0:
            A0,B0,cc = -A0,-B0,tuple(-c for c in cc)
        g = math.gcd(A0,B0)
        a,b = A0//g,B0//g
        guaranteed = t-valuation(g)-(a+b).bit_length()
        if best is not None and guaranteed <= best['guaranteed']:
            continue
        coords = [sum(c*lifts[i][j] for i,c in enumerate(cc)) for j in range(B.nrows())]
        co = rows(fmpz_mat([coords])*B)[0]
        U = H.pair(co,n)
        H.contact(U,fmpq_poly(cs),n,N)
        check(original_image(U,n,m) == (A0,B0), 'exact original image lift')
        true_T = min(alpha[j]+valuation(co[j]) for j in range(n+1) if co[j])
        check(true_T>=t,'every tail divisibility restriction paid')
        best = dict(guaranteed=guaranteed,t=t,true_T=true_T,a=a,b=b,g=g,
                    primitive_T=t-valuation(g),coefficients=co,
                    height_bits=(a+b).bit_length(),content_v2=valuation(g))
    return best, len(im)

def run(name,cs,n,N,m=3):
    start = time.monotonic()
    B,E,alpha = prepare(cs,n,N,m)
    r = B.nrows(); Z = fmpz_mat([[int(i==j) for j in range(r)] for i in range(r)])
    active = [alpha[j] for j in range(n+1) if any(B[i,j] for i in range(r))]
    if not active:
        return dict(name=name,n=n,N=N,rank=0,best=None)
    lo,hi = min(active),max(active)
    ts = sorted(set([lo,hi]+list(range(lo,hi+1,max(1,(hi-lo)//10)))))
    best = None; table = []
    mod=1<<BITS; w=2*pow(m,-1,mod)%mod; power=1; x=0
    check(len(cs)>BITS,'all unseen source orders exceed test precision')
    for c in cs:
        x=(x-c*power)%mod; power=power*w%mod
    for t in ts:
        Z = impose(Z,B,alpha,t,n)
        b,rank_image = select(B,E,Z,alpha,n,N,t,cs,m)
        if b:
            val = valuation((b['a']*x+b['b'])%(1<<BITS))
            check(val<BITS and val>=b['primitive_T'], 'independent seed confirms original nonroot value')
            b['value_v2']=val
            if best is None or b['guaranteed']>best['guaranteed']:
                best=b
        table.append(dict(t=t,rank_image=rank_image,guaranteed=b['guaranteed'] if b else None))
    # Beyond the maximum active alpha, K_(t+1)=2 K_t: checked exactly at this cut.
    Znext = impose(Z,B,alpha,hi+1,n)
    check(Znext.hnf() == (2*Z).hnf(), 'stable high-tail scaling of the entire lattice')
    summary = dict(name=name,n=n,N=N,rank=r,lo=lo,hi=hi,
                   best=None if best is None else {k:best[k] for k in ('guaranteed','t','primitive_T','true_T','content_v2','height_bits','value_v2')},
                   seconds=time.monotonic()-start,table=table)
    print(json.dumps(summary),flush=True)
    return summary,best
