"""Full rational contact generators and their complete integer column-dual lattice.

All coefficient rows and original images are retained. The direct saturated
contact kernel independently checks the integral completion in finite tests.
"""
import json, math, time
from flint import fmpq_poly, fmpz_mat, fmpq_mat, fmpq
from core import S, H, A
def degree(row):
    ds=[row[0].degree(),row[1].degree()+1 if row[1] else -1]
    d=max(ds)
    return d,max(i for i in range(2) if ds[i]==d)

def primitive(row):
    coeff=[x for p in row for x in p]
    den=math.lcm(*(int(x.denominator) for x in coeff))
    cont=math.gcd(*(int(x*den) for x in coeff))
    return tuple(p*(den//cont) if den%cont==0 else p*fmpq(den,cont) for p in row)

def reduce_module(F,N):
    Z=fmpq_poly([0]*N+[1]);rows=[(fmpq_poly([1]),F),(fmpq_poly(),Z)]
    # Weak Popov reduction over Q[z], shifted degree (0,1).
    steps=0
    while True:
        (d0,p0),(d1,p1)=map(degree,rows)
        if p0!=p1:break
        i,j=(0,1) if d0>=d1 else (1,0)
        top,bottom=rows[i][p0],rows[j][p0]
        k=top.degree()-bottom.degree()
        factor=fmpq_poly([0]*k+[top[top.degree()]/bottom[bottom.degree()]])
        rows[i]=primitive(tuple(x-factor*y for x,y in zip(rows[i],rows[j])))
        steps+=1
        S.require(steps<=4*N+20,'row reduction terminates')
    det=rows[0][0]*rows[1][1]-rows[1][0]*rows[0][1]
    S.require(det.degree()==N and all(det[i]==0 for i in range(N)),'complete module determinant')
    return rows,steps

def weighted(row,n):
    coeff=H.rows([row],n)[0]
    weights=[(1<<(n+j))*3**(n-j) for j in range(n+1)]
    weights+=weights[:-1]
    return [x*w for x,w in zip(coeff,weights)]+[3**n*x for x in H.image(row,n)]

def run(source,n,N):
    started=time.monotonic()
    eps=A.SOURCES[source];cs=A.literal_source(eps,N+100)
    F=fmpq_poly(cs[:N]);root=A.fast_residue(4*N+300,eps)
    t=min(j+A.valuation(c,2) for j,c in enumerate(cs) if c and j>=N)
    base,steps=reduce_module(F,N)
    degrees=[degree(x)[0] for x in base]
    generators=[]
    for row,d in zip(base,degrees):
        for j in range(n-d+1):
            z=fmpq_poly([0]*j+[1]);U=tuple(z*p for p in row)
            H.contact(U,F,n,N);generators.append(U)
    actual=H.contacts(F,n,N)
    S.require(len(generators)==len(actual),'full rational contact rank')
    B=fmpz_mat(H.rows(actual,n));G=fmpz_mat(H.rows(generators,n))
    gram=fmpq_mat(B*B.transpose())
    coords=fmpq_mat(G*B.transpose())*gram.inv()
    S.require(coords*fmpq_mat(B)==fmpq_mat(G),'module generators reconstruct in saturated lattice')
    S.require(all(x.denominator==1 for x in coords.entries()),'module span is integral sublattice')
    index=abs(int(coords.det()))
    S.require(index>0,'full rank integer sublattice')
    def price(rows):
        vals=[]
        for row in rows:
            aa,bb=H.image(row,n);g=math.gcd(aa,bb)
            if not g:continue
            aa//=g;bb//=g
            value=(aa*root+bb)%(1<<(4*N+300))
            if not value:continue
            vals.append(A.valuation(value,2)-(abs(aa)+abs(bb)).bit_length())
        return max(vals) if vals else None
    # LLL of this entire explicit sublattice, not an assumed saturation.
    sub=fmpz_mat([weighted(U,n) for U in generators]).lll()
    weights=[(1<<(n+j))*3**(n-j) for j in range(n+1)];weights+=weights[:-1]
    reduced=[]
    for i in range(sub.nrows()):
        co=[int(sub[i,j])//weights[j] for j in range(len(weights))]
        U=H.pair(co,n);H.contact(U,F,n,N);reduced.append(U)
    # Smith invariant factors expose the exact omitted integral completion.
    invariants=fmpz_mat([[int(coords[i,j]) for j in range(coords.ncols())] for i in range(coords.nrows())]).snf()
    diag=[int(invariants[i,i]) for i in range(invariants.nrows())]
    # Complete the coordinate lattice directly, independently of the contact
    # constructor: all columns of G generate an integral sublattice in Q^r;
    # its dual is exactly the allowable rational module-coordinate set.
    completed=complete_rows(G)
    S.require(completed.hnf()==B.hnf(),'independent full integral completion equals contact lattice')
    fullpairs=[H.pair([int(completed[i,j]) for j in range(completed.ncols())],n) for i in range(completed.nrows())]
    delta,u,L,_=H.fiber_setup(fullpairs,n,root)
    nu=A.valuation(delta,2);S.require(nu<=t,'natural binary class nonempty')
    gamma=L+[[2**(t+1-nu)*x for x in u]]
    full_weighted=fmpz_mat([weighted(H.pair(row,n),n) for row in gamma]).lll()
    max2=max(sum(int(full_weighted[i,j])**2 for j in range(full_weighted.ncols())) for i in range(full_weighted.nrows()))
    full_bound=H.floor_log2(fmpq(2**(2*(t+1))*9**n,max2))//2
    row=dict(source=source,n=n,N=N,t=t,module_degrees=degrees,rational_rank=len(generators),
             reduction_steps=steps,index_bits=index.bit_length(),index_v2=A.valuation(index,2),
             index_v3=A.valuation(index,3),smith_bits=[abs(x).bit_length() for x in diag],
             raw_generator_best_margin=price(generators),reduced_sublattice_best_margin=price(reduced),
             complete_coordinate_dual_verified=True,complete_class_theta_bits=full_bound,
             primitive_generator_coeff_bits=[max(abs(int(c)).bit_length() for p in U for c in p) for U in base],
             seconds=round(time.monotonic()-started,3))
    print(json.dumps(row),flush=True)
    return row

def complete_rows(G):
    """Solve Hc^T B=G exactly, for a complete row basis Hc of the column lattice."""
    if not G.nrows():
        return fmpz_mat(0,G.ncols())
    hnf=G.transpose().hnf()
    nonzero=[i for i in range(hnf.nrows()) if any(hnf[i,j] for j in range(hnf.ncols()))]
    hc=fmpz_mat([[int(hnf[i,j]) for j in range(hnf.ncols())] for i in nonzero])
    r=hc.nrows()
    S.require(r==G.nrows() and all(hc[i,j]==0 for i in range(r) for j in range(i)),
              'full upper-triangular column Hermite basis')
    solved=[]
    for i in range(r):
        numerator=fmpz_mat([[G[i,j] for j in range(G.ncols())]])
        for k in range(i):
            if hc[k,i]:numerator-=int(hc[k,i])*solved[k]
        diagonal=int(hc[i,i])
        S.require(diagonal>0,'positive Hermite diagonal')
        S.require(all(numerator[0,j]%diagonal==0 for j in range(G.ncols())),
                  'exact integral triangular module completion')
        solved.append(fmpz_mat([[numerator[0,j]//diagonal for j in range(G.ncols())]]))
    B=fmpz_mat([[row[0,j] for j in range(G.ncols())] for row in solved])
    S.require(hc.transpose()*B==G,'complete integral coordinate reconstruction')
    return B

def module_contacts(F,n,N,verify_direct=True):
    base,_=reduce_module(fmpq_poly(F.coeffs()[:N]),N)
    shifts=[]
    for row in base:
        for j in range(n-degree(row)[0]+1):
            z=fmpq_poly([0]*j+[1]);shifts.append(tuple(z*p for p in row))
    if not shifts:
        if verify_direct:S.require(not H.contacts(F,n,N),'zero rational contact rank')
        return []
    G=fmpz_mat(H.rows(shifts,n));B=complete_rows(G)
    if verify_direct:
        direct=fmpz_mat(H.rows(H.contacts(F,n,N),n))
        S.require(B.hnf()==direct.hnf(),'module completion equals complete contact kernel')
    pairs=[H.pair([int(B[i,j]) for j in range(B.ncols())],n) for i in range(B.nrows())]
    for U in pairs:H.contact(U,F,n,N)
    return pairs
