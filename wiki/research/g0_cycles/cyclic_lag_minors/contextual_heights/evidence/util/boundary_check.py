"""Recheck Theorem G thresholds without a floating-point error bound."""
from fractions import Fraction as F
from pathlib import Path
import json
import math

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT


def require(ok,detail):
    if not ok:
        raise AssertionError(detail)


def log_piece(x,n=120):
    s=2*sum((x**(2*j+1)/ (2*j+1) for j in range(n)),F(0))
    return s,s+2*x**(2*n+1)/((2*n+1)*(1-x*x))


def main():
    l2,h2=log_piece(F(1,3)); l32,h32=log_piece(F(1,5))
    l3,h3=l2+l32,h2+h32
    al,ah=l2/h3,h2/l3
    c,c0,ln2,ln3=F(158497,100000),F(158496,100000),F(6932,10000),F(10986,10000)
    require(h3/l2<c and l3/h2>c0 and h2<ln2 and l3>ln3,'rounded constants')
    conv=json.loads((INPUTS/'convergents.json').read_text())['convergents']
    byq={int(row['q']):int(row['u']) for row in conv}
    specs=[(22,13,485),(24,20,1054),(33,101,24727),(36,145,50508),
           (41,356,301994),(53,2680,17087915),(60,5984,85137581),
           (64,16280,630138897),(72,66266,10439860591),
           (88,708570,1193652440098),(104,16954134,683381996816440),
           (124,514819365,630118245525664765),(144,11708437012,325919355854421968365)]
    out=[]
    for r,d,q in specs:
        u=byq[q]
        require(q>0 and math.gcd(u,q)==1,'reduced rational grid input')
        A0=c0*2**r
        eps=F(r+2)*ln2/(A0*ln3)
        error=max(abs(q*q*(al-eps)-u*q),abs(q*q*ah-u*q))
        lead=1-F(3)*c*d*d/(2*q)
        lhs=A0*lead
        rhs=d*(c*q+18436+7*(r+2))
        require(error<1,'grid approximation at threshold')
        require(lead>0 and lhs>rhs and rhs>7*d,'height margin and dyadic propagation')
        out.append({'r':r,'d':d,'u':u,'q':q,'grid_error_bound':str(error),
                    'grid_error_display':float(error),'height_ratio':str(lhs/rhs),
                    'height_ratio_display':float(lhs/rhs)})
        print(r,d,q,float(error),float(lhs/rhs),flush=True)
    # Elementary nearest-unit construction used in the proposed noncoprime
    # extension. These are the fixed existing noncoprime totals only.
    noncoprime=[]
    for A,K in [(20,12),(32,20),(130,82),(970,612)]:
        p=K
        while math.gcd(A,p)!=1:
            p+=1
        noncoprime.append({'A':A,'K':K,'p':p,'distance':p-K})
    (HERE/'boundary_check.json').write_text(json.dumps({'thresholds':out,'noncoprime_units':noncoprime},indent=2))


if __name__=='__main__':
    main()
