"""Direct two-word verification of the fixed-original late merger, no profile code."""
from pathlib import Path
import json
from core import T,need
from runtime import OUT
data=json.loads((OUT/'symbolic_source.json').read_text())
late=json.loads((OUT/'actual_late.json').read_text())
N,A,j=data['N'],data['A'],data['j']
W=('11110000'*41)[:326]+'101'*100+'0000100000000'+late['bits']
L=len(W);need(L==902,'whole meeting length')

def native_map(x,L):
    a,b,h=1,0,1;w=''
    for _ in range(L):
        p=x&1;w+=str(p)
        if p:a,b=3*a,3*b+h
        h*=2;x=T(x)
    return (a,b,h,w)

mod=1<<L
source=native_map((pow(3,A,mod)-10)%mod,L)
need(source[3]==W,'actual original word, independently reconstructed')
certs=[]
for d in (3,31):
    donor=native_map((pow(3,A+d,mod)-1)%mod,L)
    a,b,h,w=source;c,e,g,v=donor
    need(a==3**d*c and b-10*a==e-c and h==g,'formal affine merger identity')
    need(N>=30 and A+d<=N-2,'donor price via R>2^(N-2)')
    certs.append(dict(offset=d,donor_word=v,source_odds=W.count('1'),
                      donor_odds=v.count('1'),source_head_clock_add=36+L,
                      donor_head_clock_add=d+L,
                      coefficient=a,source_carry=b,donor_carry=e))
# Original integrality, canonical price, and finite word progression.
Knum=(pow(2,N+6,3**24)+17)%(3**24)
need(Knum%(3**23)==0,'K integer on original exponent progression')
Rmod3=((2**30)*(Knum//3**23)-4)%3
need(Rmod3!=0,'original canonical rank')
period=1<<(L-4)
DA=125524238436
need(pow(3,DA*period,mod)==1,'entire native word persists on j progression')
need(j<period,'fixed original is retained least j of this word progression')
out=dict(N=N,A=A,j=j,j_period=period,length=L,source_word=W,
          canonical_R_mod3=Rmod3,certificates=certs)
(OUT/'late_certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'length':L,'j_period_exponent':L-4,'R_mod3':Rmod3,
 'certificates':[{k:v for k,v in c.items() if k not in ('donor_word','coefficient','source_carry','donor_carry')} for c in certs]},indent=2))
