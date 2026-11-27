"""Full-refund conductor ascent and exact continuous contact quotients.

All examples are finite and keep their specified original fixed.  A
coefficient-generated extra conductor is recorded, not charged to contact.
"""
from common import OUT, require
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import importlib.util
import json
from flint import fmpz_mat, fmpq_mat

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('pq', HERE/'quotients.py')
pq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pq)


def work(label, p, q, chart, ys, word, n, k, ell):
    R = n-1
    a, b, h = chart
    ho = h//(h & -h)
    original = (h*ys[0]-b)//a
    require(a*original+b == h*ys[0], 'conductor: a * original + b == h * ys[0]')
    if ell:
        groups, mat = pq.local.grouped(word,n,k,ell)
    else:
        groups = [[j] for j in range(n)]
        mat = [[word[j+i] for i in range(k)] for j in range(n)]
    t = len(groups)
    slope = [a*sum(p**j*q**(R-j) for j in g) for g in groups]
    weights = [sum(ys[j] for j in g) for g in groups]
    ww = [F(ho*w,q**k) for w in weights]
    hh = [[row[i] for row in mat] for i in range(k)]
    require(fmpz_mat(hh).rank() == k, 'conductor: fmpz_mat(hh).rank() == k')
    fixed = hh + [slope,weights]
    require(fmpz_mat(fixed).rank() == k+2, 'conductor: fmpz_mat(fixed).rank() == k + 2')
    pairs = []
    for supp in combinations(range(t),k+2):
        square = [[row[j] for j in supp] for row in fixed]
        if not fmpz_mat(square).det():
            continue
        inv = fmpq_mat(square).inv()
        coeff = [[F(0),F(0)] for _ in range(t)]
        for i,j in enumerate(supp):
            coeff[j] = [pq.ff(inv[i,k]),pq.ff(inv[i,k+1])*F(q**k,ho)]
        pairs.append(coeff)

    def lp(u,v):
        candidates = []
        for pair in pairs:
            coeff = [x*u+y*v for x,y in pair]
            candidates.append((sum(abs(x)*w for x,w in zip(coeff,ww)),coeff))
        return min(candidates)

    # A separate LP eliminates the original slope rather than discretizing it.
    variable = hh+[weights]
    radial = []
    for supp in combinations(range(t),k+1):
        square = [[row[j] for j in supp] for row in variable]
        if not fmpz_mat(square).det():
            continue
        inv = fmpq_mat(square).inv()
        coeff = [F(0)]*t
        for i,j in enumerate(supp):
            coeff[j] = pq.ff(inv[i,k])*F(q**k,ho)
        radial.append((sum(abs(x)*w for x,w in zip(coeff,ww)),coeff))
    continuous, center = min(radial)
    xstar = pq.dot(center,slope)
    correction, corr = lp(1,0)
    require(lp(xstar,1)[0] == continuous, 'conductor: lp(xstar, 1)[0] == continuous')
    require(continuous >= 1, 'conductor: continuous >= 1')
    has_zero = any(not any(row) for row in mat)
    require((continuous == 1) == has_zero, 'conductor: (continuous == 1) == has_zero')
    K = (R+k)*(q.bit_length()-1)+(h & -h).bit_length()-1
    scales = sorted({0,1,2,4,8,16,32,64,max(0,correction.numerator.bit_length()-correction.denominator.bit_length()+8)})
    examples=[]
    for extra in scales:
        v=2**extra
        aim=xstar*v
        u=2*(aim.numerator//(2*aim.denominator))+1
        require(u%2 and abs(F(u,v)-xstar)<=F(1,v), 'conductor: u % 2 and abs(F(u, v) - xstar) <= F(1, v)')
        price,coeff=lp(u,v)
        scaled=price/v
        require(continuous<=scaled<=continuous+correction/v, 'conductor: continuous <= scaled <= continuous + correction / v')
        row=[F(0)]*n
        for x,g in zip(coeff,groups):
            for j in g:
                row[j]=x
        D=lcm(*(x.denominator for x in row))
        integer=[int(x*D) for x in row]
        paid=pq.local.core.full_pair(ys,word,integer,p,q,chart,k)
        require(gcd(*integer)==1, 'conductor: gcd(*integer) == 1')
        require(paid['full_gcd']==D, "conductor: paid['full_gcd'] == D")
        require(paid['primitive_pair']==[u,2**(K+extra)-original*u], "conductor: paid['primitive_pair'] == [u, 2 ** (K + extra) - original * u]")
        require(paid['primitive_value']==2**(K+extra), "conductor: paid['primitive_value'] == 2 ** (K + extra)")
        require(paid['actual_v2']==K+extra, "conductor: paid['actual_v2'] == K + extra")
        require(F(h*q**R*paid['price'],D*2**(K+extra))==scaled, "conductor: F(h * q ** R * paid['price'], D * 2 ** (K + extra)) == scaled")
        examples.append(dict(extra=extra,u=u,v=v,price=str(scaled),
            error=str(scaled-continuous),error_bound=str(correction/v),
            rational_row=list(map(str,row)),full_price=paid))
    output=dict(label=label,p=p,q=q,chart=chart,y0=ys[0],original=original,
        n=n,k=k,ell=ell,K=K,groups=groups,LP_bases=len(pairs),
        radial_bases=len(radial),continuous=str(continuous),
        center_coefficients=list(map(str,center)),center_slope=str(xstar),
        correction_cost=str(correction),correction_coefficients=list(map(str,corr)),
        zero_type=has_zero,examples=examples)
    print(label,p,q,ell,'continuous',float(continuous),'correction',float(correction),
          'last extra',scales[-1],'error',float(F(examples[-1]['error'])),flush=True)
    return output


def main():
    out=[]
    ys,w=pq.prefix(9,8,891711488,18)
    for ell in (4,5,0):
        out.append(work('native_fixed18',9,8,(1,5,2),ys,w,13,6,ell))
    ys2,w2=pq.prefix(3,2,1,18)
    for ell in (4,5,0):
        out.append(work('infinite_q2_control18',3,2,(1,0,1),ys2,w2,13,6,ell))
    # The same finite word is realized once in each remaining native chart.
    # This is an explicitly changing-source calibration, not an infinite path.
    for p,q,chart in pq.local.core.NATIVE[1:]:
        y=pq.local.core.realized(p,q,w,chart)
        out.append(work('native_finite_lift18',p,q,chart,y,w,13,6,5))
    (OUT / 'conductor.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
