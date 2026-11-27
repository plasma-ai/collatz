"""Affine identity, height bounds, and a unit-forcing Schur repair.

Every changed-forcing control keeps c: division by a degree-d forcing
pivot is S-integral for c=+/-1, not automatically for an offset clearing.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from math import comb, gcd, lcm
from pathlib import Path

from flint import fmpz_mat
from full_algebra import phase_matrix, sigma, twopow, norm, require
from units import step
from phase_minors import matrix_data, core, det
from sources import SOURCES

OUT = OUTPUT


def rational_det(a):
    T = lcm(*(z.denominator for row in a for z in row))
    return F(int(fmpz_mat([[int(z*T) for z in row] for row in a]).det()),T**len(a))


def unit_affine(word, selected, mu=3, c=1):
    dat = phase_matrix(word,mu,c)
    K,A = dat['K'],dat['A']
    require(gcd(K,A)==1,'coprime power-basis identification')
    inv = pow(-A,-1,K)
    rows,cols = selected['rows'],selected['columns']
    s,j = selected['s'],selected['power']
    sig = {t:sigma(t,dat,mu) for t in range(-K+1,K)}
    pp,qq = [],[]
    for r in rows:
        pr,qr = [],[]
        for z in cols:
            v = (inv*z)%K
            p,b = F(0),F(0)
            for k in range(j+1):
                uindex = (r-s*k)%K
                u = (inv*uindex)%K
                weight = (-1)**(j-k)*comb(j,k)*2**((uindex+s*k)//K)
                factor = twopow(dat['ell'][v]-dat['ell'][u])*F(mu)**(u-v)
                p += weight*factor
                b += weight*factor*sig[u-v]
            pr.append(p)
            qr.append(b)
        pp.append(pr)
        qq.append(qr)
    # The free-root coefficient matrix is rank at most one, including seams.
    for i in range(1,len(rows)):
        for k in range(1,len(cols)):
            require(pp[i][k]*pp[0][0]==pp[i][0]*pp[0][k], 'rank-one root part')
    bb = rational_det(qq)
    aa = rational_det([[p+b for p,b in zip(pr,qr)] for pr,qr in zip(pp,qq)])-bb
    require(rational_det([[2*p+b for p,b in zip(pr,qr)] for pr,qr in zip(pp,qq)]) == 2*aa+bb,
            'unit-transformed minor affine identity')
    n = len(rows)
    value = F(c)**(n-1)*(aa*dat['xs'][0]+bb*c)
    require(value==F(selected['value']),'literal selected value from affine coefficients')
    T = lcm(aa.denominator,bb.denominator)
    require(core(T,mu)==1,'affine denominators only two and native prime')
    ap,bp = int(aa*T),int(bb*T)
    g = gcd(ap,bp)
    content = abs(g)//core(g,mu) if g else 1
    ap,bp = ap//content,bp//content
    if ap < 0 or (ap==0 and bp<0):
        ap,bp = -ap,-bp
    # Local valuations of the actual determinant are recorded, not assumed
    # uniform in a moving word.
    def vp(z,p):
        if z==0:
            return None
        a,b=abs(z.numerator),z.denominator
        v=0
        while a%p==0:
            a//=p;v+=1
        while b%p==0:
            b//=p;v-=1
        return v
    two,prime=vp(value,2),vp(value,mu)
    padic = F(2)**(-two)*F(mu)**(-prime) if value else None
    # Triangle upper bound using the SAME positive source minimum bound h.
    # h < cutoff suffices if aa!=0, while aa=0 is a constant forcing pivot.
    cutoff = ((F(1,padic)-abs(bb*c))/abs(aa) if aa and padic else None)
    return {'literal_a':str(aa),'literal_b':str(bb),'A':str(ap),'B':str(bp),
            'degree':n,'value':str(value),'norm':str(norm(value,mu)),
            'v2':two,'v_native':prime,'same_source_height_cutoff':None if cutoff is None else str(cutoff),
            'cutoff_approx':None if cutoff is None else float(cutoff),
            'forcing_only':aa==0,'forcing_coefficient_norm':str(norm(bb,mu)),
            'sigma_window':[-K+1,K-1]}


def bordered_pivot(word,chosen,mu=3,c=1):
    w,D,xs,B,q,H,powers,phase,initial,en = matrix_data(word,mu,c)
    K,A = len(w),sum(w)
    cc = initial
    for _ in range(chosen['power']):
        cc = step(cc,chosen['s'])
    def entry(r,z):
        return cc[(r-z)%K]*2**(r<z)
    r0,s0 = chosen['rows'],chosen['columns']
    pivot = det([[entry(r,z) for z in s0] for r in r0])
    pvalue=F(pivot,(q*2**H)**2)
    require(pvalue==F(chosen['value']),'chosen pivot')
    require(norm(pvalue,mu)==1,'S-unit pivot value')
    best=None
    nonzero=zero=small=0
    for r in range(K):
        if r in r0:
            continue
        for z in range(K):
            if z in s0:
                continue
            rr,ss=r0+[r],s0+[z]
            raw=det([[entry(u,v) for v in ss] for u in rr])
            if raw==0:
                zero+=1;continue
            nonzero+=1
            v=F(raw,(q*2**H)**3)
            nn=norm(v,mu)
            small+=nn<1
            if q==1:
                require(nn>=1,'ordinary raw bordered floor')
            if best is None or nn<best[0]:
                best=(nn,{'rows':rr,'columns':ss,'degree':3,'value':str(v),
                          'raw_integer_numerator':str(raw),'norm':str(nn),
                          'norm_approx':float(nn),'s':chosen['s'],'power':chosen['power'],
                          'entry_clearing_H':H,'determinant_clearing_exponent':3*H,
                          'row_coefficient_L1_bound':3**chosen['power'],
                          'pivot_value':str(pvalue),'schur_entry':str(v/pvalue),
                          'phase_rows':[phase[u] for u in rr],
                          'phase_columns':[phase[v] for v in ss]})
    return {'rows_tested':K-2,'columns_tested':K-2,'nonzero':nonzero,'zero':zero,
            'subunit':small,'best':None if best is None else best[1]}


def height_tests(word,mu=3,c=1):
    w,D,xs,B,q,H,powers,phase,cc,en=matrix_data(word,mu,c)
    K,A=len(w),sum(w)
    if not(D>0 and c>0 and min(xs)>0 and all(2**B[t]<mu**t for t in range(1,K))):
        return {'outside_ballot_scope':True}
    # W=sum_j 2^B_j/mu^(j+1), and m=cW/(lambda-1).
    W=sum((F(2**B[t],mu**(t+1)) for t in range(K)),F(0))
    require(W<=F(K,mu),'ballot forcing-mass bound')
    out={'W':str(W),'W_approx':float(W),'minimum':str(xs[0]),'checks':[]}
    for s,maxpower in [(1,6),(2,2),(3,2),(6,2)]:
        if s>=K or K%s:
            continue
        yy=cc
        for j in range(1,maxpower+1):
            yy=step(yy,s)
            # 2^(s/K)-1 <= s/K; no approximate algebraic-root comparisons.
            upper=xs[0]*F(s,K)**j+c*3**j*W
            actual=max(abs(F(y,q*2**H)) for y in yy)
            require(actual<=upper,'closed-source unit real-height bound')
            # Tropical two-adic lower bounds include binomial and wrap costs.
            gammas=[]
            for r in range(K):
                terms=[]
                for k in range(j+1):
                    r2=(r-s*k)%K
                    wrap=(r2+s*k)//K
                    binomial=comb(j,k)
                    val2=(binomial & -binomial).bit_length()-1
                    terms.append(wrap+powers[phase[r2]]+val2)
                gamma=min(terms)
                gammas.append(gamma)
                if yy[r]:
                    v2=(abs(yy[r]) & -abs(yy[r])).bit_length()-1-H
                    require(v2>=gamma,'charged tropical lower bound')
                    if terms.count(gamma)==1:
                        require(v2==gamma,'unique-minimum two-adic equality')
            out['checks'].append({'s':s,'power':j,'upper':str(upper),'upper_approx':float(upper),
                                  'actual_max':str(actual),'actual_max_approx':float(actual),
                                  'min_tropical_v2':min(gammas),'max_tropical_v2':max(gammas)})
    return out


def residue_forcing(word,affine,mu=3,c=1):
    """Full forward odd-endpoint class and full backward native-prime class.

    These are local consequences of ONE closed source, not a denominator
    detector.  Every rational unit control satisfies the same local rows.
    """
    dat=phase_matrix(word,mu,c)
    K,A,S=dat['K'],dat['A'],dat['S']
    aa,bb=F(affine['literal_a']),F(affine['literal_b'])
    T=lcm(aa.denominator,bb.denominator)
    u,v=int(aa*T),int(bb*T)
    def vp(n,p):
        if n==0:
            return None
        n=abs(n);r=0
        while n%p==0:
            n//=p;r+=1
        return r
    results={}
    for p,L,residue in [(2,A+1,((2**A-c*S)*pow(mu**K,-1,2**(A+1)))%(2**(A+1))),
                         (mu,K,(c*S*pow(2**A,-1,mu**K))%(mu**K))]:
        require(residue==(dat['xs'][0].numerator*pow(dat['xs'][0].denominator,-1,p**L))%(p**L),
                'full closed-source residue class')
        vu=vp(u,p)
        evaluated=vp(u*residue+v*c,p)
        precision=None if vu is None else L+vu
        low=evaluated if precision is None else precision if evaluated is None else min(evaluated,precision)
        require(low is not None,'nonzero forcing cofactor')
        bound=low-vp(T,p)+(affine['degree']-1)*(vp(c,p) or 0)
        actual=affine['v2'] if p==2 else affine['v_native']
        require(bound<=actual,'residue-derived valuation lower bound')
        results[str(p)]={'precision':L,'cofactor_precision':precision,
                         'forced_valuation':bound,'actual_valuation':actual,
                         'exact_for_this_mask':bound==actual}
    return results


def main():
    units=json.loads((OUT/'units.json').read_text())
    out={'affine':{},'heights':{},'pivot_repair':{}}
    cases=[z for z in SOURCES if z[0].endswith('306')]
    witness=json.loads((OUT/'height_residues.json').read_text())['modular_cancellation']
    cases.append(('929-cancelling 306',witness['word'],3,1))
    for name,word,mu,c in cases:
        out['affine'][name]=unit_affine(word,units[name]['best'],mu,c)
        out['affine'][name]['closed_row_valuation_forcing']=residue_forcing(word,out['affine'][name],mu,c)
        out['heights'][name]=height_tests(word,mu,c)
        z=out['affine'][name]
        print(name,'affine coefficients bits',abs(int(z['A'])).bit_length(),abs(int(z['B'])).bit_length(),
              'height cutoff',z['cutoff_approx'], 'valuations',z['v2'],z['v_native'],flush=True)
    ed=json.loads((OUT/'edited_source.json').read_text())
    out['edited_pivot']=unit_affine(ed['word'],ed['best'])
    require(out['edited_pivot']['forcing_only'],'pivot is forcing-only as a free-root identity')
    out['heights']['targeted edit2']=height_tests(ed['word'])
    repair=bordered_pivot(ed['word'],ed['best'])
    repair['affine_best']=unit_affine(ed['word'],repair['best'])
    out['pivot_repair']['targeted edit2']=repair
    print('forcing pivot',out['edited_pivot'],flush=True)
    print('pivot repair',repair['nonzero'],repair['zero'],repair['subunit'],repair['best']['norm_approx'],flush=True)
    # Degree-three raw clearing is retained even though c=1 allows the
    # Schur quotient to be viewed as an affine function of the minimum.
    dat=matrix_data(ed['word'],3,1)
    q=dat[4]
    cleared=matrix_data(ed['word'],3,q)
    require(cleared[4]==1 and cleared[8]==dat[8],'ordinary offset reconstruction')
    yy=cleared[8]
    for _ in range(repair['best']['power']):
        yy=step(yy,repair['best']['s'])
    en=lambda r,z:yy[(r-z)%len(yy)]*2**(r<z)
    b=repair['best']
    raw=det([[en(r,z) for z in b['columns']] for r in b['rows']])
    require(str(raw)==b['raw_integer_numerator'],'raw cubic offset equality')
    require(core(raw)==q**3*F(b['norm']) and core(raw)>=1,'degree-three offset cost')
    out['offset_pivot_repair']={'forcing':str(q),'degree':3,'cleared_raw_norm':str(core(raw)),
                              'pivot_scaling':'q^2','border_scaling':'q^3',
                              'quotient_scaling':'q; quotient need not be S-integral for c=q'}
    (OUT/'unit_pivots.json').write_text(json.dumps(out,indent=2))
    print('PASS: affine identities, source heights, tropical costs, forcing pivot and raw clearing',flush=True)


if __name__=='__main__':
    main()
