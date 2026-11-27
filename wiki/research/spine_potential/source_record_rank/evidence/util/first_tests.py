"""Exact original-budget lift, complete head-class and finite record tests."""
from fractions import Fraction
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent.parent / "output"

def v2(n): return (n & -n).bit_length()-1

def J(n):
    d=v2(n+1)
    return (1<<d)*((n+1)>>d)**9

def T(n,c=1,a=3): return (a*n+c)//2 if n&1 else n//2

def need(test,msg):
    if not test: raise RuntimeError(msg)

def run_word(n,w,c=1,a=3):
    states=[n]
    for ch in w:
        need(n%2==int(ch),'nonliteral word')
        n=T(n,c,a); states.append(n)
    return states

def trace(n,cap=50000):
    states=[]; seen=set()
    while n not in seen:
        need(len(states)<cap,'unresolved finite trace')
        seen.add(n); states.append(n); n=T(n)
    need(n in (1,2),'nontrivial finite cycle requires separate report')
    return states

def sublevel(B):
    out=[]; d=0
    while (1<<d)<B:
        q=1
        while (1<<d)*q**9<B:
            n=(1<<d)*q-1
            if n>0: out.append(n)
            q+=2
        d+=1
    return out

def burst(n):
    """Every literal word 1^h 0^a from one source, with zero exponents allowed."""
    states=[n]
    while n&1:
        n=T(n); states.append(n)
    while not n&1:
        n=T(n); states.append(n)
    return states

# The known cyclic-prefix cell, supplied by an exact one-odd-step progression lift.
# k repetitions of 10; its input is y=1+(4/3)^k(z-1).
lifts=[]
for n in (7,13,19,31,43,127,255,1023):
    if n%3==0: continue
    for k in range(1,6):
        mod=3**(k+1)
        g=next(g for g in range(1,2*3**k+1) if (pow(2,g,mod)*n-4)%mod==0)
        z=((1<<g)*n-1)//3
        need((z-1)%3**k==0,'full ternary prefix guard')
        y=1+4**k*((z-1)//3**k)
        need(run_word(y,'10'*k)[-1]==z,'cycle-cylinder prefix')
        need(run_word(z,'1'+'0'*(g-1))[-1]==n,'source-conditioned lift')
        need(n%3==1 and g%2==0 and g>=2,'minimum-bad admissible unit class')
        need(J(z)>J(n),'transported local donor must fail original payment')
        lifts.append(dict(n=n,k=k,g=g,z=z,y=y,Jn=J(n),Jz=J(z),Jy=J(y),
                          local_price=str(Fraction(J(z),J(y))),
                          original_price=str(Fraction(J(z),J(n)))))

# Complete two-block target sets use the full original J sublevel, no inverse depth cap.
heads=[]
for D in (3,5,7,9,15,17,23,31,47,63):
    n=(1<<D)-1; pool=sublevel(1<<D)
    short={}; full={}
    for m in pool:
        for i,z in enumerate(burst(m)):
            old=short.get(z)
            if old is None or (J(m),m,i)<(J(old[0]),old[0],old[1]): short[z]=(m,i)
        for i,z in enumerate(trace(m)):
            old=full.get(z)
            if old is None or (J(m),m,i)<(J(old[0]),old[0],old[1]): full[z]=(m,i)
    states=trace(n)
    t2=next(t for t,z in enumerate(states) if z in short)
    tf=next(t for t,z in enumerate(states) if z in full)
    m,s=short[states[t2]]
    need(J(m)<J(n),'two-block original payment')
    # A complete burst of any m<B is below B^log_2(3); the integer-safe upper is B^2.
    need(max(short)<(1<<D)**2,'finite target bound')
    heads.append(dict(D=D,n=n,pool_size=len(pool),target_size=len(short),
                      first_two_block_time=t2,first_full_pool_time=tf,
                      target=states[t2],donor=m,donor_time=s,
                      max_target=max(short),original_word=''.join(str(x&1) for x in states[:t2]),
                      donor_word=''.join(str(x&1) for x in burst(m)[:s])))

# Fixed-source record snapshots and all-original birth tails.
# These full finite orbits only calibrate the abscissa/peak implication in the prose.
records=[]
for y in (3,7,9,27,31,63,127,171,231,255,447,703,1819,2667):
    states=trace(y); p=0; old=y; best=Fraction(1); best_row=(y,0,0)
    for t,z in enumerate(states):
        if z>old or t==0:
            h=Fraction(3**p,1<<t)
            if h*h>best: best=h*h; best_row=(z,t,p)
            old=max(old,z)
        if z&1: p+=1
    z,t,p=best_row
    records.append(dict(source=y,peak=max(states),max_record_clock_square=str(best),
                        clock_peak=z,clock_peak_time=t,clock_peak_odds=p,
                        weighted_peak=str(best/(1<<y))))

# Strong-sufficiency and tail transport must keep controls separate.
minus=run_word(5,'110',c=-1)
need(minus==[5,7,10,5],'minus control cycle')
need(set(trace(1))=={1,2},'plus terminal control')
report=dict(cylinder_transport=lifts,two_block_heads=heads,record_samples=records,
            controls=dict(minus_cycle=minus,plus_native_first_at_7=T(7),minus_first_at_7=T(7,-1),five_first_at_7=T(7,1,5)))
(ROOT/'first_tests.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(lift_count=len(lifts),sample_lift=lifts[0],
                     two_block_heads=[{k:v for k,v in r.items() if not k.endswith('word')} for r in heads],
                     record_samples=[{k:v for k,v in r.items() if k!='weighted_peak'} for r in records],
                     controls=report['controls']),indent=2))
