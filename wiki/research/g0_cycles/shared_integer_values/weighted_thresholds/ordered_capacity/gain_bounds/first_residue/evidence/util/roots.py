"""Complete 80-bit logarithm interval and exact tail bases."""
from .common import check

L=80
MOD=1<<L
PERIOD=1<<(L-2)
INV3=pow(3,-1,MOD)
INV9POW=[]
p=pow(9,-1,MOD)
for j in range(L-3):
    INV9POW.append(p)
    p=p*p%MOD


def log3(target):
    """Return A in [0,2^78) with 3^A=target mod2^80, or None.

    The order of 9 mod2^80 is 2^77 (LTE). Its subgroup is all 1 mod8.
    The <3> subgroup consists exactly of residues 1 and 3 mod8.
    """
    if target%8 not in (1,3):
        return None
    parity=0 if target%8==1 else 1
    residual=target if parity==0 else target*INV3%MOD
    t=0
    for j,ip in enumerate(INV9POW):
        if residual & (1<<(j+3)):
            t |= 1<<j
            residual=residual*ip%MOD
    check(residual==1,'complete dyadic discrete logarithm')
    A=2*t+parity
    check(pow(3,A,MOD)==target,'root reconstruction')
    return A

def run():
    check(4*260**2*20*52**4<2**48,'valuation tail base')
    check(53**4<2*52**4,'valuation tail monotonicity')
    roots=0;refused=0;minimum=None;argmin=None
    for r in range(1,4096,2):
        if r%3==0:
            continue
        invr=pow(r,-1,MOD)
        for e in range(2,82):
            target=((1-(1 << (e-1)))*invr)%MOD
            A=log3(target)
            if A is None:
                refused+=1;continue
            roots+=1
            check(not 321<=A<=2**48,'root in forbidden intermediate interval')
            if A and (minimum is None or A<minimum):
                minimum=A;argmin=[r,e,A]
    check((roots,refused)==(54562,54638),'all 109200 targets accounted for')
    check(argmin==[1051,72,10037714900447485],'least positive root')
    for A in (1,2,321,1001,2**48,PERIOD-1):
        check(log3(pow(3,A,MOD))==A,'planted exponent is detected')
    return dict(roots=roots,refused=refused,least_positive_root=argmin,modulus=MOD,period=PERIOD)
