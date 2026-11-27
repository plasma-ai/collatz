"""Exact terminal-zero, ordinary-branch, and paid local-replacement tests.

No enumeration in the number of blocks. The actual block alphabet is the
retained eight-row, six-odd one; its first ordinary branch is deterministic.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
PRIOR = OUTPUT
import affine_guard as ag
from closed_bridge import local_parts, bits
from controls import from_bits, norm


def shortcut(x, mu=3, c=1):
    return (mu*x+c)//2 if x % 2 else x//2


def numerator(bs, mu=3):
    out=0
    for i,b in enumerate(bs):
        if b:
            out=mu*out+(1 << i)
    return out


def main():
    data=json.loads((PRIOR/'ifs_tail_digits.json').read_text())
    meta=json.loads((PRIOR/'ifs_tail.json').read_text())
    alphabet=[(B,w) for B,w in data['alphabet']]
    lookup={B:w for B,w in alphabet}
    ag.require(len({B % 256 for B,_ in alphabet})==28,'fixed-count digit residues injective')
    n=meta['shadow']; p,s,u,v=local_parts(n)
    a,b=ag.affine(bits(p),sum(p)); g,d=ag.affine(bits(s),sum(s))
    N,E=meta['N'],meta['E']; lam=a*g*F(729**N,2**(8*N+E))
    start=F(v)*F(2**(8*N+E),729**N)-u
    lower,upper=F(665,473),F(2660,473)
    C=start
    digits=data['digits']; full=bits(p)+[bit for B in digits for bit in lookup[B]]+[0]*E+bits(s)
    # Actual finite shadow has a unique eligible digit in each 8-row block.
    x=u; first_branch=None; ordinary_blocks=[]
    for j in range(12):
        bs=[]; initial=x
        for _ in range(8):
            bs.append(x % 2); x=shortcut(x)
        B=numerator(bs)
        candidates=[bb for bb,_ in alphabet if (729*initial+bb)%256==0]
        ag.require(len(candidates)<=1,'at most one integral fixed-count branch')
        ordinary_blocks.append({'index':j,'start':initial,'bits':''.join(map(str,bs)),
                                'odds':sum(bs),'end':x,'eligible_digits':candidates})
        if first_branch is None and bs!=lookup[digits[j]]:
            first_branch=j
        if sum(bs)!=6:
            break
    source=F(0); power=F(1)
    for B in digits:
        C=(729*C-B)/256
        ag.require(lower<=C<=upper,'retained positive tail')
    defect=g*F(1,2**E)*C/(1-lam); m=n-defect
    # Independently read the finite binary prefix of the integer shadow.
    x=n; first_mismatch=None; first_descent=None
    for t,bit in enumerate(full):
        if first_mismatch is None and bit != x%2:
            first_mismatch=t
        x=shortcut(x)
        if x<n:
            first_descent=t+1
            break
    ag.require(first_mismatch is not None,'positive tail has a finite parity mismatch')
    vn2=ag.valuation(defect.numerator,2)-ag.valuation(defect.denominator,2)
    ag.require(vn2==first_mismatch,'first mismatch equals two-adic precision of the shadow')
    # The first different parity forces a different residue modulo 2^(t+1).
    mod=1 << (first_mismatch+1)
    r=m.numerator*pow(m.denominator,-1,mod)%mod
    ag.require(r>F(1287),'short root residue already excludes the 64-bin interval')
    R=F(729,256); span=F(1995,473)
    bounds=[]
    for J in range(0,20):
        cap=g*F(1,2**E)*span*(R**(N-J)-1)/(1-lam)
        bounds.append({'fixed_leading_blocks':J,'tail_variation_bound_display':float(cap),
                       'subunit':cap<1})
    J=next(i for i,row in enumerate(bounds) if row['subunit'])
    # One actual late substitution: different digit, same total row counts.
    j=N-1; old=digits[j]; new=next(B for B,_ in alphabet if B!=old)
    delta=g*F(new-old,2**(8+E))/(1-lam)
    ag.require(delta and abs(delta)<1,'one literal substitution has nonzero subunit change')
    ag.require((m+delta).denominator>1,'replacement source is nonordinary')
    # Native ordinary examples have identically zero closing defect.
    native=[]
    sources=json.loads((ag.ASSETS/'sources.json').read_text())
    for name,w,mu,c in sources['sources']:
        if len(w)>10:
            continue
        ns,bs,D=ag.source(w,mu,c)
        xs=[F(y,D) for y in ns]
        q=math.lcm(*(y.denominator for y in xs))
        if q!=1:
            xs=[q*y for y in xs]; c*=q
        aa,bb=ag.affine(bs,len(bs),mu)
        # affine() computes unit forcing; literal c stays in the intercept.
        ag.require(aa*xs[0]+c*bb==xs[0],'native closed zero defect')
        native.append({'name':name,'mu':mu,'c':c,'period':len(bs),'terminal_defect':0})
    control=sources['controls']['high_control']
    bs=list(map(int,control['word'])); xs=from_bits(bs,3,control['c'])
    aa,bb=ag.affine(bs,len(bs))
    ag.require(aa*xs[0]+control['c']*bb==xs[0],'native large-offset zero defect')
    native.append({'name':'offset 5077565','mu':3,'c':control['c'],'period':len(bs),'terminal_defect':0})
    out={'alphabet_injective_mod_256':True,'ordinary_shadow_blocks':ordinary_blocks,
         'first_changed_block':first_branch,'first_different_row':first_mismatch,
         'ordinary_shadow_first_descent_row':first_descent,'root_modulus':mod,'root_residue':r,
         'first_subunit_tail_replacement_after_fixed_blocks':J,'tail_replacement_bounds':bounds,
         'last_digit_change':[old,new],
         'last_change_log2_abs_display':math.log2(abs(delta.numerator))-math.log2(delta.denominator),
         'native_zero_controls':native}
    (HERE/'tail_rigidity.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2),flush=True)


if __name__=='__main__':
    main()
