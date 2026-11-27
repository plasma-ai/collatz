"""Reproduce the quotient calculations and check exact primal-dual certificates.

Pass --certificates to verify the already generated records without repeating
the complete finite integer-image searches.  Cached success logs are not used.
"""
from common import OUT, require
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import importlib.util
import json
import sys
from flint import fmpz_mat,fmpq_mat

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import quotients as pq
import conductor as pc
import native_lift as pn
import repetition as pr


def radial_dual(rec):
    p,q,chart=rec['p'],rec['q'],rec['chart']
    if p==3:
        ys,word=pq.prefix(3,2,1,18)
    else:
        ys,word=pq.prefix(9,8,891711488,18)
        if p!=9:
            ys=pq.local.core.realized(p,q,word,chart)
    require(ys[0]==rec['y0'], "certificates: ys[0] == rec['y0']")
    n,k,ell=rec['n'],rec['k'],rec['ell']
    if ell:
        groups,mat=pq.local.grouped(word,n,k,ell)
    else:
        groups=[[j] for j in range(n)]
        mat=[[word[j+i] for i in range(k)] for j in range(n)]
    h=chart[2];ho=h//(h&-h)
    raw=[sum(ys[j] for j in g) for g in groups]
    ww=[F(ho*w,q**k) for w in raw]
    center=list(map(F,rec['center_coefficients']))
    require(all(sum(x*row[i] for x,row in zip(center,mat))==0 for i in range(k)), 'certificates: all((sum((x * row[i] for x, row in zip(center, mat))) == 0 for i in range(k)))')
    require(pq.dot(center,ww)==1, 'certificates: pq.dot(center, ww) == 1')
    radius=F(rec['continuous'])
    require(sum(abs(x)*w for x,w in zip(center,ww))==radius, 'certificates: sum((abs(x) * w for x, w in zip(center, ww))) == radius')
    nonzero=[j for j,x in enumerate(center) if x]
    other=[j for j,x in enumerate(center) if not x]
    dual=None
    for extra in combinations(other,k+1-len(nonzero)):
        supp=nonzero+list(extra)
        square=[[mat[j][i] for j in supp] for i in range(k)]+[[raw[j] for j in supp]]
        if not fmpz_mat(square).det():
            continue
        inverse=fmpq_mat(square).transpose().inv()
        for signs in product((-1,1),repeat=len(extra)):
            values=[(1 if center[j]>0 else -1)*ww[j] for j in nonzero]
            values += [s*ww[j] for s,j in zip(signs,extra)]
            z=[sum(pq.ff(inverse[i,j])*values[j] for j in range(k+1)) for i in range(k+1)]
            if all(abs(sum(z[i]*mat[j][i] for i in range(k))+z[-1]*raw[j])<=ww[j] for j in range(len(groups))):
                require(z[-1]*F(q**k,ho)==radius, 'certificates: z[-1] * F(q ** k, ho) == radius')
                dual=z
                break
        if dual is not None:
            break
    require(dual is not None, 'certificates: dual is not None')
    # Independently exhibit the two collinear convex combinations.
    pos=[max(x,0)*w for x,w in zip(center,raw)]
    neg=[max(-x,0)*w for x,w in zip(center,raw)]
    P,M=sum(pos),sum(neg)
    require(P>M>0, 'certificates: P > M > 0')
    plus=[sum(pos[j]*F(mat[j][i],raw[j]) for j in range(len(groups)))/P for i in range(k)]
    minus=[sum(neg[j]*F(mat[j][i],raw[j]) for j in range(len(groups)))/M for i in range(k)]
    T=P/M
    require(all(y==T*x for x,y in zip(plus,minus)), 'certificates: all((y == T * x for x, y in zip(plus, minus)))')
    require(radius==(T+1)/(T-1), 'certificates: radius == (T + 1) / (T - 1)')
    return dict(p=p,q=q,ell=ell,continuous=str(radius),dual=list(map(str,dual)),
        radial_ratio=str(T),positive_point=list(map(str,plus)),negative_point=list(map(str,minus)))


def repetition_norm():
    n,k=1024,512
    word,z=pq.local.core.word('signed_quartic',n+k)
    C=16*10**12
    require(21**7*128<243*20**7, 'certificates: 21 ** 7 * 128 < 243 * 20 ** 7')
    checked=0
    maximum=0
    for b in range(1,n):
        best=(0,0)
        for a in range(b):
            ell=0
            while ell<k and word[a+ell]==word[b+ell]:
                ell+=1
            best=max(best,(ell,a))
        ell,a=best
        if not ell:
            continue
        difference=[z[b+i]-z[a+i] for i in range(4)]
        norm=pq.local.core.norm('signed_quartic',difference)
        require(norm and norm%2**ell==0, 'certificates: norm and norm % 2 ** ell == 0')
        require(abs(norm)*20**b<=C*21**b, 'certificates: abs(norm) * 20 ** b <= C * 21 ** b')
        checked+=1
        maximum=max(maximum,ell)
    return dict(n=n,k=k,norm_checks=checked,max_repeat=maximum,
        uniform_norm_constant=C,GE_repetition_source_parameter=C**7)


def main():
    if '--certificates' not in sys.argv:
        pq.main()
        pc.main()
        pn.main()
        pr.main()
    quotient=json.loads((OUT / 'quotients.json').read_text())
    radial=json.loads((OUT / 'conductor.json').read_text())
    require({(x['p'],x['ell']) for x in quotient}==
            {(p,ell) for p in (9,3) for ell in (4,5,0)} and len(quotient)==6,
            'six declared complete fixed-conductor searches')
    require(len(radial)==8,'eight declared radial primal-dual certificates')
    by={(x['p'],x['ell']):x for x in radial}
    for r in quotient:
        require(F(r['price'])>=F(by[r['p'],r['ell']]['continuous'])>1, "certificates: F(r['price']) >= F(by[r['p'], r['ell']]['continuous']) > 1")
        require(r['full_price']['actual_v2']==r['K'], "certificates: r['full_price']['actual_v2'] == r['K']")
    duals=[radial_dual(r) for r in radial]
    repeat=repetition_norm()
    (OUT / 'press_certificates.json').write_text(json.dumps(dict(duals=duals,repetition=repeat),indent=2)+'\n')
    print('PASS: 8 exact radial LP duals and convex-ray witnesses;',repeat['norm_checks'],
          'quartic repeat norm/divisibility checks; 6 fixed-conductor scopes.')


if __name__=='__main__':
    main()
