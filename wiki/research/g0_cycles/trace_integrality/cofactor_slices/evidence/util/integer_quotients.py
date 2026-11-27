"""Integer source quotients as inputs to the full-modulus coupled repair.

The remainder is kept at every ordered row.  This uses only the thirteen
retained integer sources; no cycle census is performed.  Optimized Python
does not remove any check.
"""

from fractions import Fraction as Q
from pathlib import Path
import json

from cut_amplitudes import check, data, period
from coupled_profiles import prefix, letters, linop, repair_profiles
from cofactor_projection import valuation, canonical

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE/"output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def valuation_or_none(x):
    return None if x == 0 else valuation(x)


def quotient_family(m,b,e,xs):
    K,A=len(e),sum(e)
    S=prefix(e)
    modulus=m
    r=1
    out=[]
    while modulus < min(xs):
        residue=[x%modulus for x in xs]
        for i in range(K):
            # Previous r complete ordinary rows, not r unrelated residues.
            suffix=0
            expected=0
            for j in range(1,r+1):
                suffix+=e[(i-j)%K]
                expected+=b*m**(j-1)*pow(2,-suffix,modulus)
            check(expected%modulus==residue[i], 'all-row m-adic residue formula')
        for rounding,offset in [('floor',0),('nearest',(modulus-1)//2),('ceiling',modulus-1)]:
            n=tuple((x+offset)//modulus for x in xs)
            rem=tuple(x-modulus*y for x,y in zip(xs,n))
            check(all(y>0 for y in n),'positive integer source quotients')
            H=tuple(Q(2)**S[i]*n[i] for i in range(K))
            F=linop(H,m,A)
            coeff=tuple(Q(b+m*rem[i]-2**e[i]*rem[(i+1)%K],modulus) for i in range(K))
            check(all(c.denominator==1 for c in coeff),'complete remainder divisibility')
            check(F==tuple(Q(2)**S[i]*coeff[i] for i in range(K)), 'every quotient forcing row')
            q=tuple(valuation(h) for h in H)
            h=tuple(p-q[0] for p in q)
            v=letters(h,A)
            valid=min(v)>0
            if valid:
                check(all(f!=0 for f in F),'legal cofactor has no zero forcing')
                check(q==tuple(valuation(f) for f in F),'signed forcing valuation transfer')
                D,c,ys=data(m,b,v)
                ai=tuple(F[i]/Q(2)**q[i] for i in range(K))
                ni=tuple(H[i]/Q(2)**q[i] for i in range(K))
                check(D*ni[0]==sum(ci*a for ci,a in zip(c,ai)), 'full-D quotient defect identity')
                if b==1 and D>0 and all(f>0 for f in F):
                    check(all(y<=n0/Q(2)**valuation(n0) for y,n0 in zip(ys,n)),
                          'positive-forcing quotient majorization')
                    check(max(ys)<max(xs),'automatic maximum decrease when its hypotheses hold')
            # At r=1 on ordinary binary words this is an exact neutral cut.
            if m==3 and b==1 and r==1 and set(e)<={1,2} and rounding=='floor':
                check(coeff==tuple(2-e[(i-1)%K] for i in range(K)),
                      'ordinary binary first quotient is only the shifted neutral cut')
            out.append(dict(r=r,modulus=modulus,rounding=rounding,
                            quotient=n,remainder=rem,H=H,forcing_coefficients=coeff,
                            profile=h,word=v,valid=valid,
                            positive_forcing=all(f>0 for f in F)))
        modulus*=m
        r+=1
    return out


def main():
    sources=json.loads((HERE/'assets/inputs.json').read_text())
    sources += [dict(m=3,b=1,e=[2])]
    out=[]
    for src in sources:
        m,b,e=src['m'],src['b'],tuple(src['e'])
        _,_,xx=data(m,b,e)
        check(all(x.denominator==1 for x in xx),'actual integer source')
        sign=1 if xx[0]>0 else -1
        xs=tuple(int(sign*x) for x in xx)
        b_eff=sign*b
        family=quotient_family(m,b_eff,e,xs)
        profiles={}
        for rec in family:
            if rec['valid']:
                profiles.setdefault(rec['profile'],dict(kind='m_adic_quotient',**rec))
        repairs=repair_profiles(m,b_eff,e,xs,profiles)
        out.append(dict(m=m,b=b,b_eff=b_eff,e=e,source=xs,
                        source_rank=(period(e),max(xs)),family=family,repairs=repairs))
        print('source',m,b,len(e),'quotients',len(family),
              'valid',sum(r['valid'] for r in family),'profiles',len(profiles),
              'descents',len(repairs['descents']),'supported',repairs['supported_descents'],flush=True)
    check(sum(len(s['family']) for s in out)==138,'fixed quotient family size')
    check(sum(t['valid'] for s in out for t in s['family'])==11,'eleven legal quotient vectors')
    check(sum(s['repairs']['profiles'] for s in out)==9,'nine quotient profiles by source')
    check(sum(len(s['repairs']['descents']) for s in out)==7,'seven quotient descents')
    baseline=json.loads((OUTPUT/'coupled_profiles.json').read_text())['controls']
    known={(s['m'],s['b'],canonical(t['word'])) for s in baseline for t in s['repair']['descents']}
    check(all((s['m'],s['b'],canonical(t['word'])) in known and t['support']['supported']
              for s in out for t in s['repairs']['descents']),
          'every quotient descent already has a coupled-profile certificate')
    (OUTPUT/'integer_quotients.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print('PASS totals',len(out),'sources',sum(len(s['family']) for s in out),'quotients',
          sum(len(s['repairs']['descents']) for s in out),'descending pairs')


if __name__=='__main__':
    main()
