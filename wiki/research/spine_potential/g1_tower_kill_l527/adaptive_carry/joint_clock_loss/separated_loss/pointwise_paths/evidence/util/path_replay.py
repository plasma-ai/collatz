"""Replay every edge and every prefix of the retained generalized path."""
import json, math
from paths import ASSETS
from checks import require as need
r=json.loads((ASSETS/"slow_clock_path.json").read_text())
need(r['source']==1 and r['growth_constant']==20 and len(r['sequence'])==256,'exact input domain')
m=1; N=0
for i,e in enumerate(r['sequence']):
    D=e['D']; K=e['K']; C=int(e['C']); n,rem=divmod(3**D*m+C,1<<K)
    need(D>=2 and K>=20+3*((i+1).bit_length()-1),'exponents and clock schedule')
    need(rem==0 and min(m,n,C)>0 and math.gcd(m*n*C,6)==1,'positive primitive integer edge')
    need(C**1000<=1<<(951*K),'pointwise rational floor')
    N+=K
    need(n*(1<<N)<=2**20*3**N,'one-source growth at every prefix')
    m=n
need(N==10769 and m.bit_length()==6214,'endpoint clock and height')
print(json.dumps(dict(edges=256,N=N,bank_bits=m.bit_length())))
