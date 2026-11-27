"""Reconstruct all unit-basis claims and counterexamples from retained word inputs."""

from paths import OUTPUT, REPOSITORY, require
import json
from pathlib import Path

from flint import fmpz_mat,fmpz_poly
from records import data
from phase_minors import matrix_data,core
from sources import SOURCES
from full_algebra import phase_matrix,require
import full_algebra
import small_selectors
import units
import unit_pivots
import mixed_units
import polynomial_units
import condensation

OUT = OUTPUT


def singular_family():
    out=[]
    for k,b in [(3,5),(5,8)]:
        word=sum(([1]*(k-1)+[b+d-(k-1)] for d in (-1,0,1,0)),[])
        K,A=4*k,4*b
        dat=phase_matrix(word)
        require(min(dat['xs'])>1,'positive minimum of primitive singular example')
        require(all(word != word[:d]*(K//d) for d in range(1,K) if K%d==0),
                'singular word primitive')
        pp=fmpz_poly(dat['polynomial'])
        factor=fmpz_poly([2**b]+[0]*(k-1)+[1])
        require(pp.gcd(dat['modulus'])==factor,'exact zero component of full algebra')
        mm=fmpz_mat([[dat['entry'](u,v) for v in range(K)] for u in range(K)])
        require(mm.rank()==3*k and mm.det()==0,'full rank and full norm counterexample')
        out.append({'k':k,'b':b,'word':dat['word'],'K':K,'A':A,
                    'minimum':str(min(dat['xs'])),'q':str(dat['q']),
                    'polynomial_gcd_coefficients':[int(z) for z in factor.coeffs()],
                    'rank':3*k,'full_norm':0})
    (OUT/'singular_family.json').write_text(json.dumps(out,indent=2))


def edits():
    w,D,S,x,B=data(next(w for n,w,mu,c in SOURCES if n=='original 306'))
    for delta in (1,2):
        word=list(w)
        word[164]+=delta
        word[165]-=delta
        ww,dd,ss,xx,bb=data(word)
        require(ww==word and dd==D,'same minimum phase and total counts')
        require(ss-S==3**(len(w)-1-165)*2**B[165]*(2**delta-1),
                'exact one-prefix height perturbation of S')
        require(all(2**bb[t]<3**t for t in range(1,len(w))),'edited word remains ballot')
        require(all(word != word[:d]*(len(w)//d) for d in range(1,len(w)) if len(w)%d==0),
                'edited word remains primitive')
        val=units.test(word)
        val['edit']={'prefix_index':165,'prefix_height_change':delta}
        val['ballot']=True
        val['primitive']=True
        filename='intermediate_source.json' if delta==1 else 'edited_source.json'
        (OUT/filename).write_text(json.dumps(val,indent=2))
        require((val['subunit']>0)==(delta==1),'bounded unit selector counterexample')


def main():
    full_algebra.main()
    small_selectors.main()
    singular_family()
    units.main()
    edits()
    unit_pivots.main()
    mixed_units.main()
    polynomial_units.main()
    condensation.main()
    # The quartic is also evaluated as a closed-source affine form, and its
    # literal offset clearing is degree four even after condensation.
    ed=json.loads((OUT/'edited_source.json').read_text())
    cond=json.loads((OUT/'condensation.json').read_text())
    cond['affine_best']=unit_pivots.unit_affine(ed['word'],cond['best'])
    q=int(ed['q'])
    dat=matrix_data(ed['word'],3,q)
    require(dat[4]==1,'quartic offset source ordinary')
    cc=dat[8]
    b=cond['best']
    for _ in range(b['power']):
        cc=units.step(cc,b['s'])
    en=lambda r,z:cc[(r-z)%len(cc)]*2**(r<z)
    raw=int(fmpz_mat([[en(r,z) for z in b['columns']] for r in b['rows']]).det())
    from fractions import Fraction as F
    require(str(raw)==b['raw_integer_numerator'],'literal quartic raw clearing')
    require(core(raw)==q**4*F(b['norm']) and core(raw)>=1,'quartic offset norm degree')
    cond['offset_cleared_norm']=str(core(raw))
    (OUT/'condensation.json').write_text(json.dumps(cond,indent=2))
    print('PASS: all unit-basis identities, source-height bounds, controls, first tests and repairs',flush=True)


if __name__=='__main__':
    main()
