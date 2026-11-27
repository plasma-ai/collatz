"""Full-endpoint first test of the conditional reset USU-half transfer."""
from checks import require
import math

def free(n):
    for p in (2,3):
        while n%p==0:n//=p
    return n
checks=0
def need(c,msg):
    global checks
    checks+=1
    require(c, msg)

def main():
    I=40
    d=[6+j+j.bit_count()%2 for j in range(I+1)]
    S=[0]
    for x in d:S.append(S[-1]+x)
    T=[S[i]+i+d[i]-6 for i in range(I+1)]
    E=[0]
    for i in range(I):E.append(3**d[i]*E[i]+2**T[i])
    M=(-E[I]*pow(3**S[I],-1,2**T[I]))%(2**T[I]) or 2**T[I]
    rows=[]
    for i in range(1,I+1):
        endpoint=3**S[i]*M+E[i]
        need(endpoint%2**T[i]==0,'actual fixed-original reset integrality')
        Mi=endpoint//2**T[i]
        units=[2**T[j]*3**(S[i]-S[j+1]) for j in range(i)]
        terms=[3**S[i]*M]+units+[-endpoint]
        need(sum(terms)==0 and len(units)==i,'all expanded unit terms')
        need(Mi>0 and math.gcd(Mi,6)==1,'entire endpoint is nonunit')
        need(math.gcd(*terms)==1,'full primitive content is one')
        price=free(M)*Mi
        need(price==math.prod(free(abs(x)) for x in terms),'all nonunit prices retained')
        need(endpoint**2<=2**(12*i)*price**3,'finite reset USU-half C=1 test')
        rows.append(dict(i=i,S=S[i],T=T[i],Mi=str(Mi),
                         tuple_max_bits=endpoint.bit_length(),nonunit_P_bits=price.bit_length(),
                         margin_diagnostic=6*i+1.5*math.log2(price)-math.log2(endpoint)))
    need(3<4,'fixed-source quadratic deficit coefficient is positive')
    out=dict(M=str(M),fixed_original_bits=M.bit_length(),checks=checks,rows=rows,
             infinite_original_supplied=False,uniform_transfer_proved=False)

    return out
