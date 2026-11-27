"""Finite rounded and clean partners with every content and contact retained."""
from common import *
from flint import fmpq_mat
from math import lcm

def babai(basis, target):
    B = fmpq_mat(fmpz_mat(basis))
    n = B.nrows()
    m = B.ncols()
    Bs = []
    mu = {}
    rows = [[fmpq(int(x)) for x in row] for row in basis]

    def dot(a, b):
        return sum((x * y for x, y in zip(a, b)))
    for i in range(n):
        v = rows[i][:]
        for j in range(i):
            mu[i, j] = dot(rows[i], Bs[j]) / dot(Bs[j], Bs[j])
            v = [x - mu[i, j] * y for x, y in zip(v, Bs[j])]
        Bs.append(v)
    t = [fmpq(x) for x in target]
    coeffs = [0] * n
    for i in reversed(range(n)):
        ci = dot(t, Bs[i]) / dot(Bs[i], Bs[i])
        z = int((2 * ci.numerator + ci.denominator) // (2 * ci.denominator))
        coeffs[i] = z
        t = [x - z * y for x, y in zip(t, rows[i])]
    return [sum((coeffs[i] * basis[i][j] for i in range(n))) for j in range(m)]


def run(k):
    T,r,c,b,h=params(k); qbig=T+1; X=fmpq_poly([0,1]); modulus=X**T-1
    eps=M.signs(r); clean=M.signs(r,flip=False)
    G=fmpq_poly(list(eps)); G0=fmpq_poly(list(clean))
    rows=load_basis(k)['P']; seed=rows[0]
    Q=fmpq_poly(seed[:h+1]); Y=Q*G % modulus
    candidate=[int(Y[h-1-j]) for j in range(h)]+[0]
    defect=fmpq_poly(candidate)*G % modulus
    require(any(defect[i] for i in range(h,T)), 'raw reflected partner fails contact')
    rounded=pair_rows([babai([v[:h+1] for v in rows],candidate)],eps,T,h)[0]
    pp=[(fmpq_poly(v[:h+1]),fmpq_poly(v[h+1:])) for v in (seed,rounded)]
    for pair in pp:M.contact(pair,G,T,h)
    require(gcd(*rounded)==1 and gcd(*seed)==1, 'complete rounded-pair contents')
    def psi(v):
        qq=fmpq_poly(v[:h+1]); yy=qq*G%modulus
        require(int(yy[0])%2==0,'boundary coordinate is integral')
        return [int(qq[0]),int(yy[0])//2]
    p0,p1=psi(seed),psi(rounded); det=p0[0]*p1[1]-p1[0]*p0[1]
    require(det=={3:-2,4:-558}[k], 'exact rounded-pair boundary determinant')
    margins={}
    for a,eta in ((3,1),(3,-1),(5,1)):
        w=fmpq(2**(2*k+25),a**(2*k+18))
        require(M.determinant(*pp)(w)!=0, 'rounded pair separates at actual clock')
        forms=[M.stage_form(P,k,M.grade(P),True,a,eta) for P in pp]
        require(forms[0][1][0]*forms[1][1][1]!=forms[1][1][0]*forms[0][1][1],
                'original-bank coefficient independence after complete reduction')
        margins[f'{a},{eta}']=[F[0] for F in forms]
    expected={3:{'3,1':[20,-350],'3,-1':[20,-350],'5,1':[-393,-1683]},
              4:{'3,1':[1403,1407],'3,-1':[1403,1407],'5,1':[-3026,-3020]}}
    require(margins==expected[k], 'complete rounded-partner prefix margins')
    # Full module-coordinate reversal: no determinant is silently divided away.
    grade=c+1; qb=lll(kernel_basis(eps,T,grade))
    require(len(qb)==2, 'finite minimum-grade module basis has two rows')
    base=[(fmpq_poly(v[:grade+1]),fmpq_poly(v[grade+1:]))
          for v in pair_rows(qb,eps,T,grade)]
    cross=M.determinant(*base); constant=cross[T]
    require(cross==constant*X**T and constant!=0, 'minimum-basis cross constant')
    denominator=1
    for v in rows:
        V=fmpq_poly(v[:h+1]),fmpq_poly(v[h+1:])
        coordinates=[]
        for numerator in (M.determinant(V,base[1]),M.determinant(base[0],V)):
            quot,rem=divmod(numerator,cross)
            require(not rem and quot.degree()<b, 'exact complete module coordinates')
            coordinates.append(quot)
        require(all(base[0][t]*coordinates[0]+base[1][t]*coordinates[1]==V[t]
                    for t in (0,1)), 'both module components reconstructed')
        reverse=[fmpq_poly([P[b-1-i] for i in range(b)]) for P in coordinates]
        iv=tuple(base[0][t]*reverse[0]+base[1][t]*reverse[1] for t in (0,1))
        M.contact(iv,G,T,h)
        denominator=lcm(denominator,*(int(x.denominator) for P in iv for x in P))
    require(denominator>1,'canonical module reversal is not integral')
    # Clean exact partner: membership and isometry do not imply separation.
    g=h-1; cleanq=lll(kernel_basis(clean,T,g))
    zs=[v for v in cleanq if sum(v)==0][:6]
    require(len(zs)>=3,'clean sum-zero test inputs')
    zero_crosses=0
    for q in zs:
        Q=fmpq_poly(q); Y=Q*G0%modulus
        P=X*fmpq_poly([Y[g-1-i] for i in range(g)])
        pairQ=pair_rows([q+[0]],clean,T,h)[0]
        pairP=pair_rows([[int(P[i]) for i in range(h+1)]],clean,T,h)[0]
        U=(fmpq_poly(pairQ[:h+1]),fmpq_poly(pairQ[h+1:]))
        V=(fmpq_poly(pairP[:h+1]),fmpq_poly(pairP[h+1:]))
        M.contact(U,G0,T,h); M.contact(V,G0,T,h)
        require(sum(x*x for x in P)==qbig*sum(x*x for x in Q), 'clean partner exact Q isometry')
        YP=P*G0%modulus
        P2=X*fmpq_poly([YP[h-1-i] for i in range(h)])
        require(P2==qbig*X*Q,'clean two-step identity pays the grade shift')
        zero_crosses+=int(M.determinant(U,V)==0)
    if k==4:require(zero_crosses>=3,'clean exact partner has collinear inputs')
    # Removing the dense clean-image defect gives a support defect instead.
    revshift=fmpq_poly([seed[h-1-i] for i in range(h)])+seed[h]*X**(T-1)
    shift=X**((T-c)%T)
    hat=(fmpq_poly(candidate)+2*clean[c]*shift*revshift)%modulus
    Phi=fmpq_poly([1]*T)
    require(G0*hat%modulus==(qbig*revshift-sum(seed[:h+1])*Phi)%modulus,
            'clean-image cancellation is exact including wrapped support')
    support_witness=None
    for idx,v in enumerate(rows):
        Qv=fmpq_poly(v[:h+1]); Yv=Qv*G%modulus
        tv=fmpq_poly([Yv[h-1-i] for i in range(h)])
        rv=fmpq_poly([v[h-1-i] for i in range(h)])+v[h]*X**(T-1)
        hv=(tv+2*clean[c]*shift*rv)%modulus
        require(G0*hv%modulus==(qbig*rv-sum(v[:h+1])*Phi)%modulus,
                'complete-basis clean-image cancellation identity')
        if any(hv[i] for i in range(h+1,T)) and support_witness is None:
            support_witness=idx
    require(support_witness is not None, 'clean-image correction can exceed allowed input support')
    out={'k':k,'T':T,'psi_determinant':det,'margins':margins,
         'seed':seed,'rounded_pair':rounded,'support_witness_index':support_witness,'complete_reversal_denominator':str(denominator),
         'minimum_basis_cross_constant':str(constant),'clean_collinear_tests':zero_crosses}
    (OUTPUT/f'finite_partners_{k}.json').write_text(json.dumps(out))
    print({'T':T,'rounded_pair_norm_logs':[0.5*log2(sum(x*x for x in v)) for v in (seed,rounded)],
           'margins':margins,'module_reversal_denominator_log2':log2(denominator),
           'module_cross_log2':log2(abs(int(constant))), 'clean_collinear_tests':zero_crosses})
