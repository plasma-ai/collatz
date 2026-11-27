"""Separate replay of the late unchanged-price certificate; no coverage inference."""
from pathlib import Path
import json
from fractions import Fraction as F
import sys

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
SRC=HERE.parent.parent/'source_selected/util'
sys.path.insert(0,str(SRC))
from check_frontier import lift_target,nmod

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

row=json.loads((HERE.parent/'assets/power_words.json').read_text())
sw,dw=row['source_word'],row['donor_word']
need(len(sw)==len(dw)==180,'word lengths')

def coeff(word):
    a,b,d=1,0,1
    for bit in word:
        if bit=='O':a,b=3*a,3*b+d
        else:need(bit=='E','letter')
        d*=2
    return a,b,d

as_,bs,ds=coeff(sw);ad,bd,dd=coeff(dw)
need(ad==as_*3**9 and ds==dd,'leading match')
constant=bs-10*as_
need(constant==bd-ad,'full constant match')
need(sw.count('O')==87 and dw.count('O')==96,'odd counts')

def native(x,w):
    for bit in w:
        need((x&1)==(bit=='O'),'literal native word')
        x=(3*x+1)//2 if bit=='O' else x//2
    return x

N0,P=181549864782,188286357654
D0,C0=3**23,452462283127
N=lambda j:N0+P*j
A=lambda j:2*N(j)//3+2
DA=2*P//3
need((pow(3,DA,2**5)-1)%2**5==16,'exact v2(3^DA-1)=4')
cases=[]
for K in (6,8,16,32,64,128,256):
    j3,mod=lift_target(27+3**K,K+1)
    j=1+2**222*((j3-1)*pow(2**222,-1,mod)%mod)
    need(nmod(j,K+1)==27+3**K,'original CRT depth')
    need(j%2**176==1,'new guard contains original family')
    y=pow(3,A(j),2**200)
    dy=pow(3,A(j)-9,2**200)
    left=native((y-10)%2**200,sw)
    right=native((dy-1)%2**200,dw)
    need((left-right)%2**20==0,'literal endpoints congruent')
    need(A(j)-9>0 and A(j)-9<N(j)-3,'canonical price via R>2^(N-3)')
    need(A(j)>abs(constant).bit_length()+10,'strict endpoint positivity')
    need(2**37>D0 and F(C0,D0)<5,'original lower bound constants')
    cases.append(dict(K=K,j=j,source_clock=N(j)+216,donor_clock=A(j)+171,
        donor_rank_exponent=A(j)-9))
for r in (0,1,2,3,17,255):
    j=1+2**176*r
    need(native((pow(3,A(j),2**180)-10)%2**180,sw) is not None,'whole binary guard source')
    native((pow(3,A(j)-9,2**180)-1)%2**180,dw)

# Check the compressed entrance independently as a rational affine identity.
w0='OOE'*10+'EOOO'
a,b,d=coeff(w0)
need(a==D0 and d==2**34,'original entrance coefficients')
need(b-C0==-5*d,'original entrance constant')
need(F(a*2**36,D0*d)==4,'original entrance leading term')
out=dict(terminal_clock=180,offset=-9,source_word=sw,donor_word=dw,
    constant=constant,source_odds=87,donor_odds=96,
    source_clock='N+216',donor_clock='A+171',donor_rank='2^(A-9)',
    j_guard='j=1 mod 2^176',crt_cases=cases,
    scope='entire stated guard and hence all contrary K cylinders; no all-j supplier')
(OUT/'verified_terminal.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('source_word','donor_word','crt_cases')}|{'crt_cases':len(cases)},indent=2))
