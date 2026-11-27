"""Exact modular-slice examples; the quantified count has a written proof."""
from fractions import Fraction as F
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1]/'output'


def require(ok,msg):
    if not ok:raise RuntimeError(msg)


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    result={}
    # WP: retain the parameter slice and compare every modular solution in
    # the full value interval, with the exact power price test.
    slices=0;paid=0
    for X in (16,64,256,1024,4096):
        for z in (F(1,4),F(1),F(4),F(16)):
            if X<4*z:continue
            for i in range(1,9):
                P=2**i
                for j in range(1,6):
                    Q=3**j
                    for d in (1,5,7,35):
                        lo=F(d*X,2*z*P);hi=F(2*d*X,z*P)
                        low=(lo.numerator+lo.denominator-1)//lo.denominator
                        high=hi.numerator//hi.denominator
                        u0=d*pow(P,-1,Q)%Q
                        first=u0+max(0,(low-u0+Q-1)//Q)*Q
                        solutions=range(first,high+1,Q) if first<=high else ()
                        cnt=0;paycnt=0
                        for u in solutions:
                            if u<=0:continue
                            v=(u*P-d)//Q
                            require(u*P-v*Q==d and v>=1,'WP progression and positivity')
                            cnt+=1
                            if (z*u*v)**16<=X**15:
                                require((8*z*P*Q)**16>=d**32*X**17,'WP native product bound')
                                paycnt+=1
                        require(cnt<=1+F(3*d*X,2*z*P*Q),'WP exact progression count')
                        if paycnt:
                            # Apply the strengthened count only after existence.
                            require((F(max(0,cnt-1)*d,12))**16*X<=1,'WP strengthened count')
                        slices+=1;paid+=paycnt
    result['WP_slices']=slices;result['WP_paid_solutions']=paid
    X=2**96;P=3**12;Q=2**19;d=P-Q;z=F(d*X,P)
    require(d==7153 and z.numerator%d==0,'WP selected divisor')
    require(P-Q==d and d*X/(2*z)<=P<=2*d*X/z,'WP selected value window')
    require(z**16<=X**15,'WP selected complete power price')
    require(d*pow(P,-1,Q)%Q==1,'WP selected residue exactly one')
    result['WP_thin_slice_positive'] = dict(X=str(X),z=str(z),d=d,P=P,Q=Q,u=1,v=1,
                                            relative_window_bound=str(F(12,64*d)),
                                            standing='Arithmetic interface, no orbit acquisition asserted')
    (OUT/'slice_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
