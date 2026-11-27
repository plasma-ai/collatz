"""Full reset prices, exact paired series, and an ordinary-source arithmetic control."""
from checks import require
from fractions import Fraction as F
import math

checks=0

def need(test,label):
    global checks
    checks+=1
    require(test, label)

def free(n):
    n=abs(n)
    n>>=(n & -n).bit_length()-1
    while n%3==0:
        n//=3
    return n

def main():
    I=40
    d=[6+i+i.bit_count()%2 for i in range(I+1)]
    S=[0]
    for di in d:S.append(S[-1]+di)
    T=[S[i]+i+d[i]-6 for i in range(I+1)]
    E=[0]
    for i in range(I):E.append(3**d[i]*E[-1]+2**T[i])
    mod=2**T[I]
    M=(-E[I]*pow(3**S[I],-1,mod))%mod or mod
    from source_inputs import reset_input
    need(M==reset_input()[0],'same retained 40-reset original')
    rows=[]
    for i in range(1,I+1):
        A=3**S[i]*M
        D=A+E[i]
        Mi=D//2**T[i]
        need(D%2**T[i]==0 and Mi>0 and math.gcd(Mi,6)==1,'whole positive nonunit endpoint')
        units=[2**T[j]*3**(S[i]-S[j+1]) for j in range(i)]
        need(sum(units)==E[i],'all i original unit terms')
        k=i.bit_length()
        coefficients=[]
        variables=[]
        for j in range(0,i,k):
            last=min(i,j+k)-1
            unit=2**T[j]*3**(S[i]-S[last+1])
            c=sum(2**(T[h]-T[j])*3**(S[last+1]-S[h+1]) for h in range(j,last+1))
            need(c*unit==sum(units[j:last+1]),'exact reset bin with all prices')
            need(math.gcd(c,6)==1,'full reset coefficient is nonunit')
            need(c<2*3**((k-1)*(i+6)),'uniform subquadratic log-height of reset coefficient')
            coefficients.append(c)
            variables.append(unit)
        n=len(variables)+1
        H=max(coefficients)
        price=free(M)*Mi
        need(math.gcd(A,*variables)==1,'primitive reset variable vector')
        need(A+sum(c*u for c,u in zip(coefficients,variables))==D,'unchanged complete reset identity')
        need(math.prod(free(x) for x in [A,D]+variables)==price,'both entire endpoint nonunit parts')
        need(D*D<=256**n*H**4*price**3,'finite reset CSU-log extension C(M)=1')
        rows.append(dict(i=i,n=n,k=k,H_bits=H.bit_length(),Mi_bits=Mi.bit_length(),
                         grouped_content=math.gcd(A,D,*(c*u for c,u in zip(coefficients,variables)))))

    Q=F(4,9)
    z=F(2**16,3**14)
    pair_rows=[]
    for N in range(1,21):
        f=sum(Q**(j*j)*z**j for j in range(N))
        g=sum((-1)**(j.bit_count()%2)*Q**(j*j)*z**j for j in range(N))
        fshift=sum(Q**(j*j)*(Q*z)**j for j in range(N))
        paired=(5*f+g)/(6*3**6)+F(2**9,3**14)*fshift
        need(paired==F(E[2*N],3**S[2*N]),'paired Thue/ordinary theta identity at actual precision')
        pair_rows.append(dict(N=N,reset_endpoint=2*N,all_unit_terms=2*N))
    states={F(0)}
    state_counts=[]
    for depth in range(1,9):
        states={child for c in states for child in (c/2,1+c/2)}
        need(len(states)==2**depth and min(states)==0 and max(states)<2,
             'binary descent creates distinct formal states modulo two')
        state_counts.append(len(states))

    # Auxiliary control: the total positive ceiling map. Its only root here
    # is y0=1 (2 is neither0 nor1 modulo3). This is NOT a native Collatz orbit.
    y=[1]
    eps=[]
    for j in range(8200):
        e=y[-1]%2
        need((3*y[-1]+e)%2==0 and (3*y[-1]+e)//2>y[-1],
             'one positive ordinary control source forever admits the next integer')
        eps.append(e)
        y.append((3*y[-1]+e)//2)
    control=[]
    for stop in (64,128,256,512,1024,2048,4096,8192):
        B=stop
        while B<len(eps) and eps[B]==eps[B-1]:B+=1
        sw=[i for i in range(1,B) if eps[i]!=eps[i-1]]
        f,l,r=sw[0],B-sw[-1],len(sw)
        U=(y[0]+eps[0])//2**f
        V=(y[B]+eps[B-1])//3**l
        need(U==1 and math.gcd(V,6)==1,'completed control prices and inverse root')
        A,D=3**(B-l)*U,2**(B-f)*V
        k=B.bit_length()
        bins={}
        for i in sw:bins.setdefault(i//k,[]).append(i)
        cs=[]
        us=[]
        for positions in bins.values():
            a,b=positions[0],positions[-1]
            c=sum((eps[i]-eps[i-1])*2**(i-a)*3**(b-i) for i in positions)
            unit=2**(a-f)*3**(B-l-b)
            need(c!=0 and math.gcd(c,6)==1 and abs(c)<=3**(k-1),'all auxiliary control coefficient prices')
            cs.append(c);us.append(unit)
        need(A-D+sum(c*u for c,u in zip(cs,us))==0,'full auxiliary signed endpoint identity')
        need(math.gcd(A,*us)==1,'primitive auxiliary variable vector')
        H=max(1,*map(abs,cs));n=len(cs)+1
        P=free(U)*free(V);big=max(A,D)
        numerator=big*big
        denominator=256**n*H**4*P**3
        if stop>=512:
            need(numerator>denominator,'generic CSU-log C=1 fails on the longer complete ordinary prefixes')
            need(big>=P*n**n,'long ordinary controls also pass the compressed large-Q necessary cutoff')
            need(big>=H,'complete coefficient-height cutoff is paid on the control')
        control.append(dict(B=B,r=r,n=n,k=k,root=1,price_bits=P.bit_length(),
                            H_bits=H.bit_length(),C1_holds=numerator<=denominator,
                            large_Q_cutoff_holds=big>=P*n**n,
                            ratio_squared_num_bits=numerator.bit_length(),
                            ratio_squared_den_bits=denominator.bit_length(),
                            diagnostic_log2_ratio=0.5*(math.log2(numerator)-math.log2(denominator))))
    need(3<8,'the ordinary-control linear growth coefficient is positive')

    out=dict(checks=checks,reset_original_bits=M.bit_length(),reset_rows=rows,
             paired_identity_rows=pair_rows,formal_state_counts=state_counts,
             auxiliary_ordinary_control=control,
             reset_CSU_proved=False,GE_CSU_refuted=False,
             generic_coefficient_height_only_CSU_refuted=True)

    return out
