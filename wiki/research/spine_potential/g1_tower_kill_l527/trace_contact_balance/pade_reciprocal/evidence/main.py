"""Exact evidence for Padé coordinates and full reciprocal contact repairs.

Default: k=3,4,5 (T=63,255,1023); primitive Euclidean area ratios through k=6;
binary reduced systems through k=7. Rebuilds complete integer kernels, verifies
pencil codes and both dual endpoints, checks all retained contact coefficients,
complete contents, norms, two clocks and original-prefix forms for both signs.
Exhausts rational Gram-Schmidt balls in the four-dimensional low-grade lattice
and in the small dual examples. Recomputes signed decomposition on every row
of both full signed bases. Checks the finite bounded cheap-class pools.
--quick omits the k=6 Euclidean calculation only (about two minutes).
No finite panel establishes a cofinal estimate or arbitrary-H1 acquisition.
Run from the repository root: uv run --no-sync python <this path>.
Dependencies: repository tools and python-flint. Outputs are ignored diagnostics.
"""
from pathlib import Path
import contextlib
import json
import runpy
import sys
from math import gcd
from flint import fmpz_mat, fmpz_poly, fmpq_poly, fmpq, nmod_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from common import C, M, ASSETS, OUTPUT, require, load_basis, kernel_basis, pair_rows, norm2
from pencil import hnf, polypair, coords
import pencil, binary_normality, pade_euclid, signed_decomposition, cheap_class_test, log_bounds
from tools import evidence_parser


def check_bases(k):
    T=4**k-1; c=(T-1)//2; b=2*k+21; h=c+b
    eps=M.signs(2*k,True)
    dat=json.loads((ASSETS/f'pencil_{k}.json').read_text())
    minimal=[tuple(fmpz_poly(p) for p in U) for U in dat['minimal_pair']]
    rows=load_basis(k)['P']
    for n,known in ((h,rows),(c+1,[[int(U[0][i]) for i in range(c+2)]+[int(U[1][i]) for i in range(c+1)] for U in minimal])):
        print('full kernel',k,n,flush=True)
        exact=kernel_basis(eps,T,n)
        require(hnf([r[:n+1] for r in known])==hnf(exact), f'k={k}, grade={n}: full saturated kernel')
        require(known==pair_rows([r[:n+1] for r in known],eps,T,n),f'k={k}: every low-product coefficient')
        for r in known:
            q,rr=polypair(r,n)
            product=q*fmpz_poly(list(eps))-rr
            require(q.degree()<=n and rr.degree()<n and all(product[i]==0 for i in range(T)),f'k={k}: full contact')
    n=c+2
    low=pair_rows(kernel_basis(eps,T,n),eps,T,n)
    top=hnf([[r[n],r[2*n]] for r in low])
    require(abs(int(fmpz_mat(top).det()))==2 and all((x-y)%2==0 for x,y in top),f'k={k}: top parity lattice')
    diagonal=fmpz_mat([[eps[c+i-j] for j in range(c+1)] for i in range(c+1)])
    rect=fmpz_mat([[eps[i-j] for j in range(c+2)] for i in range(c+1,T)])
    print('minor content HNF',k,flush=True)
    image=hnf(rect.transpose().tolist())
    g=abs(int(fmpz_mat(image).det()))
    require(abs(int(diagonal.det()))==g*abs(int(dat['delta'])),f'k={k}: complete minor content in Laplace formula')
    return minimal


def witnesses(k):
    T=4**k-1; c=(T-1)//2; b=2*k+21; h=c+b
    dat=json.loads((ASSETS/f'pencil_{k}.json').read_text())
    V=[tuple(fmpz_poly(p) for p in U) for U in dat['minimal_pair']]
    d=int(dat['d']); m0,m1,n0,n1=map(int,dat['pencil'])
    ri=pow((m0*n1-m1*n0)%d,-1,d)
    matrix=[[ri*(m1*n1-m0*n0),ri*(m0*m0-m1*m1)], [ri*(n1*n1-n0*n0),ri*(m0*n0-m1*n1)]]
    def co(U):
        z=coords(U,*V,T,b)
        require(all(x%2==0 for x in z),'half-cross coordinates are integral')
        return [x//2 for x in z]
    def image(z):
        return [sum(matrix[j][l]*z[l*b+b-1-i] for l in range(2))%d for j in range(2) for i in range(b)]
    def pair(data): return tuple(fmpz_poly(list(map(int,p))) for p in data)
    seed=polypair(load_basis(k)['P'][0],h)
    pj=json.loads((ASSETS/f'projective_{k}.json').read_text())
    W=pair(pj['best']['output']); scalar=int(pj['best']['scalar']); lift=int(pj['best']['same_class_lift_content'])
    z=image(co(seed)); u=co(W)
    require(gcd(d,*co(seed))==1 and gcd(scalar,d)==1,'primitive projective class and unit scalar')
    require(all((x-scalar*y)%d==0 for x,y in zip(u,z)), 'projective reciprocal relation')
    require(gcd(*(int(x) for p in W for x in p.coeffs()))==1,'complete output primitivity')
    require((lift*scalar)%d==1 and all((lift*x-y)%d==0 for x,y in zip(u,z)), 'actual same-class content lift')
    require(str(norm2(W))==pj['best']['norm2'] and str(norm2(seed))==pj['seed_norm2'],'projective full norms')
    require(gcd(*(lift*int(x) for p in W for x in p.coeffs()))==lift,'large lift COMPLETE content')
    signed=json.loads((ASSETS/f'signed_{k}.json').read_text())
    signedpair=[pair(x) for x in signed['best']['pair']]
    require(all((x-y)%d==0 for x,y in zip(image(co(signedpair[0])),co(signedpair[1]))),'fixed reciprocal congruence')
    require([str(norm2(P)) for P in signedpair]==signed['best']['norm2s'],'signed full norms')
    require([str(gcd(*(int(x) for p in P for x in p.coeffs()))) for P in signedpair]==['1','1'],'signed complete contents')
    for name,Ps,record in (('projective',(seed,W),pj),('signed',signedpair,signed)):
        for U in Ps:
            product=U[0]*fmpz_poly(list(M.signs(2*k,True)))-U[1]
            require(U[0].degree()<=h and U[1].degree()<h and all(product[i]==0 for i in range(T)),name+' all contact coefficients')
        Pq=[tuple(fmpq_poly(p) for p in U) for U in Ps]
        cross=M.determinant(*Pq)
        for a in (3,5):
            w=fmpq(2**(2*k+25),a**(2*k+18))
            require(bool(cross(w)),name+' nonzero evaluated cross')
            for sign in (1,-1):
                forms=[M.stage_form(P,k,M.grade(P),True,a,sign) for P in Pq]
                require(forms[0][1][0]*forms[1][1][1]!=forms[1][1][0]*forms[0][1][1],name+' original-bank independence')
                require([v[0] for v in forms]==record['margins'][f'{a},{sign}'],name+' full prefix margins')


def binary_counterexample():
    r=8;T=255;c=127;clean=M.signs(r,False)
    eps=[clean[7*i%T] for i in range(T)];eps[c]*=-1
    u=[(1-e)//2 for e in eps]
    B=[[u[c+i-j] for j in range(c+1)]+[-1] for i in range(c+1)]+[[1]*(c+1)+[-2]]
    require(nmod_mat(B,2).rank()==126,'full binary border rank 126 of129')
    d=int(fmpz_mat([[eps[c+i-j] for j in range(c+1)] for i in range(c+1)]).det())
    require(d!=0 and (abs(d)&-abs(d))==2**131,'binary failure does not imply rational singularity')
    require(abs(d)==2**c*abs(int(fmpz_mat(B).det())),'binary bordered determinant identity')
    data=binary_normality.study(4,7)
    require(data['rank']==6 and {v['beta'] for v in data['kernel']}=={14,83,161},'explicit finite-field binary kernel')


def run_module(name):
    runpy.run_path(str(HERE/'util'/f'{name}.py'),run_name='__main__')


def main():
    args=evidence_parser(__doc__).parse_args()
    # Diagnostics go only to output. Checks use Checker, including under -O.
    with (OUTPUT/'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        for k in (3,4,5):
            check_bases(k)
            pencil.main(k)
            fresh=json.loads((OUTPUT/f'pencil_{k}.json').read_text())
            held=json.loads((ASSETS/f'pencil_{k}.json').read_text())
            for clock in fresh['clocks']:
                g=gcd(int(clock['residue']),int(clock['modulus']))
                clock['residue_gcd']=str(g)
                clock['reduced_denominator']=str(int(clock['modulus'])//g)
                if clock.get('chart')=='m/n':
                    m0,m1,n0,n1=map(int,fresh['pencil'])
                    d=int(fresh['d']); a=clock['a']
                    A=2**(2*k+25); B=a**(2*k+18)
                    clock['gcd_m']=gcd(B*m0+A*m1,d)
                    clock['gcd_n']=gcd(B*n0+A*n1,d)
            require(fresh==held,f'k={k}: recomputed exact pencil asset')
            witnesses(k)
            signed_decomposition.main(k)
            new=json.loads((OUTPUT/f'decomposition_{k}.json').read_text())
            old=json.loads((ASSETS/f'decomposition_{k}.json').read_text())
            for key in ('D2_bound','low_grade_svp','full_signed_basis_checks','coefficient_wedge_gcd','desymmetrization_contents'):
                require(new[key]==old[key],f'k={k}: {key} recomputed')
            log_bounds.check(k)
            cheap_class_test.main(k)
            heldpool=json.loads((ASSETS/f'cheap_classes_{k}.json').read_text())
            newpool=json.loads((OUTPUT/f'cheap_classes_{k}.json').read_text())
            require(newpool==heldpool,f'k={k}: exact bounded pool reproduction')
        for name in ('full_code','dual_code','content_strata','reciprocal_partner','binary_normality','decimation'):
            run_module(name)
        require(json.loads((OUTPUT/'reciprocal_partner.json').read_text())==json.loads((ASSETS/'reciprocal_partner.json').read_text()),'centred partner full reproduction')
        binary_counterexample()
        for k in ((3,4,5) if args.quick else (3,4,5,6)):
            pade_euclid.main(k)
            new=json.loads((OUTPUT/f'pade_euclid_{k}.json').read_text())
            old=json.loads((ASSETS/f'pade_euclid_{k}.json').read_text())
            for key in ('delta','area2','q_area2'):
                require(new[key]==old[key],f'k={k}: primitive Euclidean {key}')
    inherited=M.CHECKER.finish()
    return max(C.finish(), inherited)

if __name__=='__main__':
    sys.exit(main())
