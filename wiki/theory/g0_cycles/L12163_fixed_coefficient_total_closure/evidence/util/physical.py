"""Exact symbolic coefficients of the all-label physical-copy construction."""
from fractions import Fraction as F
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
THEORY=HERE.parents[2]
from shadow import f,rho,delta


from support import need


def run():
    row=json.loads((THEORY/'L11060_anticycle_conductor_resonance/evidence/assets/template.json').read_text())
    h=[x[0] for x in row['states']]
    ell=[max(-x,0) for x in h];rr=[max(x,0) for x in h]
    left=[a+ell[i+1]-ell[i] for i,a in enumerate(row['alpha'])]
    right=[a+rr[i+1]-rr[i] for i,a in enumerate(row['alpha'])]
    p=[left[-13:],right[-13:]]
    q=[right[:8],left[:8]]
    H=23335966605312;M=3**21;G=1004872583
    gamma=F(H,M);ys=[27781,29287]
    ds=[delta(H,Y) for Y in ys]
    need(gamma==F(53*2**26,3**13),'Physical inverse coefficient')
    for i in range(2):
        c=sum(p[i]);b=sum(q[i])
        need(c+b==36 and len(p[i])+len(q[i])==21,'Fixed block totals')
        need(ds[i]==-F(2**c+rho(p[i]),3**13),'Inverse source prefix')
        need(2**c*(rho(q[i])-3**8)==gamma*G+2**36*ds[1-i],'All-label forcing coefficient')
        # The 3^l coefficient is -3^21 delta_i by the prefix identity;
        # the displayed equality pays its 2^l coefficient. Thus every l.
        for l in (0,1,4,8,100):
            yp,w=f(H,ys[i],l)
            need(yp==ys[1-i] and w==p[i]+[1]*l+q[i],'Forced word agrees with symbolic family')
    # The explicit occupied changed-forcing source is a calibrated control.
    w=p[0]+[1]*4+q[0]+p[1]+[1]*4+q[1]
    src=row['source_word'];rotation=37
    need(w==src[rotation:]+src[:rotation],'Exactly the physical source rotation')
    for i in range(2):
        need(gamma*F(16,251)+ds[i]==F(ys[i],251),'Forcing-251 admission remains rational')
    # A positive resonant word with one long block and an arbitrary long
    # even four-run can retain all four simple conductor-unit residues.
    R=1398020;primes=[11,13,191,36791]
    for j0 in range(1,1000,2):
        if all(j0%p and (pow(2,40*j0+R,p*p)-pow(3,25*j0+R,p*p))%(p*p) for p in primes):
            break
    else:raise ArithmeticError('No calibrated conductor class')
    for p in primes:
        D=(pow(2,40*j0+R,p*p)-pow(3,25*j0+R,p*p))%(p*p)
        need(D%p==0 and D!=0 and j0%p!=0,'Simple conductor and phase-sum unit')
    # Increasing J by 2*g_* preserves all these conditions. Positivity
    # holds eventually since 2^40>3^25. The full ordinary S is not asserted.
    out=dict(H=H,gamma=str(gamma),deltas=[str(x) for x in ds],prefixes=p,suffixes=q,
             occupied_control_rotation=rotation,resonant_J_class=j0,resonant_J_modulus=2*G)
    return out
