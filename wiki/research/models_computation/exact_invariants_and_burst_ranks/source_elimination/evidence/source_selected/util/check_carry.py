"""Separate exact replay of guarded carry certificates; author evidence only."""
from pathlib import Path
from fractions import Fraction
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent/'output'
DATA=json.loads((ROOT/'carry_tests.json').read_text())
N0,P,C,D0=181549864782,188286357654,452462283127,3**23
CHECKS=0


def check(ok,label):
    global CHECKS
    CHECKS+=1
    if not ok:raise RuntimeError(label)


def source_mod(j,mod):
    num=(2**36*pow(2,N0+P*j,D0*mod)-C)%(D0*mod)
    check(num%D0==0,'source ordinary integer')
    return num//D0


def inverse_coeff(word):
    p,c,d=2,2,1
    for l in word:
        if l=='E':p,c=2*p,2*c-d
        else:p,c,d=2*p,2*c,3*d
    return p,c,d


def forward_coeff(word):
    a,b,d=1,0,1
    for l in word:
        if l=='O':a,b=3*a,3*b+d
        d*=2
    return a,b,d


def forward_native(x,word):
    for l in word:
        check((x%2==1)==(l=='O'),'literal forward parity')
        x=(3*x+1)//2 if l=='O' else x//2


for r in DATA['branches']:
    j,w=r['j'],r['word']
    p,c,d=inverse_coeff(w)
    q_num=p*source_mod(j,6*d)+c
    check(q_num%d==0,'whole donor divisor')
    check(q_num//d%2==0 and q_num//d%3!=0,'canonical donor')
    check(0<p<d and 0<c<d,'positive strict original price')
    check(Fraction(p,d)==Fraction(r['gain']) and
          Fraction(c,d)==Fraction(r['carry']),'recorded exact price')
    donor=w[::-1]+'OOOEE'
    check(len(donor)==r['donor_clock'],'canonical donor clock')
    mod=2**len(donor)
    nn=source_mod(j,d*mod)
    qq=(p*nn+c)//d
    check((p*nn+c)%d==0,'binary donor exact division')
    forward_native((qq-1)%mod,donor)
    forward_native(source_mod(j,16),'OOEO')
    a,b,dd=forward_coeff(donor)
    check(16*a*p==27*d*dd and
          16*(a*(c-d)+b*d)==23*d*dd,'literal two-clock identity')

# Independent complete-orbit exclusion, with no inference from finite
# inverse search. Every positive head below55 finishes without visiting55.
unions={}
for start in range(1,55):
    x=start;seen=set();clock=0
    while x not in seen:
        seen.add(x)
        check(x!=55,'minimal ancestor55')
        if start<27:unions.setdefault(x,[]).append((start,clock))
        x=(3*x+1)//2 if x%2 else x//2
        clock+=1
    check(seen.issuperset({1,2}),'complete small orbit reaches positive cycle')
x=27
for clock in range(59):
    check(x not in unions,'no cheaper positive donor at earlier source clock')
    x=(3*x+1)//2 if x%2 else x//2
check(x==23,'first later common state')
check((3*15+1)//2==x,'canonical rank16 at donor clock1')

# Partial normalization drops a retained native branch.
old=json.loads((ROOT/'frontier_validation.json').read_text())
corpus=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
inputs=json.loads((corpus/'wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/assets/native_inputs.json').read_text())
j=inputs['ee_j']
prefix='EOEOOO'
p,c,d=inverse_coeff(prefix)
numer=p*source_mod(j,9*d)+c
check(numer%(3*d)==0 and numer%(9*d)!=0,'one remaining native O at partial stop')
full='EO'*2+'OOEEOOEOOOOO'
check(full.startswith(prefix+'E'),'known payer takes E before that O')
p,c,d=inverse_coeff(full)
check(Fraction(p,d)==Fraction(131072,177147) and
      Fraction(c,d)==Fraction(-11808,177147),'retained signed payer')
nn=source_mod(j,6*d)
check((p*nn+c)%d==0 and ((p*nn+c)//d)%6 in (2,4),'canonical signed payer')
check(p<d and c<0,'signed payer original price on positive n')

# Mixed-adic actual family: fixed coarse (k,t), unbounded local anchor
# reserve, yet a uniformly bounded late terminal word.
late=DATA['late_crt']
sw,dw=late['source_word'],late['donor_word']
aa,b,dd=forward_coeff(sw)
ap,bp,dp=forward_coeff(dw)
check(aa*27==ap and b-10*aa==bp-ap,'late formal identity')
check(dd==dp==2**226,'late same terminal clock')
check(2**37>3**23,'original rank lower bound leading constant')
for r in late['rows']:
    j,K,N,A=r['j'],r['K'],r['N'],r['A']
    check(source_mod(j,3**(K+1))==27+3**K,'actual anchor depth')
    check(j%2**222==0,'actual late binary guard')
    check(A==(2*N)//3+2 and N%3==0,'compressed source block count')
    forward_native((pow(3,A,2**226)-10)%2**226,sw)
    forward_native((pow(3,A-3,2**226)-1)%2**226,dw)
    check(r['source_clock']==N+262 and r['canonical_donor_clock']==A+223,
          'canonical original clocks retained')
    e=r['minimum_inverse_E']
    check(2**(e+K)>=3**K>2**(e-1+K),'exact inverse E floor')
    check(A-3<N-3 and N>6,'strict canonical price')

for r in late['uncovered']:
    j,K=r['j'],r['K']
    check(source_mod(j,3**(K+1))==27+3**K,'actual uncovered anchor depth')
    check(j%2**222==1 and j%2==1,'neither retained late guard')
    unit=source_mod(j,3**7)//27
    check((16*64*unit+11)%27==9,'actual t0 valuation exactly2')
    check((64*unit+1)%3==2,'original pump t0')
    check(2**(2+4+6)>3**(2+3),'new t0 candidate leading factor exceeds1')

out=dict(checks=CHECKS,branches=len(DATA['branches']),crt_cases=len(late['rows']),
         explicit_uncovered_cases=len(late['uncovered']),
         ordinary_no_pay_through_source_clock=58,
         partial_normalization_counterexample_prefix=prefix,
         status='PASS; author replay, no independent verification tier')
(ROOT/'carry_validation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
