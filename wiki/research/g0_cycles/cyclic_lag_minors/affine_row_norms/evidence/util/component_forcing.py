"""Component-relative forcing, complete binary ideal and exact row minimum."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys
import sympy as sp

(Path(__file__).resolve().parents[1]/"output").mkdir(exist_ok=True)
REPO=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(REPO/'wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/util'))
from first_tests import X, source, frac, need, native, valuation


def norm(h,u):
    u=sp.rem(u,h,X)
    d=int(sp.degree(h,X))
    mat=sp.Matrix(d,d,lambda i,j:sp.Poly(sp.rem(u*X**j,h,X),X).nth(i))
    n=frac(mat.det())
    need(n==frac(sp.resultant(h,u,X)), 'norm definitions agree')
    return n


def main():
    k,a,bs,d,xs,ts,t,sx,f=source([1,2,3,2])
    h=X**2+16
    th=sp.rem(t,h,X); sh=sp.rem(sx,h,X)
    need(th==(-224-8*X)/25 and sh==32-8*X,'full source projection')
    need(sp.rem((X-3)*th-sh,h,X)==0,'component closing identity')
    u,v=sp.symbols('u v')
    hh=sp.Poly(h*(u+v*X),X)
    need(hh.nth(2)-3*hh.nth(3)==u-3*v,'full row disappears in projection')
    L=sp.Matrix([[1,-3]])
    I11=sp.Matrix([[64,32],[0,8]])
    I12=sp.diag(64,16)
    need(L*I11==sp.Matrix([[64,8]]),'I11 row image is 8Z_2')
    need(L*I12==sp.Matrix([[64,-48]]),'I12 row image is 16Z_2')
    need(abs(I11.det())==512 and abs(I12.det())==1024,'complete binary indices')
    n,z,c=sp.symbols('n z c',integer=True)
    P=n*(X+3)
    U=sp.Poly(c*th-P,X)
    need(U.nth(0)-3*U.nth(1)==-8*c,'component forcing')
    NN=sp.expand(U.nth(0)**2+16*U.nth(1)**2)
    need(sp.expand(NN-(sp.Rational(2048,25)*c*c+64*c*n+25*n*n))==0,'full norm polynomial')
    coords=sp.simplify(I11.inv()*sp.Matrix([U.nth(0),U.nth(1)]))
    need(coords==sp.Matrix([[-sp.Rational(3,25)*c+n/64],[-c/25-n/8]]),'complete ideal coordinates')
    normalized=sp.expand(NN.subs(n,64*z)/2048)
    need(normalized==c*c/25+2*c*z+50*z*z,'complete native row formula')
    # For odd c, both a/32 and b/8 are odd at n=64z, so v2(N)=11.
    av=sp.expand(U.nth(0).subs(n,64*z)/32)
    bv=sp.expand(U.nth(1).subs(n,64*z)/8)
    need(av==-7*c/25-6*z and bv==-c/25-8*z,'ceiling attained exactly')
    # Modulo 3, preserved a-3b=-8c with 3 not dividing c forces
    # a nonzero. A^2+16B^2 is then never zero in F_3.
    need(all((aa*aa+16*bb*bb)%3 for aa in (1,2) for bb in range(3)),'no native three gain')
    unit=sp.expand(normalized.subs(c,1))
    clear=sp.expand(normalized.subs(c,25))
    need(unit==sp.Rational(1,25)+2*z+50*z*z,'unit-source native polynomial')
    need(clear==25+50*z+50*z*z,'ordinary clearing native polynomial')
    # For integer z, z(25z+1)>=0 and z(z+1)>=0 prove the global minima.
    need(sp.factor(unit-sp.Rational(1,25))==2*z*(25*z+1),'unit global minimum identity')
    need(sp.factor(clear-25)==50*z*(z+1),'clearing global minimum identity')
    need(norm(h,th)==F(2048,25) and native(norm(h,th),3)==F(1,25),'strict component')
    need(norm(h,25*th)==25**2*norm(h,th) and native(norm(h,25*th),3)==25,'degree-two clearing')
    # Quotient degree-one control, including its literal ordinary clearing.
    simple=source([1,3]); h1=X+4; t1=sp.rem(simple[6],h1,X)
    need(t1==sp.Rational(2,7) and sp.rem(simple[7],h1,X)==-2,'linear component')
    need(norm(h1,t1)==F(2,7) and native(norm(h1,7*t1),3)==1,'linear clearing floor')
    out=dict(word=[1,2,3,2],h=str(h),T_h=str(th),S_h=str(sh),
             row='a-3b=-8c',ideal11=[[64,32],[0,8]],ideal12=[[64,0],[0,16]],
             indices=[512,1024],ceiling=11,coefficient_class='P=n(X+3), n=64z',
             native=str(normalized),unit_minimum='1/25',cleared_minimum='25',
             unit_paid_height='2048/25',paid_divisor=2048)
    (Path(__file__).resolve().parents[1]/'output'/'component_forcing.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
