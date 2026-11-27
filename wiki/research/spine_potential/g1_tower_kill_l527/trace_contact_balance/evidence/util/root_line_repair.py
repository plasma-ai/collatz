"""Force an actual clock root inside the SAME full trace lattice, then select
short rows of its full integer root hyperplane and reduce the direct quotient.
This is a test of the repair, not a cofinal root-free assertion."""
import sys,json
from pathlib import Path
from functools import reduce
from common import *
from flint import fmpz_poly,fmpq_poly,fmpq_mat

def eval_hom(P,A,B,n):
    return sum(int(P[i])*A**i*B**(n-i) for i in range(n+1))

def lognorm(v):return .5*log2(sum(x*x for x in v))

def run(k,a):
    T,r,c,b,h=params(k);A=2**(2*k+25);B=a**(2*k+18);w=fmpq(A,B);D=fmpz_poly([-A,B])
    rows=load_basis(k)['P']
    rows.sort(key=lambda v:sum(x*x for x in v));G=fmpz_poly(list(M.signs(r)))
    contents=[]
    for anchor_index,U in enumerate(rows):
        QU=fmpz_poly(U[:h+1]);RU=fmpz_poly(U[h+1:]);SU=(QU*G-RU).right_shift(T)
        x=eval_hom(QU,A,B,h);y=eval_hom(SU,A,B,h-1);z=eval_hom(RU,A,B,h-1)
        g=reduce(gcd,(abs(x),abs(y),abs(z)));contents.append(g)
        if g==1:break
    require(g==1, str(('fast direct-sum construction requires primitive evaluation',k,a,g)))
    # Primitive evaluation implies K_line=Z U + D K_(h-1), an exact direct sum.
    # Obtain the latter complete lattice by its two leading-coordinate cuts.
    edges=fmpz_mat([[v[h],v[-1]] for v in rows]);H,E=edges.hnf(transform=True)
    allrows=E*fmpz_mat(rows); sub=[]
    for i in range(len(rows)):
        if all(H[i,j]==0 for j in range(2)):
            v=[int(x) for x in allrows.tolist()[i]]
            require(v[h]==v[-1]==0, 'root_line_repair: v[h] == v[-1] == 0')
            sub.append(v)
    require(len(sub)==len(rows)-2, 'root_line_repair: len(sub) == len(rows) - 2')
    sub=fmpz_mat(sub).lll().tolist()
    rootrows=[U]
    for vv in sub:
        v=[int(x) for x in vv]
        qp=D*fmpz_poly(v[:h+1]);rp=D*fmpz_poly(v[h+1:])
        rootrows.append([int(qp[i]) for i in range(h+1)]+[int(rp[i]) for i in range(h)])
    LR=fmpz_mat(rootrows).lll()
    roots=sorted([[int(x) for x in v] for v in LR.tolist()],key=lambda v:sum(x*x for x in v))
    candidates=[];zero_eval=0;rankone=0
    for v in roots:
        QV=fmpz_poly(v[:h+1]);RV=fmpz_poly(v[h+1:]);cv=QU*RV-QV*RU
        require(fmpq_poly(cv)(w)==0, 'root_line_repair: fmpq_poly(cv)(w) == 0')
        M.contact((fmpq_poly(QV),fmpq_poly(RV)),fmpq_poly(G),T,h)
        if not cv:rankone+=1;continue
        if fmpq_poly(QV)(w)==0 and fmpq_poly(RV)(w)==0:
            zero_eval+=1
            # Make a genuine nonzero evaluation proportional to U before repair.
            v=[vi+ui for vi,ui in zip(v,U)]; QV=fmpz_poly(v[:h+1]);RV=fmpz_poly(v[h+1:])
        q,rem=divmod(cv,D);require(not rem, 'root_line_repair: not rem')
        if fmpq_poly(q)(w)==0:continue
        ratio=fmpq_poly(QV)(w)/fmpq_poly(QU)(w)
        beta,alpha=int(ratio.numerator),int(ratio.denominator)
        WQ,rq=divmod(alpha*QV-beta*QU,D);WR,rr=divmod(alpha*RV-beta*RU,D)
        require(not rq and not rr, 'root_line_repair: not rq and (not rr)')
        cont=reduce(gcd,(abs(int(vv)) for pp in (WQ,WR) for vv in pp.coeffs()),0)
        WQ=fmpz_poly([int(vv)//cont for vv in WQ.coeffs()]);WR=fmpz_poly([int(vv)//cont for vv in WR.coeffs()])
        WW=(fmpq_poly(WQ),fmpq_poly(WR));UU=(fmpq_poly(QU),fmpq_poly(RU))
        M.contact(WW,fmpq_poly(G),T,h-1)
        require(M.determinant(UU,WW)(w)!=0, 'root_line_repair: M.determinant(UU, WW)(w) != 0')
        raw=[int(x) for pp in (WQ,WR) for x in pp.coeffs()]
        margins={}
        for eta in (1,-1):margins[str(eta)]=[M.stage_form(UU,k,M.grade(UU),True,a,eta)[0],M.stage_form(WW,k,M.grade(WW),True,a,eta)[0]]
        candidates.append({'input_log2':lognorm(v),'alpha_bits':abs(alpha).bit_length(),'beta_bits':abs(beta).bit_length(),
          'output_log2':lognorm(raw),'quotient_content_log2':log2(cont),'margins':margins})
        if len(candidates)>=3:break
    require(len(candidates) == 3, 'three nonparallel actual-root repairs checked')
    out={'k':k,'T':T,'a':a,'full_root_hyperplane_rank':len(rootrows),'root_basis_max_log2':max(lognorm(v) for v in roots),
      'anchor_index':anchor_index,'tested_anchor_contents':contents,'anchor_log2':lognorm(U),'anchor_evaluation_content':str(g),'anchor_primitive_eval_log2':log2(max(abs(x),abs(y),abs(z))//g),
      'zero_evaluating_inputs_before_addition':zero_eval,'polynomial_rank_one_rows_skipped':rankone,'tested_repairs':candidates}
    (OUTPUT/f'root_line_repair_{k}_{a}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out),flush=True)
    return out
if __name__=='__main__':
    for k in map(int,sys.argv[1:] or [4,5]):
        for a in (3,5):run(k,a)
