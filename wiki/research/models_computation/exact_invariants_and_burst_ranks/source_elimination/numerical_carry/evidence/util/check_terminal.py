"""Independent ordinary-integer checks of the two exact reductions."""
from .common import require, write_result
CHECKS=0

def need(p,msg):
    global CHECKS
    CHECKS+=1
    require(p,msg)

def val3(x):
    need(x>0,'positive valuation input')
    k=0
    while x%3==0:x//=3;k+=1
    return k

def inverse_odd(y,v):
    for _ in range(v):
        need((2*y-1)%3==0,'literal native inverse odd step')
        y=(2*y-1)//3
        need(y>0 and y%2==1,'ordinary positive odd predecessor')
    return y

def terminal_literal(n,y,N):
    result={}
    for v in range(1,N):
        for s in range(1,N):
            numerator=2**s*y+1
            if numerator%3**v:continue
            q=2**v*(numerator//3**v)-1
            need(q==inverse_odd(2**s*y,v),'closed and literal terminal formulas agree')
            if q<n:
                need(s<v,'ordinary-price bound on terminal exponents')
                result.setdefault(v,(s,q))
    return result

def terminal_lift(n,y,N):
    if y%3==0:return {}
    a=1 if y%3==1 else 2
    M=2
    result={}
    for v in range(1,N):
        need((pow(2,a,3**v)*y+1)%3**v==0,'least lift guard')
        if a>=N:break
        if a<v:
            q=2**v*((2**a*y+1)//3**v)-1
            if q<n:result[v]=(a,q)
        choices=[a+t*M for t in range(3) if (pow(2,a+t*M,3**(v+1))*y+1)%3**(v+1)==0]
        need(len(choices)==1,'unique ternary lift')
        a=choices[0];M*=3
    return result

def literal_two(N,r,s):
    result=set()
    for m in range(N+1):
        x=3**m*2**(N-m)-1
        h=2**r*x+1
        for u in range(1,val3(h)+1):
            y=2**u*h//3**u-1
            g=2**s*y+1
            for v in range(1,val3(g)+1):
                q=2**v*g//3**v-1
                if q+1<2**N:result.add((m,u,v,q))
    return result

def normal_two(N,r,s):
    result=set()
    R=2**r-1;a=val3(R)
    pairs=set()
    for u in range(1,a+1):
        B=2**(s+u)*(R//3**u)+2**s-1
        m=u+val3(B)
        if m<=N:pairs.add((m,u))
    if a<=N:
        H=2**(N-a+r)-R//3**a
        for e in range(1,val3(H)+1):pairs.add((a,a+e))
    for m,u in pairs:
        y=2**u*(3**m*2**(N-m+r)-R)//3**u-1
        g=2**s*y+1
        for v in range(1,val3(g)+1):
            q=2**v*g//3**v-1
            if q+1<2**N:result.add((m,u,v,q))
    return result

def cycle(a,c,x):
    xs=[x];seen={x}
    while True:
        x=x//2 if x%2==0 else (a*x+c)//2
        if x in seen:
            need(x==xs[0],'listed control returns to its initial value')
            return xs
        xs.append(x);seen.add(x)
        need(len(xs)<100,'finite control cycle')

def run():
    terminal_panels=0;terminal_paid=0
    for n in range(2,81):
        N=(n+1).bit_length()
        need(n+1<2**N,'strict ordinary original-height bound')
        for y in range(n+1,n+81):
            literal=terminal_literal(n,y,N)
            need(literal==terminal_lift(n,y,N),'all possible terminal payers covered by least lifts')
            terminal_panels+=1;terminal_paid+=len(literal)
    normal_panels=0;normal_paid=0
    for N in range(3,31):
        for r in range(1,7):
            for s in range(1,7):
                literal=literal_two(N,r,s)
                need(literal==normal_two(N,r,s),'unrestricted reserve/O counts equal the normal form')
                normal_panels+=1;normal_paid+=len(literal)
    controls=[{'a':a,'c':c,'orbit':cycle(a,c,x)} for a,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]]
    # The crucial s<v bound is special to 3x+1. For 5x+1, 7 --O E-->9,
    # so original n=8, intermediate y=9 is paid with s=v=1.
    need((5*7+1)//2==18 and 18//2==9 and 7<8<9,'5x+1 does not inherit s<v')
    result={'terminal_panels':terminal_panels,'terminal_paid_pairs':terminal_paid,
            'normal_form_panels':normal_panels,'normal_form_paid_words':normal_paid,
            'checks':CHECKS,'controls':controls,
            'scope':'ordinary finite cross-checks of the exact general reductions; no Collatz conclusion'}
    write_result('terminal_literal', result)
    return result
