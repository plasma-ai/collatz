"""Exact evidence for boundary selection and the complete fixed-top fibers.

Default domain k=3,4,5, T=63,255,1023; --quick checks k=3 only.
Reconstructs the full integer kernel by HNF. Checks actual-source planted
root families, both boundaries, reversal, leading pencil points, and every
coefficient/content/cross of the two top lifts. Verifies retained full-metric
dual certificates independently of dual LLL discovery, including all Gram
denominators and both original-prefix signs and multipliers. Arithmetic is
integer/rational (python-flint); logs are diagnostic only. Dependencies are
the repository environment and named committed basis/pencil assets.
Expected runtime: under two minutes on the reference machine, memory <4 GiB.
No finite test establishes a cofinal bound or arbitrary-H1 acquisition.
Run from repository root: uv run --no-sync python <this path>.
"""
import contextlib
import json
import sys
from pathlib import Path
from math import gcd
from flint import fmpz_mat, fmpq, fmpz_poly, fmpq_poly, nmod_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import attack_tests as A
import top_fibers as F
import fiber_dual as D
from tools import evidence_parser


def nonzero_hnf(rows):
    return [list(map(int,r)) for r in fmpz_mat(rows).hnf().tolist() if any(r)]


def complete_kernel(k):
    T,r,c,b,h = A.params(k)
    eps = list(A.M.signs(r))
    matrix = fmpz_mat([[eps[i-j] for j in range(h+1)] for i in range(h,T)])
    H,U = matrix.transpose().hnf(transform=True)
    qrows = [[int(U[i,j]) for j in range(U.ncols())] for i in range(H.nrows())
             if all(H[i,z] == 0 for z in range(H.ncols()))]
    P = A.load_basis(k)
    A.need(nonzero_hnf(qrows) == nonzero_hnf([v[:h+1] for v in P]), 'full saturated contact lattice, exact HNF')
    for v in P:
        A.tail(A.pairs(v,h),fmpz_poly(eps),T,h)
    sortedrows = sorted(P,key=lambda v:sum(x*x for x in v))
    j = 3*k+23
    for p in (3,5):
        A.need(nmod_mat(matrix.tolist(),p).rank() == T-h,'full row rank at clock prime')
        A.need(nmod_mat(P,p).rank() == 4*k+42,'complete basis independent at clock prime')
        A.need(nmod_mat(sortedrows[:j],p).rank() == j,'selected prefix independent at clock prime')
        report = A.family_report([A.pairs(v,h) for v in sortedrows[:j]],fmpz_poly(eps),T,h,p)
        A.need(report['I_top'] == '2' and report['F_degree'] == (14 if k == 3 else 0), 'selected-prefix boundary and common residual')
    # Preserve nested residual facts without calling reduced rows true minima.
    pairs = [A.pairs(v,h) for v in sortedrows]
    common = None
    nested = []
    for m in range(1,len(pairs)):
        for i in range(m):
            d = A.residual(pairs[i],pairs[m],T)
            if d:
                common = d if common is None else common.gcd(d)
        if common:
            primitive = common // gcd(*(int(x) for x in common))
            for p in (3,5):
                A.need(primitive(fmpq(2**(2*k+25),p**(2*k+18))) != 0,'nested selected residual excludes clock')
            if k == 3:
                A.need(abs(int(primitive[primitive.degree()])) == 1,'selected k=3 nested residual is monic up to sign')
            elif m+1 >= 3:
                A.need(primitive.degree() == 0,'selected k=4,5 nested residual is constant from third row')
            nested.append({'size':m+1,'residual':[str(x) for x in primitive]})
        if common and common.degree() == 0 and m+1 >= j:
            break
    (A.HERE/f'nested_{k}.json').write_text(json.dumps(nested,indent=2)+'\n')


def retained_certificates(k):
    T,r,c,b,h = A.params(k)
    P = fmpz_mat(A.load_basis(k))
    C = fmpz_mat([[P[i,h],P[i,2*h]] for i in range(P.nrows())])
    H,U = C.hnf(transform=True)
    UP = U*P
    B = fmpz_mat([[int(x) for x in UP.tolist()[i]] for i in range(H.nrows())
                  if all(H[i,j] == 0 for j in range(2))]).lll()
    G = B*B.transpose()
    inverse = G.inv()
    determinant = int(G.det())
    adj = inverse*determinant
    A.need(all(x.denominator == 1 for row in adj.tolist() for x in row),'integral complete Gram adjugate')
    lifted = json.loads((HERE/'assets'/f'top_fibers_{k}.json').read_text())
    certified = json.loads((HERE/'assets'/f'fiber_dual_{k}.json').read_text())
    A.need(lifted['k'] == certified['k'] == k and certified['T'] == T,
           'retained certificate parameter domain')
    A.need(len(lifted['pairs']) == len(certified['fibers']) == 2,
           'both retained top fibers are covered')
    A.need(all(len(v) == 2*h+1 for v in lifted['pairs']),
           'every complete coefficient coordinate is retained')
    pairs = [A.pairs(v,h) for v in lifted['pairs']]
    for i,(v,pair,cert) in enumerate(zip(lifted['pairs'],pairs,certified['fibers'])):
        A.tail(pair,fmpz_poly(list(A.M.signs(r))),T,h)
        A.need(tuple(A.top(pair)) == [(1,1),(0,2)][i], 'specified retained top')
        A.need(A.content(pair) == 1,'retained full coefficient content')
        z = fmpz_mat([[int(x) for x in cert['dual_integer_coordinates']]])
        y = z*inverse*B
        A.need(y*B.transpose() == z,'retained dual vector pairs integrally with full kernel')
        vcol = fmpz_mat([[int(x)] for x in v])
        pairing = (y*vcol)[0,0]
        delta = pairing-int(pairing.numerator//pairing.denominator)
        delta = min(delta,1-delta)
        squared = (y*y.transpose())[0,0]
        lower = delta**2/squared
        rcol = B*vcol
        real = fmpq(sum(x*x for x in v))-(rcol.transpose()*inverse*rcol)[0,0]
        A.need(lower == fmpq(cert['rounding_lower_squared']), 'retained exact dual lower certificate')
        A.need(real == fmpq(cert['real_lift_squared']), 'retained exact orthogonal real part')
        A.need(lower <= sum(x*x for x in v)-real, 'certificate bounds every lift and this witness')
        if k == 5:
            A.need(real+lower > 2**55 and sum(x*x for x in v) < 2**65,'integer five-bit complete-fiber bracket')
    cross = A.residual(*pairs,T)
    A.need(abs(int(cross[cross.degree()])) == 2,'retained leading cross equals two')
    for p in (3,5):
        w = fmpq(2**(2*k+25),p**(2*k+18))
        A.need(cross(w) != 0,'retained separation at both clocks')
        for sign in (1,-1):
            forms = [A.M.stage_form(tuple(fmpq_poly(z) for z in pair),k,A.grade(pair),True,p,sign) for pair in pairs]
            A.need([f[0] for f in forms] == lifted['margins'][f'{p},{sign}'],'both original-prefix margins after full content')
            A.need(all(f[0] > 0 if p == 3 else f[0] < 0 for f in forms),
                   'positive ternary and negative multiplier-five finite margins')
            A.need(forms[0][1][0]*forms[1][1][1] != forms[1][1][0]*forms[0][1][1],'independent original-bank forms')


def main():
    args = evidence_parser(__doc__).parse_args()
    with (A.HERE/'details.txt').open('w') as log, contextlib.redirect_stdout(log):
        D.toy_checks()
        for k in ((3,) if args.quick else (3,4,5)):
            print('order',k,flush=True)
            complete_kernel(k)
            A.main(k)
            F.main(k)
            D.main(k)
            retained_certificates(k)
    inherited = A.M.C.finish() if hasattr(A.M,'C') else 0
    return max(inherited,A.C.finish())


if __name__ == '__main__':
    raise SystemExit(main())
