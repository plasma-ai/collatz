"""A first-illegal-edge repair with the entire original conductor.

The algebra proves the family. Tests replay large coherent sources,
formal denominator defects, every legal suffix, and the actual repair.
"""
from fractions import Fraction as F
import json

from util.center_math import check, literal, clock, value


def formal_source(endpoint,word):
    z=F(endpoint)
    for bit in word[::-1]:z=2*z if bit=='0' else (2*z-1)/3
    return z


def test(a,j):
    n=a*8**j-5
    xs,w=literal(n,3*j+6)
    W='110'*j+'000100'
    check(w==W,'required literal cylinder')
    A=clock(w);y=xs[-1]
    V='1'*(2*j)+'01'
    q=formal_source(y,V)
    check(q==(F((a*9**j+3)*2**(2*j-4),9**j)-1),'formal source formula')
    check(q.denominator==3**(2*j-1),'exact failed conductor')
    check(clock(V)/A==2**(j+4),'formal gain')
    b=(a*3**(2*j-1)-7)//8
    check(value(q,'1'*(2*j-1))==b and b%3==1,'first unit clearing')
    check(b%9==7,'first illegal odd edge and unit exclusion')
    z=b
    for bit in '0001':
        if bit=='0':z*=2
        else:
            check((2*z-1)%3==0,'repair guard')
            z=(2*z-1)//3
        check(z%3,'unit repair states')
    check(z==2*a*3**(2*j-2)-5,'negative center entry')
    for k in range(j-1):
        for bit in '011':
            if bit=='0':z*=2
            else:
                check((2*z-1)%3==0,'whole incoming run conductor')
                z=(2*z-1)//3
            check(z%3,'every run state is a unit')
        check(z+5==2*a*3**(2*j-4-2*k)*8**(k+1),'unspent ternary conductor')
    m=(n-15)//4
    check(z==m and 0<m<n and m%3,'repaired donor')
    VV='110'*(j-1)+'1000101'
    yy,vv=literal(m,len(VV))
    check(vv==VV and yy[-1]==y,'full repaired word')
    check(clock(VV)/A==4,'full repaired gain')
    suffixes=[]
    z=q
    for k in range(len(V)+1):
        if z.denominator==1:
            check(k>=2*j-1,'no earlier integer cut')
            suffixes.append((k,z.numerator,str(clock(V[k:])/A)))
        if k<len(V):z=value(z,V[k])
    best=max(F(row[2]) for row in suffixes)
    check(best==32*F(8,9)**j,'best legal suffix including unit status')
    if j>=30:check(best<1,'every legal suffix loses')
    if j>=26:check(all(clock(w[:h])>=1 for h in range(len(w)+1)), 'original noncontraction')
    for prefix in ('0','1','0101001','111111','000001'):
        qq=formal_source(q,prefix)
        check(qq.denominator==3**(2*j-1+prefix.count('1')),
              'arbitrary-prefix defect price')
        check(value(qq,prefix+'1'*(2*j-1))==b,
              'prefixing leaves the first legal suffix unchanged')
    return {'a':a,'j':j,'n':n,'endpoint':y,'formal_defect':2*j-1,
            'formal_gain':2**(j+4),'best_suffix_gain':str(best),
            'first_legal_source':b,'donor':m,'actual_gain':4,
            'original_t':len(w),'donor_M':len(VV),
            'original_P':w.count('1'),'donor_P':VV.count('1')}


def generic_cylinders():
    # Canonical residues are constructed from the parity bijection.
    out=[]
    for j in (1,2,3,8,17,35):
        for r in (0,1,2,5,13):
            W='110'*j+'000'+'1'*r+'00'
            residue=0
            for h,bit in enumerate(W):
                if value(F(residue),W[:h]).numerator%2!=int(bit):residue+=2**h
            for lift in (0,1,2,5):
                n=residue+lift*2**len(W)
                if n<=0:continue
                m=(n-15)//4
                check(4*m==n-15,'integer source')
                V='110'*(j-1)+'1000'+'1'*r+'01'
                xs,w=literal(n,len(W));ys,v=literal(m,len(V))
                check(w==W and v==V and xs[-1]==ys[-1], 'whole lifted identity')
                check(m>0 and m<n and clock(V)/clock(W)==4,'source order and clock')
                check((m%3==0)==(n%3==0),'unit condition equivalence')
            out.append({'j':j,'r':r,'canonical_source':residue})
    return out


if __name__=='__main__':
    # At a=53 the source is 5 mod 9, so the immediate one-odd unit
    # predecessor does not provide a gain. No all-length tightness is assumed.
    out={'repaired':[test(53,j) for j in (3,11,19,27,35,43,83)],
         'whole_cylinders':generic_cylinders()}
    # Small exact comparisons establish both thresholds used in the proof.
    check(3*9**25<64*8**25 and 3*9**26>=64*8**26,'NC threshold 26')
    check(32*8**29>9**29 and 32*8**30<9**30,'cutoff failure threshold 30')
    # The five-map realizes first bits 11 only at n=1 mod 4, making
    # (n-15)/4 nonintegral. The conjugate minus-map identity misses its
    # repeated 5,7,10 cycle because that word has no consecutive zeros.
    for n in range(1,256,2):
        _,w5=literal(n,2,q=5)
        if w5=='11':check(n%4==1 and (n-15)%4!=0,'five-map full-guard failure')
    _,minus_word=literal(5,100,q=3,b=-1)
    check('00' not in minus_word,'minus cycle excludes repair pattern')
    minus_start=29
    # Formal sign conjugation is valid; it is not an all-start cover.
    W='110'+'000100'; V='1000101'
    check(value(F(minus_start),W,b=-1)==value(F(minus_start+15,4),V,b=-1),
          'minus formal conjugate identity')
    print(json.dumps(out,indent=2))
