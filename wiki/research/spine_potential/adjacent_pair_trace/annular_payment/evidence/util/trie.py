"""Exact original-annulus cross-time event collection, including terminal tails.

No probabilities are refreshed. Every node records a congruence class of the
original integer n and carries count/N. Empty terminal towers have zero actual
count, but their complete reference tail is kept in the parent coefficient.
"""
from collections import defaultdict
from fractions import Fraction as F


def val2(x):
    return None if x == 0 else (abs(x) & -abs(x)).bit_length() - 1


def states(n, H, c=1):
    out=[]; A=0
    for t in range(H+1):
        out.append((n,A))
        if t<H:
            q=n&1
            n=(3*n+c)//2 if q else n//2
            A+=q
    return out


def count(N, level, residue):
    modulus=1<<level
    return (2*N-1-residue)//modulus-(N-1-residue)//modulus


def collect(N,H):
    actual={n:states(n,H) for n in range(N,2*N+1)}
    events=defaultdict(F)
    gamma_value=F(0); terminal_value=F(0); tail_value=F(0)
    uncancelled_pos=F(0); uncancelled_neg=F(0); occurrences=0
    def add(level,residue,coefficient):
        nonlocal occurrences,uncancelled_pos,uncancelled_neg
        if coefficient:
            events[(level,residue)]+=coefficient
            occurrences+=1
            charge=coefficient*count(N,level,residue)
            if charge>0: uncancelled_pos+=charge
            else: uncancelled_neg+=charge
    def ball(u,t,s,alpha,x0):
        modulus=1<<s
        rho=(-(x0+1)*pow(alpha,-1,modulus))%modulus
        return t+s,u+(1<<t)*rho
    for t in range(H+1):
        groups=defaultdict(list)
        for n in range(N,2*N): groups[n%(1<<t)].append(n)
        for u,starts in groups.items():
            x0,A=states(u,t)[-1]; y0,B=states(u+1,t)[-1]
            alpha,beta=3**A,3**B; d=A-B; M=len(starts)
            for n in starts:
                j=(n-u)//(1<<t)
                if actual[n][t]!=(alpha*j+x0,A) or actual[n+1][t]!=(beta*j+y0,B):
                    raise RuntimeError(('prefix',n,t))
            if t<H:
                bx,by=ball(u,t,1,alpha,x0),ball(u,t,1,beta,y0)
                add(*bx,2*d); add(*by,-2*d)
                gamma_value+=2*d*(count(N,*bx)-count(N,*by))
            else:
                h=val2(alpha*(y0+1)-beta*(x0+1))
                if h is None: continue
                J=max(0,max(max(val2(actual[n][H][0]+1),val2(actual[n+1][H][0]+1))-h for n in starts))
                cell=F(0)
                for ell in range(1,J+1):
                    s=h+ell
                    bx,by=ball(u,H,s,alpha,x0),ball(u,H,s,beta,y0)
                    cx,cy=2*(d+2*ell-1),2*(-d+2*ell-1)
                    add(*bx,cx); add(*by,cy)
                    cell+=cx*(F(count(N,*bx))-F(M,1<<s))
                    cell+=cy*(F(count(N,*by))-F(M,1<<s))
                tail=-F(4*M*(2*J+3),1<<(h+J))
                tail_value+=tail; cell+=tail
                terminal_value+=cell
                # This is the sum of all finite expected charges AND their
                # exact infinite tail. It is never replaced by a finite tail.
                add(H,u,-F(12,1<<h))
    folded=sum(coef*count(N,*key) for key,coef in events.items())
    if folded!=gamma_value+terminal_value:
        raise RuntimeError('event collection versus exact tail sum')
    E=Q=G=P=F(0)
    for n in range(N,2*N):
        X,A=actual[n][H]; Y,B=actual[n+1][H]; d=A-B
        r=val2(X+1)-val2(Y+1)
        h=val2((X+1)-(3**d)*(Y+1)) if d>=0 else val2((3**(-d))*(X+1)-(Y+1))
        g=F(0) if h is None else F(12,1<<h)
        E+=d*d; Q+=(d+r)**2+r*r; G+=g
        P+=sum(((actual[n][t][0]&1)-(actual[n+1][t][0]&1))**2 for t in range(H))
    if folded!=Q-G-P or gamma_value!=E-P or terminal_value!=Q-G-E:
        raise RuntimeError('pointwise identity')
    if uncancelled_pos+uncancelled_neg!=folded:
        raise RuntimeError('signed accounting')
    positive=sum(coef*count(N,*key) for key,coef in events.items() if coef>0)
    negative=sum(coef*count(N,*key) for key,coef in events.items() if coef<0)
    occupied=[(level,residue,coef,count(N,level,residue)) for (level,residue),coef in events.items() if coef and count(N,level,residue)]
    return {'N':N,'H':H,'S':str(folded/N),'twice_sum_Gamma':str(gamma_value/N),
            'Lambda':str(terminal_value/N),'exact_terminal_tail':str(tail_value/N),
            'Q':str(Q/N),'G':str(G/N),'sum_p':str(P/N),
            'raw_positive_charge':str(uncancelled_pos/N),'raw_negative_charge':str(uncancelled_neg/N),
            'collected_positive_charge':str(positive/N),'collected_negative_charge':str(negative/N),
            'occurrences':occurrences,'distinct_nodes':len(events),
            'cancelled_nodes':sum(coef==0 for coef in events.values()),'occupied_nodes':len(occupied),
            'occupied_by_level':{str(level):sum(1 for L,r,c,m in occupied if L==level) for level in sorted({L for L,r,c,m in occupied})},
            'positive_nonterminal_after_bit_horizon':[(level,residue,str(coef)) for level,residue,coef,M in occupied if N.bit_length()-1<level<=H and coef>0]}
