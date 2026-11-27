"""Literal arbitrary-unit extension of the phase10 long-donor-clock rule."""
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
ASSETS=HERE.parent/'assets'
OUT.mkdir(exist_ok=True)

def need(ok,msg):
    if not ok:raise ArithmeticError(msg)

def native(x,word,m=3,c=1):
    for letter in word:
        need(x%2==(letter=='O'),'native letter')
        x=(m*x+c)//2 if letter=='O' else x//2
    return x

data=json.loads((OUT/'verified_phase.json').read_text())
sw,dw=data['source_word'],data['donor_word']
mod=2**61;Y0=pow(3,121033243190,mod)
rows=[]
for N in (6,9,12,15,18,21,24,30,36,60,120):
    A=2*N//3+2
    base=Y0*pow(pow(3,A,mod),-1,mod)%mod
    need(base%2==1,'odd actual unit')
    for lift in range(6):
        u=base+mod*lift;n=2**(N+2)*u-5;R=n+1
        if R%3==0:continue
        m=(n-315)//64;Q=m+1
        need(64*m==n-315 and Q>0 and Q%2==0 and Q%3,'canonical smaller head')
        need(64*Q==R-252 and Q<R,'unchanged original price')
        left=native(n,'OOE'*(N//3)+'OO'+sw)
        right=native(m,'OOE'*((N-6)//3)+'OO'+dw)
        need(left==right,'arbitrary-unit literal merger')
        need(n%8==3 and ((3*n-1)//2)%2==0 and ((5*n+1)//2)%2==0,'control entrance fails OO')
        rows.append(dict(N=N,u=u,n=n,Q=Q,source_clock=N+63,donor_clock=N+57,
                         unit_divisible_by3=(u%3==0)))
out={'Y_guard_residue':Y0,'Y_guard_modulus':mod,'rows':rows,
    'statement':'If canonical n+1 has n+5=2^(N+2)*u with odd u, N>=6 divisible by3, and 3^(2N/3+2)*u=Y0 mod2^61, then m=(n-315)/64 is a positive canonical head and T^(N+63)(n)=T^(N+57)(m), with m+1=(n-251)/64<n+1.',
     'scope':'every ordinary unit in the guard, not only pure powers; no forced occurrence or all-source closure'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'literal_cases':len(rows),'non_unit_ternary_cases':sum(r['unit_divisible_by3'] for r in rows),'Y_guard_residue':Y0,'statement':out['statement'],'scope':out['scope']},indent=2))

# Arbitrary odd coefficient extension of the earlier 34-letter entrance.
D,C=3**23,452462283127
def v3(x):
    need(x!=0,'nonzero valuation')
    r=0
    while x%3==0:x//=3;r+=1
    return r
need(v3(C-2**42)==2 and 5*D-C==17*2**30,'all-coefficient normalization and price constants')
general=[]
for N in (6,9,12,15,18,21,24,30,36,60,120):
    A=2*N//3+2
    ub=Y0*pow(pow(3,A,mod),-1,mod)%mod
    M3=3**24;u3=C*pow(pow(2,N+36,M3),-1,M3)%M3
    u=ub+mod*((u3-ub)*pow(mod,-1,M3)%M3)
    need(u%2==1,'ordinary odd coefficient')
    num=2**(N+36)*u-C
    need(num%D==0,'whole original divisor')
    n=num//D;R=n+1;M=2**(N-4)*u-4
    need(n>0 and n%3==0 and R%2==0 and R%3,'canonical original')
    need(v3(M)==2 and 4*M%9==0,'uniform donor normalization')
    Q=4*M//9
    need(0<Q<R and Q%2==0 and Q%3,'originally affordable canonical donor')
    need(D*(R-M)==(2**40-D)*2**(N-4)*u+17*2**30,'exact unchanged price formula')
    left=native(n,'OOE'*10+'EOOO'+'OOE'*(N//3)+'OO'+sw)
    right=native(Q-1,'OO'+'OOE'*((N-6)//3)+'OO'+dw)
    need(left==right,'general coefficient with original entrance literal merger')
    general.append(dict(N=N,u=u,n=n,Q=Q,source_clock=N+97,donor_clock=N+59))
extra={'rows':general,'statement':'For the integral positive canonical original n=(2^(N+36)*u-C)/3^23, N>=6 divisible by3 and odd u in the stated Y guard, Q=4*(2^(N-4)*u-4)/9 is canonical below R, and head clocks N+97/N+59 give a literal merger.',
       'scope':'all allowed positive odd coefficients and whole divisors; no forcing of the guard'}
(OUT/'general_entrance.json').write_text(json.dumps(extra,indent=2)+'\n')
print(json.dumps({'general_entrance_cases':len(general),'statement':extra['statement']},indent=2))

# The same native rule at a later actual cut need not have canonical cut rank.
# Normalize the donor only; all comparisons retain the given original rank.
cut_rows=[]
for N in (6,9,12,15,18,21,24,30,36,60,120):
    A=2*N//3+2
    base=Y0*pow(pow(3,A,mod),-1,mod)%mod
    for lift in range(6):
        u=base+mod*lift;x=2**(N+2)*u-5;M=(x-251)//64
        r=v3(M);Q=M*2**r//3**r
        need(Q>0 and Q%2==0 and Q%3,'normalized donor at arbitrary cut')
        left=native(x,'OOE'*(N//3)+'OO'+sw)
        right=native(Q-1,'O'*r+'OOE'*((N-6)//3)+'OO'+dw)
        need(left==right and Q<=M<x+1,'literal generalized cut merger')
        cut_rows.append(dict(N=N,u=u,cut=x,Q=Q,r=r,
                             source_clock=N+63,donor_clock=N+57+r,
                             cut_canonical=((x+1)%3!=0)))
cut_out={'rows':cut_rows,'statement':'At a positive odd actual cut x with x+5=2^(N+2)*u, odd u, N>=6 divisible by3, and 3^(2N/3+2)*u=Y0 mod2^61, put M=(x-251)/64, r=v3(M), Q=M*2^r/3^r. Then Q is canonical and T^(N+63)(x)=T^(N+57+r)(Q-1). To pay an original canonical rank R at source clock s, require Q<R and keep total source clock s+N+63.',
         'scope':'an exact guard and original-price test at one actual cut; no assertion that every source reaches an affordable cut'}
(OUT/'general_cut.json').write_text(json.dumps(cut_out,indent=2)+'\n')
print(json.dumps({'cut_cases':len(cut_rows),'noncanonical_cuts':sum(not r['cut_canonical'] for r in cut_rows),'statement':cut_out['statement']},indent=2))
