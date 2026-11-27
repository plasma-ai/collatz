"""Separate exact verification of the phase10 / offset-4 whole-guard payer."""
from pathlib import Path
from fractions import Fraction as F
import json,sys

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
ASSETS=HERE.parent/'assets'
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE.parent.parent/'source_selected/util'))
from check_frontier import lift_target,nmod

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

def coeff(w):
    a,b,d=1,0,1
    for bit in w:
        if bit=='O':a,b=3*a,3*b+d
        d*=2
    return a,b,d

def native(x,w):
    for bit in w:
        need(x%2==(bit=='O'),'native terminal parity')
        x=(3*x+1)//2 if bit=='O' else x//2
    return x

def v3(x):
    need(x!=0,'nonzero')
    r=0
    while x%3==0:x//=3;r+=1
    return r

hit=json.loads((ASSETS/'long_words.json').read_text())
sw,dw=hit['source_word'],hit['donor_word']
a,b,d=coeff(sw);aa,bb,dd=coeff(dw)
constant=b-10*a
need(d==dd==2**61 and aa==a*3**4,'full leading match')
need(constant==bb-10*aa,'full signed constant match')
need(constant==hit['terminal_constant'],'retained exact terminal constant')
need(sw.count('O')==32 and dw.count('O')==36,'odd counts')
N0,P,D,C=181549864782,188286357654,3**23,452462283127
need(pow(2,N0+36,3**24)==C%(3**24) and pow(2,P,3**24)==1,'whole original integral progression')
need(N0%2==0 and P%2==0 and v3(N0)==3 and v3(P)==23,'entire progression ternary depth')
need(2**37>D and F(C,D)<5,'original rank lower bound')
DA=2*P//3
need(pow(3,DA,32)==17,'exact exponent isometry base')
need(pow(3,2*N0//3+2,2**61)==2022413263164742297,'exact terminal guard residue')
cases=[]
for K in (6,8,16,32,64,128,256):
    jt,mt=lift_target(27+3**K,K+1)
    j=2**57*(jt*pow(2**57,-1,mt)%mt)
    N=N0+P*j;A=2*N//3+2
    need(nmod(j,K+1)==27+3**K,'arbitrary original anchor debt')
    need(j%2**57==0 and v3(N-6)==1,'whole new payer guard and rank normalization')
    native((pow(3,A,2**61)-10)%2**61,sw)
    native((pow(3,A-4,2**61)-10)%2**61,dw)
    need((N-4)-2>0 and N%3==0,'long negative-cycle entrance')
    need(F(2,9)<1,'Q<2^(N-3)<R')
    cases.append({'K':K,'j':j,'source_head_clock':N+97,'donor_head_clock':N+59})

# Literal compressed entrances at ordinary manageable exponents with v3(N)=3.
entrances=[]
for N in (54,108,216,270,432):
    need(v3(N)==3 and N%2==0,'test exponent')
    A=2*N//3+2;k=N//3-2
    Q=(2**(N-2)-16)//9
    need(9*Q==2**(N-2)-16 and Q>0 and Q%3 and Q%16==0 and Q%32==16,'canonical v2=4')
    x=Q-1;word='OO'+'OOE'*k+'OO'
    for bit in word:
        need(x%2==(bit=='O'),'literal donor entrance')
        x=(3*x+1)//2 if bit=='O' else x//2
    need(x==3**(A-4)-10 and len(word)==N-2,'exact donor endpoint and clock')
    entrances.append(N)
out={'source_word':sw,'donor_word':dw,'terminal_constant':constant,
     'source_shadow':str(F(constant,2**61)),
     'below_power_shadow_floor':constant < -2**61,
     'guard':'j=0 mod2^57','donor_rank':'(2^(N-2)-16)/9','canonical_v2':4,
     'source_head_clock':'N+97','donor_head_clock':'N+59',
     'source_terminal_clock':61,'donor_after_maximal_initial_O_clock':'N+55',
     'source_odds':32,'donor_terminal_odds':36,'crt_cases':cases,
     'literal_small_entrances':entrances,
     'scope':'whole stated cylinder original-price merger; no all-j supplier'}
(OUT/'verified_phase.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('source_word','donor_word','crt_cases')},indent=2))
