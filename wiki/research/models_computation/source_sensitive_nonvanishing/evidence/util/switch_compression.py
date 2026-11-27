"""Price-preserving time-bin compression and exact Subspace threshold tests."""
from checks import require
from fractions import Fraction as F
from itertools import product
import math
import random

from fixtures import least_t0, pred, chain, native_ok, V0, EPS_WORD

p,q,R = 243,128,115
checks = 0

def need(test,label):
    global checks
    checks += 1
    require(test, label)

def valuation(n,prime):
    n = abs(n)
    if prime == 2:
        return (n & -n).bit_length()-1
    powers = []
    power,weight = prime,1
    while power<=n and n%power==0:
        powers.append((power,weight))
        power *= power
        weight *= 2
    answer = 0
    for power,weight in reversed(powers):
        if n%power==0:
            n //= power
            answer += weight
    return answer

def free(n):
    n = abs(n)
    return n // (2**valuation(n,2)*3**valuation(n,3))

def root_history(t,ds):
    old = []
    while True:
        u,d = pred(t)
        if u is None:
            return t,list(reversed(old))+list(ds)
        old.append(d)
        t = u

def inspect(ds,t=None):
    t = least_t0(ds) if t is None else t
    s,ds = root_history(t,ds)
    ts,actual = chain(s,len(ds))
    need(actual == ds and native_ok(s,ds),'all native endpoints from one root')
    B = len(ds)
    sw = [i for i in range(1,B) if ds[i]!=ds[i-1]]
    if not sw:
        return None
    f,l,r = sw[0],B-sw[-1],len(sw)
    U = (R*s-ds[0])//q**f
    V = (R*ts[-1]-ds[-1])//p**l
    A,D = p**(B-l)*U,q**(B-f)*V
    M = max(A,D)
    price = free(U)*free(V)
    original = [-(ds[i]-ds[i-1])*q**(i-f)*p**(B-l-i) for i in sw]
    need(A-D+sum(original)==0,'unchanged complete source equation')
    k = B.bit_length()
    bins = {}
    for i in sw:
        bins.setdefault(i//k,[]).append(i)
    coeffs,units = [],[]
    for positions in bins.values():
        alpha,beta = positions[0],positions[-1]
        unit = q**(alpha-f)*p**(B-l-beta)
        coefficient = sum(-(ds[i]-ds[i-1])*q**(i-alpha)*p**(beta-i) for i in positions)
        need(coefficient!=0 and math.gcd(coefficient,6)==1,'all coefficient nonunit content retained')
        need(abs(coefficient)<=p**(beta-alpha)<=p**(k-1),'full coefficient height bound')
        need(unit*coefficient==sum(-(ds[i]-ds[i-1])*q**(i-f)*p**(B-l-i) for i in positions),
             'exact signed grouping')
        coeffs.append(coefficient)
        units.append(unit)
    m,n = len(units),len(units)+1
    need(m<=(B+k-1)//k,'uniform dimension reduction without a run hypothesis')
    need(A+sum(c*u for c,u in zip(coeffs,units))==D,'all grouped endpoint terms retained')
    need(math.gcd(A,*units)==1,'primitive variable vector')
    grouped_content = math.gcd(A,D,*(c*u for c,u in zip(coeffs,units)))
    # This content is recorded and NOT removed. Removing it without its
    # endpoint/coefficient effects would change the original price.
    values = [A,D]+units
    need(max(values)==M and all(free(u)==1 for u in units),'unit variables and unchanged maximum')
    need(math.prod(free(x) for x in values)==price,'entire original nonunit endpoint product')
    need(A%2==1 and D%3!=0,'best local omissions at2 and3 have norm one')
    # Forms are X0,...,Xm and L=X0+sum(c_j Xj). Every maximal minor is
    # 1 or +/-c_j, so this is their exact projective coefficient height.
    form_height = max(1,*map(abs,coeffs))
    need(form_height<=p**(k-1),'no free coefficient forms')
    need(max(units)<A,'primitive vector height is A')
    # At infinity omit the larger endpoint; at2 omit A; at3 omit D.
    # The selected basis determinants all have norm one at their places.
    # Multiplication of prime-free parts is exact cancellation of the
    # local products, without constructing needlessly giant products.
    local_product = F(math.prod(free(x) for x in values),M)
    need(local_product==F(price,M),'best product of all local linear forms is P/M')
    old_n = r+1
    old_threshold = M>=price*old_n**old_n
    new_threshold = M>=price*n**n
    need(M*M<=4096**r*price**3,'original USU-half finite test; compression makes no change')
    need(M*M<=256**n*form_height**4*price**3,'CSU-log C=1 at this finite ordinary source')
    return dict(B=B,r=r,k=k,n_uncompressed=old_n,n_compressed=n,
                form_height=str(form_height),grouped_content=str(grouped_content),
                old_threshold=old_threshold,new_threshold=new_threshold,
                ratio_bits=M.bit_length()-price.bit_length(),
                extra_last_run=valuation(V,2)//7,
                coefficients=[str(c) for c in coeffs],
                endpoint_nonunits_bits=price.bit_length(),
                root_bits=s.bit_length())

def main():
    short=[]
    completed=[]
    for B in range(1,13):
        for digits in product((8,9),repeat=B):
            row=inspect(list(digits))
            if row:
                short.append(row)
                if row['extra_last_run']:
                    ds=list(digits)
                    completed.append(inspect(ds+[ds[-1]]*row['extra_last_run'],least_t0(ds)))
    need(len(short)==8166,'all switched short native words')
    fixtures=[inspect([9,9,8],1510035),inspect([9-int(c) for c in EPS_WORD],V0)]
    long=[]
    rng=random.Random(10908)
    for B in (32,64,128,256,512):
        for ds in ([8,9]*(B//2),[8]*(B//2)+[9]*(B//2),
                   [8+i.bit_count()%2 for i in range(B)],
                   [8+rng.randrange(2) for _ in range(B)]):
            long.append(inspect(ds))

    from source_inputs import bounded_run_source
    word,source=bounded_run_source()
    hard=inspect([9-int(c) for c in word],source)

    # A mathematical profile, conditional on one fixed source: after full
    # terminal completion log2(M/P)=7B+O_source(1). The following check is
    # only the exact dimension/cutoff arithmetic, NOT an ordinary realizer.
    profiles=[]
    for B in (16,32,64,128,256,512,1024,4096,16384):
        k=B.bit_length()
        n=(B+k-1)//k+1
        need(n**n<=2**(2*B),'compressed cutoff costs at most 2B bits')
        profiles.append(dict(B=B,k=k,n=n,cutoff_bits=(n**n).bit_length(),
                             full_dense_cutoff_bits=(B**B).bit_length(),
                             hypothetical_ratio_rate_bits=7*B))

    # The small-B clock loss is at most174 bits in the fourfold source
    # inequality. Above63 the analytic logarithmic bound gives a better
    # nonpositive loss. Use ell>3/5 and log2(p)<8, both exact certificates.
    need(p**5>8*q**5 and p<256,'strict constants for the CSU-log consumer')
    for B in range(2,64):
        k=B.bit_length()
        n=min(B,(B+k-1)//k+1)
        need(40*n+160*(k-1)<=39*B+870,'complete small-B coefficient and dimension price')
    for B in range(64,16385):
        k=B.bit_length()
        need(8*(k-1)<=B,'logarithmic coefficient height has the stated global bound')

    out=dict(checks=checks,short_words=8190,switched_words=len(short),
             additional_last_run_completions=len(completed),
             uncompressed_threshold_passes=sum(x['old_threshold'] for x in short),
             compressed_threshold_passes=sum(x['new_threshold'] for x in short),
             nontrivial_grouped_contents=sum(int(x['grouped_content'])>1 for x in short),
             grouped_content_example=next((x for x in short if int(x['grouped_content'])>1),None),
             fixture_rows=fixtures,long_rows=long,hard_finite_row=hard,
             conditional_dimension_profiles=profiles,
             exceptional_interval_positions_controlled=False,
             uniform_height_theorem_proved=False)

    return out
