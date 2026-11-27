"""Exact finite arithmetic for rectangular affine source images."""
import math
import random
import time
from fractions import Fraction as F
from functools import reduce
from flint import fmpz_mat, fmpq, fmpq_poly, ctx
from .native import setup, words, v2, actual, source
ctx.threads = 1

def reduce_images(v0,v1,C,V):
    original=v0[0]*v1[1]-v0[1]*v1[0]
    iterations=0
    while True:
        n0=sum(z*z for z in v0)
        n1=sum(z*z for z in v1)
        if n1<n0:
            v0,v1=v1,v0
            n0=n1
        dot=sum(x*y for x,y in zip(v0,v1))
        nearest=(2*dot+n0)//(2*n0)
        if not nearest:
            break
        v1=[y-nearest*x for x,y in zip(v0,v1)]
        iterations+=1
    if abs(v0[0]*v1[1]-v0[1]*v1[0])!=abs(original):
        raise ArithmeticError("image lattice changed under reduction")
    gains=[]
    zeros=0
    scaled=[]
    for rr in (v0,v1):
        gg=math.gcd(*rr)
        two=v2(gg)
        aa,bb=[z//gg for z in rr]
        val=aa*V+bb
        cert=C-two
        if val and (v2(val)<cert or (cert>=0 and (1<<cert)>(abs(aa)+abs(bb))*V)):
            raise ArithmeticError("reduced native row price")
        gains.append(cert-math.log2(abs(aa)+abs(bb)))
        zeros+=val==0
        scaled.append([z//(gg>>two) for z in rr])
    (a,b),(c,d)=scaled
    coeff=[b*b+d*d,2*(a*b+c*d),a*a+c*c]
    value=coeff[0]+coeff[1]*V+coeff[2]*V*V
    if value<=0 or v2(value)<2*C:
        raise ArithmeticError("reduced positive quadratic")
    content=reduce(math.gcd,coeff)
    gq=2*C-v2(content)-math.log2(sum(map(abs,coeff))//content)
    largest_height = max(sum(map(abs, row)) for row in scaled)
    if sum(map(abs, coeff)) > 2*largest_height*largest_height:
        raise ArithmeticError("reduced quadratic lost its paid gain")
    return {"gains":gains,"min_gain":min(gains),"source_zero_rows":zeros,
            "quadratic_gain":gq,"iterations":iterations}

def trial(word, V, n, t, q=3, carry=1):
    started=time.monotonic()
    T=n+t+1
    a,K,Qs,_,TT=setup(word,q)
    qs=[F(carry*z,q**K[TT]) for z in Qs]
    lam=F(128,q**5)
    d=[(qs[2*j+2]-qs[2*j])/lam**j for j in range(T)]
    mat=[]
    for h in range(1,t+1):
        rr=[d[n+h-i] for i in range(n+1)]
        den=math.lcm(*(z.denominator for z in rr))
        zz=[int(z*den) for z in rr]
        content=reduce(math.gcd,zz)
        mat.append([z//content for z in zz])
    rank=fmpz_mat(mat).rank()
    bits=max(abs(z).bit_length() for rr in mat for z in rr)
    penalty=1 << (4*n+2*bits)
    red=fmpz_mat([[int(i==j) for j in range(n+1)]+[penalty*mat[j][i] for j in range(t)] for i in range(n+1)]).lll()
    rows=[]
    kernel_count=zero=0
    for rr in red.tolist():
        rr=list(map(int,rr))
        if any(rr[n+1:]):
            continue
        kernel_count+=1
        p=rr[:n+1]
        if any(sum(x*y for x,y in zip(p,row)) for row in mat):
            raise ArithmeticError("bad kernel vector")
        A=sum(p[i]*lam**i for i in range(n+1))
        B=sum(p[i]*lam**i*qs[2*(T-i)] for i in range(n+1))
        if not A and not B:
            zero+=1
            continue
        den=math.lcm(A.denominator,B.denominator)
        aa,bb=int(A*den),int(B*den)
        g=math.gcd(aa,bb)
        aa,bb=aa//g,bb//g
        cert=min(v2(p[i])+7*i+a[2*(T-i)] for i in range(n+1) if p[i])+v2(den)-v2(g)
        val=aa*V+bb
        if val and v2(val)<cert:
            raise ArithmeticError("native row valuation")
        if val and cert>=0 and (1<<cert)>(abs(aa)+abs(bb))*V:
            raise ArithmeticError("native row height")
        rows.append((cert-math.log2(abs(aa)+abs(bb)),cert,aa,bb,val==0))
    if kernel_count!=n+1-rank:
        raise ArithmeticError("incomplete rational kernel")
    rows.sort(reverse=True)
    pair=None
    if rows:
        first=rows[0]
        for second in rows[1:]:
            if first[2]*second[3]!=first[3]*second[2]:
                pair=(first,second)
                break
    quadratic=None
    image_lattice=None
    reduced_images=None
    if pair:
        C=max(0,pair[0][1],pair[1][1])
        aa,bb,cc,dd=[z for rr in pair for z in (rr[2] << (C-rr[1]),rr[3] << (C-rr[1]))]
        coeff=[bb*bb+dd*dd,2*(aa*bb+cc*dd),aa*aa+cc*cc]
        val=coeff[0]+coeff[1]*V+coeff[2]*V*V
        height=sum(map(abs,coeff))
        hmax=max(abs(aa)+abs(bb),abs(cc)+abs(dd))
        if val<=0 or v2(val)<2*C or height>2*hmax*hmax or val>height*V*V:
            raise ArithmeticError("positive quadratic price")
        g=reduce(math.gcd,coeff)
        cert=2*C-v2(g)
        primitive_h=height//g
        quadratic={"min_row_gain":min(rr[0] for rr in pair),
                   "quadratic_gain":cert-math.log2(primitive_h),
                   "guaranteed_quadratic_gain":2*min(rr[0] for rr in pair)-1,
                   "source_zero_rows_in_pair":sum(rr[4] for rr in pair)}
        reduced_images=reduce_images([aa,bb],[cc,dd],C,V)
        common=max(0,*(rr[1] for rr in rows))
        aligned=[(rr[2] << (common-rr[1]),rr[3] << (common-rr[1])) for rr in rows]
        determinant=0
        for i,(a0,b0) in enumerate(aligned):
            for a1,b1 in aligned[i+1:]:
                determinant=math.gcd(determinant,a0*b1-a1*b0)
        projection=reduce(math.gcd,(a0*V+b0 for a0,b0 in aligned))
        if determinant<=0 or projection<=0 or determinant%projection or v2(determinant)<common:
            raise ArithmeticError("aligned image lattice index")
        native_step=determinant//projection
        image_lattice={"common_cert":common,"determinant_bits":determinant.bit_length(),
                       "determinant_two_order":v2(determinant),
                       "determinant_odd_bits":(determinant>>v2(determinant)).bit_length(),
                       "native_zero_step_bits":native_step.bit_length(),
                       "full_native_congruence_lattice":determinant==(1<<common)}
    # The new image-rank implication is checked without using a source.
    u=[qs[2*j+2]-qs[2*j] for j in range(T)]
    hankel=[[u[1+i+j] for j in range(t+1)] for i in range(t+1)]
    from flint import fmpq_mat
    hd=fmpq_mat([[str(z) for z in rr] for rr in hankel]).det()
    if hd and pair is None:
        raise ArithmeticError("increment determinant did not force image rank two")
    positive=[rr[0] for rr in rows if rr[2]*rr[3]>=0]
    return {"n":n,"t":t,"rank":rank,"kernel_dimension":kernel_count,
            "zero_polynomials":zero,"source_zero":sum(rr[4] for rr in rows),
            "image_rank":2 if pair else int(bool(rows)),
            "increment_minor_nonzero":bool(hd),
            "min_full_span_gain":min((rr[0] for rr in rows),default=None),
            "best_positive_row_gain":max(positive,default=None),
            "quadratic":quadratic,"image_lattice":image_lattice,
            "reduced_images":reduced_images,
            "seconds":round(time.monotonic()-started,3)}
