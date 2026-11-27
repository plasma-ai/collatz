"""Exact sign-case and carry/ordinary-row boundary checks."""
import json
from fractions import Fraction as F
from pathlib import Path
from bezout_test import fam, need


OUT = Path(__file__).resolve().parents[1] / 'output'

def main():
    OUT.mkdir(exist_ok=True)
    count=0
    for p,q in [(243,128),(3,2),(5,3),(7,4)]:
        for a in range(-30,31):
            for b in range(-30,31):
                da,db=F(a,31*p),F(b,31*p)
                s=p*da-q*db
                if s.denominator==1:
                    need(s==int(db<0)-int(da<0),'converse sign cases with zero endpoints')
                    count+=1
    word=[0,0,0,1,1,1]
    ys=fam.qd.native(word)
    xs=[(ys[i]+word[i])//128 for i in range(len(word))]
    need(all((ys[i]+word[i])%128==0 for i in range(len(word))),'full native carries')
    carries=[128*xs[i+1]-243*xs[i] for i in range(len(xs)-1)]
    need(carries[:2]==carries[3:5]==[0,0],'equal carry factors')
    need((xs[3]-xs[0])%128**2==0,'carry repeat conductor')
    need((ys[3]-ys[0])%128==127,'ordinary difference has omitted constant correction')
    # The integer recurrence repairs the constant exactly.
    need(ys[3]-ys[0]+1==128*(xs[3]-xs[0]),'complete ordinary affine row')
    # A positive q=2 path need not have strictly increasing nearest integers.
    y=[1];g=[]
    for i in range(20):
        g.append(y[-1]%2);y.append((3*y[-1]+g[-1])//2)
    x=[(y[i]+g[i])//2 for i in range(len(g))]
    need(x[:3]==[1,1,2],'initial strict-increase counterexample')
    # An abstract strict sequence can approach a boundary. No assertion
    # that it is a rational-power orbit is made.
    need(all(F(1,243)-F(1,243*(n+2))<F(1,243) for n in range(100)),
         'pointwise strict versus supremum logical countermodel')
    out=dict(sign_cases=count,word=word,source=str(ys[0]),
             original=str((36*ys[0]-251)//115),carry_factors=carries,
             ordinary_difference=str(ys[3]-ys[0]),
             carried_difference=str(xs[3]-xs[0]),ceiling_initial_x=x[:3])
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
