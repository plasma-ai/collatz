"""Exact tests of the Pillai specialization and its moving-carry boundary.

Infinite completeness uses Bennett Theorem 1.1 and Proposition 2.1,
not this finite replay. Generated records go only to ignored output.
"""
from pathlib import Path
import json
OUT=Path(__file__).resolve().parents[1]/'output'
N=0
def ck(b,s):
    global N
    N+=1
    if not b:raise ArithmeticError(s)
def T(n):return (3*n+1)//2 if n%2 else n//2
def v(n,p=2):
    a=0
    while n%p==0:n//=p;a+=1
    return a
def trace(n,end=1,cap=10000):
    n0=n;w='';a,c,d=1,0,1;values=[n]
    for _ in range(cap):
        if n==end:
            ck(a*n0+c==d*n,'native affine replay')
            return dict(start=n0,end=n,word=w,odd=w.count('O'),length=len(w),a=a,c=c,d=d,values=values)
        p=n%2;w+='O' if p else 'E'
        if p:a*=3;c=3*c+d
        d*=2;n=T(n);values.append(n)
    raise ArithmeticError('finite test cap exhausted')
def lift_exact(a):
    # An odd exponent with v2(3^k+13)=a, followed by the exact i=2 guard.
    k=1
    for b in range(3,a):
        if (pow(3,k,2**(b+1))+13)%2**(b+1):k+=2**(b-2)
    ck((pow(3,k,2**a)+13)%2**a==0,'binary power root')
    if (pow(3,k,2**(a+1))+13)%2**(a+1)==0:k+=2**(a-2)
    period=2**(a-1)
    k+=period*((5-k)*pow(period,-1,9)%9)
    if k<=a:k+=9*period
    ck(k%9==5 and k%8==5,'unchanged original i=2 and v2(k-1)=2')
    ck((pow(3,k,2**(a+1))+13)%2**(a+1)==2**a,'full dyadic valuation')
    ck(v(k+1,3)==1,'full original reserve')
    return k,9*period
def main():
    ck(2**4-3==13 and 2**8-3**5==13,'two published c13 witnesses')
    ck(2**3-3==5 and 2**5-3**3==5,'two published c5 witnesses')
    ck(3-2==1 and 9-8==1,'two c1 witnesses')
    pay=trace(233,end=23)
    ck(pay['length']==43 and T(15)==23 and 16<28,'terminal R28 payment')
    upper=trace(27,end=233)
    ck(upper['length']==16,'absolute source head terminal clock')
    panel=[]
    for m in range(1,502,2):
        n=3**m-1;tt=trace(n)
        ck((tt['odd']<=2)==(m in (1,3)),'finite odd-power two-odd classification')
        if m>=3:
            a=v(m+1);c=2**(a+2)-3
            y=(3**(m+2)+c)//2**(a+3)
            z=n
            for ch in 'EO'+'E'*a+'O':
                ck(z%2==int(ch=='O'),'native first two odd letters')
                ck(z!=1,'first-hit clipping before second odd')
                z=T(z)
            ck(z==y and y>0,'two-odd carry identity')
            terminal=y&(y-1)==0
            ck(terminal==(m==3),'finite terminal after second odd')
            panel.append(dict(m=m,a=a,c=c,odd_count=tt['odd'],second_terminal=terminal))
    guards=[]
    for e in range(3,49):
        a=e+5;k,period=lift_exact(a)
        # k>a implies h=(3^k+13)/2^a>1. Its oddness was certified modulo2^(a+1).
        ck(k>a,'nonterminal after the complete even run')
        C=39+2**a
        ck(C>0 and C not in (5,13),'positive nonexceptional moving carry')
        guards.append(dict(e=e,k=k,k_period=period,original_i=2,carry=C,
                           companion_after_odd=f'(3^(k+1)+{C})/2^{a+1}'))
    out=dict(checks=N,payment=pay,source_prefix=upper,odd_power_panel=panel,
             moving_carry_guards=guards,
             scope='Finite native tests; universal classifications consume published Bennett, not a finite search.')
    (OUT/'terminal_arithmetic.json').write_text(json.dumps(out,indent=2)+'\n')
    print('checks',N,'terminal233 to23',pay['word'],'head clocks59/1')
    print('odd powers through501: <=2 odd steps only m=1,3; min for m>=5',min(r['odd_count'] for r in panel if r['m']>=5))
    print('moving carry guards',len(guards),'first',guards[:3])
if __name__=='__main__':main()
