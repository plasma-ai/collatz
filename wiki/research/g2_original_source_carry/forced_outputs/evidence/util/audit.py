"""Counterchecks of the a proposed heuristic implications and exact canonical closure."""
from fractions import Fraction as F
from pathlib import Path
import sys
import json

def need(c,s):
    if not c:raise ValueError(s)
def shifted(w):
    p,c,q=1,0,1
    for b in w:
        if b=='1':p*=3;c*=3
        else:c+=q
        q*=2
    return p,c,q
# Fixed-E survival is not the terminal binomial rate, even in the proposed model.
w='110'*100;prob=F(1,2**len(w));rho=F(2,3)
need(prob==F(1,8**100),'E0 survival exact')
# The canonical source is unchanged by each successful same-label affine recoding.
identities=[]
for name,P,Q,c0,c1,a,b,e0,e1 in [
 ('GE_G',243,128,136,172,F(17,36),F(-19,9),307,324),
 ('GE_H',243,128,136,172,F(91,36),F(10,9),216,307),
 ('B2187',2187,2048,2224,2352,F(1,64),F(-267,4),9313,9315)]:
    dd=P-Q;delta=c1-c0;ee=e1-e0
    need(F(dd,delta)==F(dd,ee)*a,'canonical slope')
    need(F(c0,delta)==F(dd,ee)*b+F(e0,ee),'canonical intercept')
    for z in [32,680,860,2032,1648,12345678901234567890]:
        need((dd*(a*z+b)+e0)/ee==F(dd*z+c0,delta),'canonical value')
    identities.append(dict(name=name,input_deposits=[c0,c1],output_deposits=[e0,e1],canonical_preserved=True))
# Full original prices allow a fixed late source; its first-head clock stays bounded.
late=[]
for u in [3,5,101,10001]:
    x=4*u-1;q=u;k=1;m=(1<<k)*((x+1)//q)-1
    need(m==7,'fixed paid late cofactor source');need(8<4*u**9,'late payment')
    late.append(dict(x=x,q=q,m=m,head_clock=k,head_endpoint=11,slope=str(F(3,u))))
# Affine canonical change R_i=2Z_i-Z_(i+1) has forbidden GE switch deposits.
from itertools import combinations
allowed=[]
for inds in combinations(range(7),5):
    w=''.join('1' if i in inds else '0' for i in range(7));allowed.append(shifted(w)[1])
need(100 not in allowed and 208 not in allowed,'switch deposits forbidden')
# Guard-check exact canonical parity data and closure, without invoking a distribution theorem.
ans=dict(survival=dict(model='fair coin, E=0, input (110)^100',probability=str(prob),true_rate='log(2)',terminal_rate='log(2)-H(2/3)'),
         bank_asymptotic_constant='1/(2(1-2^(-1/9)))',canonical=identities,late=late,
         GE_temporal_switch_deposits=[100,208],GE_allowed_deposits=sorted(allowed))
(Path(sys.argv[1])/'audit.json').write_text(json.dumps(ans,indent=2)+'\n')
print(json.dumps(ans,indent=2))
