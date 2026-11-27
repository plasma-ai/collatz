"""An exact same-source cheap primitive pair can fail the anchor condition
because multiplication by 1+X supplies an evaluated factor A+B."""
import sys,json
from pathlib import Path
from root_line_repair import *

def content_eval(qp,rp,G,A,B,grade,T):
    sp=(qp*G-rp).right_shift(T)
    return reduce(gcd,(abs(eval_hom(qp,A,B,grade)),abs(eval_hom(sp,A,B,grade-1)),abs(eval_hom(rp,A,B,grade-1))))

def run(k,a):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18);G=fmpz_poly(list(M.signs(r)))
    rows=load_basis(k)['P']
    Edges=fmpz_mat([[v[h],v[-1]] for v in rows]);H,E=Edges.hnf(transform=True)
    PP=E*fmpz_mat(rows)
    sub=[[int(x) for x in PP.tolist()[i]] for i in range(len(rows)) if all(H[i,j]==0 for j in range(2))]
    sub=fmpz_mat(sub).lll().tolist();v=min(sub,key=lambda z:sum(int(x)**2 for x in z));v=[int(x) for x in v]
    vg=reduce(gcd,(abs(x) for x in v));v=[x//vg for x in v]
    Q=fmpz_poly(v[:h+1]);R=fmpz_poly(v[h+1:]);mult=fmpz_poly([1,1]);UQ=mult*Q;UR=mult*R
    gv=content_eval(Q,R,G,A,B,h-1,T);gu=content_eval(UQ,UR,G,A,B,h,T)
    require(gv>0 and gu==(A+B)*gv and gu>B-A, 'anchor_bad_multiplier: gv > 0 and gu == (A + B) * gv and (gu > B - A)')
    require(reduce(gcd,(abs(int(x)) for pp in (UQ,UR) for x in pp.coeffs()))==1, 'anchor_bad_multiplier: reduce(gcd, (abs(int(x)) for pp in (UQ, UR) for x in pp.coeffs())) == 1')
    M.contact((fmpq_poly(UQ),fmpq_poly(UR)),fmpq_poly(G),T,h)
    print(json.dumps({'k':k,'a':a,'source_unchanged':True,'complete_content':1,'V_log2':lognorm(v),
      'U_log2':.5*log2(sum(int(x)**2 for pp in (UQ,UR) for x in pp.coeffs())),
      'g_V':str(gv),'g_U':str(gu),'AC_impossible':True}),flush=True)
if __name__=='__main__':
    for k in (4,5):
        for a in (3,5):run(k,a)
