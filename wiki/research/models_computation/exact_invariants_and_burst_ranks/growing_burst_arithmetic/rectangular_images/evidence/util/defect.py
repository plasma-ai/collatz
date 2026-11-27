"""Exact finite arithmetic for rectangular affine source images."""
import math
import random
import time
from fractions import Fraction as F
from functools import reduce
from flint import fmpz_mat, fmpq, fmpq_poly, ctx
from .native import evaluate, v2
ctx.threads = 1

def trial(t, seed, expensive=False, supplied_block=None):
    started = time.monotonic()
    rng = random.Random(seed)
    block = supplied_block if supplied_block is not None else [rng.randrange(2) for _ in range(t)]
    if len(block)!=t or any(z not in (0,1) for z in block):
        raise ValueError("invalid binary period")
    f = fmpq_poly(block)
    modulus = fmpq_poly([-1]+[0]*(t-1)+[1])
    g, inv, _ = f.xgcd(modulus)
    if g.degree() != 0:
        return {"period": t, "seed": seed, "singular": True}
    inv = inv / g[0]
    den = math.lcm(*(int(c.denominator) for c in inv))
    if (f*inv) % modulus != fmpq_poly([1]):
        raise ArithmeticError("wrong circulant inverse")
    # h=1,...,t and j=0,...,2t.  All entries periodic except (h,j)=(t,2t).
    eps = [block[j % t] for j in range(3*t+1)]
    eps[3*t] = 1-eps[3*t]
    n, T = 2*t, 3*t+1
    lam = F(128,243)
    # Original coefficient order is the reverse of the Hankel columns.
    for h in range(1,t+1):
        if eps[n+h-1] != eps[n+h-t-1]:
            raise ArithmeticError("cheap periodic row lost")
    pp, qq = lam*(1-lam**t), lam*evaluate(block,lam)
    aa, bb = -3105*(1 if eps[0] else 2)*pp, -918*pp-115*qq
    clear = math.lcm(aa.denominator, bb.denominator)
    ai, bi = int(clear*aa), int(clear*bb)
    content = math.gcd(ai,bi)
    cert = 7*T-v2(content)
    hp = (abs(ai)+abs(bi))//content
    cheap=(ai//content,bi//content,cert)
    if aa*bb <= 0:
        raise ArithmeticError("periodic row does not exclude positive roots")
    cheap_root = float(-bb/aa)
    extra = {}
    if t == 10007 and supplied_block is not None:
        if den.bit_length() != 52344 or den % 3 == 0:
            raise ArithmeticError("retained inverse denominator size or native prime")
        if not 16000*(n+1)*243**n*(1 << 52343) > (1 << (7*T)):
            raise ArithmeticError("coefficient budget obstruction")
        if not cert >= 130842 or not (hp << 130842) < (1 << cert):
            raise ArithmeticError("cheap signed row gain is not above 130842")
    if expensive:
        # A required independent direction, with p_0=D.  Its cyclic
        # convolution is -delta*D, so the single defect cancels exactly.
        delta = 1-2*block[0]
        x = fmpq(128,243)
        # Evaluation avoids multiplying two degree-t polynomials with large
        # coefficients.  f*inv=1 mod (z^t-1) was checked above.  It implies
        # P=-delta*D*inv-(D+delta*D*inv[0])*(z^t-1), P(0)=D, and
        # Q=P*f/(1-z^t)+delta*D*z^(3t)/(1-z^t) at x.
        inv0 = inv[0]*den
        if int(inv0.denominator)!=1:
            raise ArithmeticError("inverse denominator was not cleared")
        pval = -delta*den*inv(x)-(den+delta*int(inv0))*(x**t-1)
        qval = (pval*f(x)+delta*den*x**(3*t))/(1-x**t)
        # Q really has degree at most 2t and denominators only from x.
        if 243**(2*t) % int(qval.denominator):
            raise ArithmeticError("periodic quotient denominator failed")
        aa = -3105*(1 if eps[0] else 2)*pval
        bb = -918*pval-115*qval
        dc = math.lcm(int(aa.denominator),int(bb.denominator))
        ai,bi = int(aa*dc),int(bb*dc)
        gc = math.gcd(ai,bi)
        hc = (abs(ai)+abs(bi))//gc
        cc = 7*T-v2(gc)
        extra = {"missing_direction_gain":cc-math.log2(hc),
                 "missing_direction_height_bits":hc.bit_length(),
                 "missing_direction_same_sign":ai*bi>0,
                 "missing_direction_odd_content_bits":(gc>>v2(gc)).bit_length()}
        # Reduce the two actual affine outputs, retaining a common exact
        # certificate.  This pays the image, not the polynomial coefficients.
        C=max(0,cheap[2],cc)
        v0=[cheap[0] << (C-cheap[2]),cheap[1] << (C-cheap[2])]
        v1=[(ai//gc) << (C-cc),(bi//gc) << (C-cc)]
        det0=v0[0]*v1[1]-v0[1]*v1[0]
        if not det0:
            raise ArithmeticError("missing direction has no independent image")
        iterations=0
        while True:
            norm0=sum(z*z for z in v0)
            norm1=sum(z*z for z in v1)
            if norm1<norm0:
                v0,v1=v1,v0
                norm0=norm1
            dot=sum(z*w for z,w in zip(v0,v1))
            nearest=(2*dot+norm0)//(2*norm0)
            if not nearest:
                break
            v1=[w-nearest*z for z,w in zip(v0,v1)]
            iterations+=1
        if abs(v0[0]*v1[1]-v0[1]*v1[0])!=abs(det0):
            raise ArithmeticError("image reduction changed the lattice")
        gains=[]
        for rr in (v0,v1):
            gg=math.gcd(*rr)
            hh=sum(map(abs,rr))//gg
            paid = C-v2(gg)
            if t == 10007 and supplied_block is not None and not (paid >= 26959 and (hh << 26959) < (1 << paid)):
                raise ArithmeticError("retained reduced image gain is not above 26959")
            gains.append(paid-math.log2(hh))
        extra.update({"reduced_image_gains":gains,
                      "image_reduction_iterations":iterations,
                      "image_determinant_bits":abs(det0).bit_length()})
    return {"period":t,"degree":n,"seed":seed,"singular":False,
            "necessary_spanning_coefficient_bits":den.bit_length(),
            "necessary_bits_per_degree":math.log2(den)/n,
            "cheap_row_gain":cert-math.log2(hp),
            "cheap_row_root":cheap_root,
            "seconds":round(time.monotonic()-started,3), **extra}
