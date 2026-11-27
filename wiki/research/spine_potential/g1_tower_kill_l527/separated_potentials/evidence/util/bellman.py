"""Exact separated-carry edges, obstruction families and finite Bellman bounds."""
from fractions import Fraction as F
import math


def check(condition,message):
    if not condition:
        raise ValueError(message)


def valuation(n,p):
    n=abs(n)
    if n==0:
        return None
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k


def order(a,n):
    if n==1:
        return 1
    check(math.gcd(a,n)==1, 'unit order')
    x=a%n
    k=1
    while x!=1:
        x=x*a%n
        k+=1
        check(k<=1000000, 'order budget')
    return k


def edge(m,n,d,g,c,h):
    check(min(m,n,c)>0 and all(math.gcd(x,6)==1 for x in [m,n,c]), 'positive prime-to-six banks')
    check(min(d,g)>=h and 3**d*m+c==2**g*n, 'complete separated row')
    # Exact 2^(100 w_epsilon), epsilon=1/100.
    return F((1 << (99*g))*m,c**100*n)


def families(h,Q,r,u=1):
    Q=math.lcm(Q,6)
    check(math.gcd(r,6)==math.gcd(u,6)==1, 'residue units')
    g=h
    mod=(2**g)*Q
    d0=max(h,valuation(mod,3))
    period_d=order(3,mod//3**valuation(mod,3))
    c_grow=(2**g*r-3**d0*u)%mod
    d=h
    mod2=3**d*Q
    g0=max(h,valuation(mod2,2))
    period_g=order(2,mod2//2**valuation(mod2,2))
    c_shrink=(2**g0*u-3**d*r)%mod2
    data=[]
    for j in [1,2,4,8,16]:
        D=d0+j*period_d
        G=g0+j*period_g
        m=(3**D*u+c_grow)//2**g
        n=(2**G*u-c_shrink)//3**d
        check(m%Q==n%Q==r%Q, 'common residue class')
        qg=edge(u,m,D,g,c_grow,h)
        qs=edge(n,u,d,G,c_shrink,h)
        # V_a(m)=a log2(m): certify divergence of the appropriate
        # local residual by exact integer powers, below in each family.
        data.append({'j':j,'D':D,'G':G,'growth_bank':m,'shrink_bank':n,'qg':qg,'qs':qs})
    for a100 in [0,1,50,100,200]:
        family='growth_bank' if a100>1 else 'shrink_bank'
        vals=[]
        for row in data:
            m=int(row[family])
            if family=='growth_bank':
                v=row['qg']*F(m,u)**a100
            else:
                v=row['qs']*F(u,m)**a100
            vals.append(v)
        check(all(y>x for x,y in zip(vals,vals[1:])), 'increasing local residual')
    return {'h':h,'Q':Q,'r':r,'u':u,'growth_toll':c_grow,'shrink_toll':c_shrink,'D_progression':[d0,period_d],'G_progression':[g0,period_g],
            'examples':[{'j':row['j'],'D':row['D'],'G':row['G'],'growth_bits':row['growth_bank'].bit_length(),'shrink_bits':row['shrink_bank'].bit_length()} for row in data]}


def ceil_log2_ratio(num,den):
    k=num.bit_length()-den.bit_length()
    greater=(num>den<<k) if k>=0 else (num<<(-k)>den)
    return k+int(greater)


def floor_log2_ratio(num,den):
    k=num.bit_length()-den.bit_length()
    smaller=(num<den<<k) if k>=0 else (num<<(-k)<den)
    return k-int(smaller)


def least_binary(m,n,d,h):
    s=3**d*m
    g=max(h,s.bit_length()-n.bit_length())
    while (n<<g)<=s:
        g+=1
    while g>h and (n<<(g-1))>s:
        g-=1
    return g,(n<<g)-s


def entry_tests():
    h=3
    base=edge(1,7,3,3,29,h)
    results=[]
    for D in [3,7,15,31,63,127]:
        n=(7*3**D+11)//8
        growing=edge(7,n,D,3,11,h)
        cutoff=max(96,2*D+32)
        best=None
        witness=None
        for E in range(h,cutoff+1):
            G,C=least_binary(1,n,E,h)
            q=edge(1,n,E,G,C,h)
            t=G-h
            terms=(7*2**t*3**D,11*2**t,-3**E,-C)
            check(sum(terms)==0 and math.gcd(*terms)==1,'primitive four-term relation')
            check(all(sum(terms[i] for i in range(4) if mask&(1<<i))!=0 for mask in range(1,15)), 'nondegenerate four-term relation')
            check(math.gcd(C,6)==1, 'complete outside product 77C')
            if best is None or q>best:
                best,witness=q,(E,G,C)
        ratio=base*growing/best
        results.append({'D':D,'target_bits':n.bit_length(),'entry_D_cutoff':cutoff,
                        'best_truncated_entry':[witness[0],witness[1],str(witness[2])],
                        'two_step_minus_truncated_one_step_floor':str(F(floor_log2_ratio(ratio.numerator,ratio.denominator),100)),
                        'scope':'finite one-step search diagnostic; the full supremum failure uses the separate fixed-dimensional proof'})
    return results


def closing_tests():
    records=[]
    for h in [1,3,10]:
        for m in [1,5,7,31,97,511,1000001]:
            if math.gcd(m,6)!=1:
                continue
            k,C=least_binary(m,1,h,h)
            q=edge(m,1,h,k,C,h)
            # w_close > -epsilon(h*log2(3)+1): raising to 100
            # gives q > 1/(2*3^h), with no logarithm approximation.
            check(q*2*3**h>1,'uniform closing cost')
            records.append({'h':h,'bank':m,'K':k,'C':C})
    return records


def polynomial_valuation_tests():
    f=families(3,648,13)
    polynomials=[[-1,1],[1,1],[-29,8],[-77,8],[1,1,1]]
    def value(coeffs,n):
        return sum(c*n**i for i,c in enumerate(coeffs))
    profile=[[valuation(value(p,13),q) for q in [2,3]] for p in polynomials]
    for sample in f['examples']:
        m=(3**sample['D']+f['growth_toll'])//8
        n=(2**sample['G']-f['shrink_toll'])//27
        for bank in [m,n]:
            got=[[valuation(value(p,bank),q) for q in [2,3]] for p in polynomials]
            check(got==profile,'all fixed polynomial valuations remain identical')
    return {'family':f,'polynomials_low_to_high':polynomials,'primes':[2,3],'common_profile':profile}


def finite_graph(h,B,Dmax):
    banks=[m for m in range(1,B+1) if math.gcd(m,6)==1]
    n=len(banks)
    weights=[[None]*n for _ in banks]
    witnesses={}
    powers={d:3**d for d in range(h,Dmax+1)}
    edge_count=0
    for i,m in enumerate(banks):
        for j,target in enumerate(banks):
            best=None
            for d,power in powers.items():
                s=power*m
                g=max(h,s.bit_length()-target.bit_length())
                while (target<<g)<=s:
                    g+=1
                while g>h and (target<<(g-1))>s:
                    g-=1
                c=(target<<g)-s
                num=m<<(99*g)
                den=c**100*target
                w=ceil_log2_ratio(num,den)
                edge_count+=1
                if best is None or w>best:
                    best=w
                    witnesses[i,j]=(d,g,c,num,den)
            weights[i][j]=best
    # Exact Karp maximum cycle mean for the integer upper-weight graph.
    dp=[[0]*n]
    for k in range(n):
        dp.append([max(dp[-1][i]+weights[i][j] for i in range(n)) for j in range(n)])
    means=[min(F(dp[n][j]-dp[k][j],n-k) for k in range(n)) for j in range(n)]
    mu=max(means)
    a=(mu.numerator+mu.denominator-1)//mu.denominator
    V=[0]*n
    for k in range(n):
        new=[max(0,max(weights[i][j]-a+V[j] for j in range(n))) for i in range(n)]
        if new==V:
            break
        V=new
    else:
        raise ValueError('potential did not stabilize')
    for i in range(n):
        for j in range(n):
            check(weights[i][j]<=a+V[i]-V[j], 'integer Bellman inequality')
            d,g,c,num,den=witnesses[i,j]
            exponent=a+V[i]-V[j]
            check((num<=den<<exponent) if exponent>=0 else (num<<(-exponent)<=den),'exact source weight certificate')
    return {'h':h,'B':B,'Dmax':Dmax,'banks':banks,'raw_edges_checked':edge_count,'integer_upper_cycle_mean':str(mu),'A_upper':str(F(a,100)),
            'potential_times_100':V,'status':'finite bank and ternary-exponent range only; all larger binary exponents covered by strict weight decrease'}
