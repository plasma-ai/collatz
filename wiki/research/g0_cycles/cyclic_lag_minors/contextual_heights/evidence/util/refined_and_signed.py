"""Exact first tests of mass bins and signed affine integer-root guards."""
from fractions import Fraction as F
from math import isqrt, gcd
from pathlib import Path
import json
import affine_guard as ag

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT


def dyadic_power_bracket(j, bins, precision=40):
    """Bracket 2^(-j/bins) using repeated exact integer square roots."""
    ag.require(bins & (bins-1) == 0 and 0 <= j <= bins, 'dyadic bin count')
    power = 1 << (precision*bins-j)
    low = power
    n = bins
    while n > 1:
        low = isqrt(low)
        n //= 2
    high = low + (low**bins != power)
    ag.require(low**bins <= power <= high**bins, 'outward power bounds')
    return F(low,1<<precision),F(high,1<<precision)


def mass_bins(word,bins):
    A,K,B = sum(word),len(word),0
    D = 2**A-3**K
    masses = [F(0)]*bins
    for t,e in enumerate(word):
        n,r = divmod(A*t,K)
        n -= B
        masses[bins*r//K] += F(2)**(-n)
        B += e
    lower,upper = F(0),F(0)
    for j,mass in enumerate(masses):
        lower += dyadic_power_bracket(j+1,bins)[0]*mass
        upper += dyadic_power_bracket(j,bins)[1]*mass
    return F(3**K,3*D)*lower,F(2**A,3*D)*upper


def backward_residue(bits,z):
    j,k = 0,0
    while k < z:
        j -= 1
        k += bits[j%len(bits)]
    a,b = ag.affine(bits,j)
    M=3**z
    r= -int(b*M)*pow(int(a*M),-1,M)%M if z else 0
    return r,j


def signed_guard(bits,low,high,maxa=64):
    """Select from actual contexts and an ordinary minimum interval only.

    No conductor, exact cycle value, or closed numerator is an input.
    Search a<=64, h<=32, z<=20 in increasing total row-window length.
    """
    lo = -(-low.numerator//low.denominator)
    hi = high.numerator//high.denominator
    mid = F(lo+hi,2)
    twos=[ag.residue(bits,h) for h in range(33)]
    threes=[backward_residue(bits,z) for z in range(21)]
    contexts=[]
    for h in range(33):
        for z in range(21):
            contexts.append((h-threes[z][1],h,z))
    for length,h,z in sorted(contexts):
        Q2,Q3=2**h,3**z
        M=Q2*Q3
        if M <= hi-lo:
            continue
        R=twos[h]+Q2*((threes[z][0]-twos[h])*pow(Q2,-1,Q3)%Q3) if z else twos[h]
        for a in range(2,maxa+1):
            if a*(hi-lo) >= 2*M:
                break
            # Constants in -aR+M Z, nearest the negative interval midpoint.
            target=F(a*R)-a*mid
            k=target//M
            for kk in (k,k+1):
                b=-a*R+kk*M
                f0,f1=a*lo+b,a*hi+b
                if b%a and f0 < 0 < f1 and max(abs(f0),abs(f1)) < M:
                    ag.require((a*R+b)%M == 0,'local divisor')
                    return {'a':a,'b':b,'modulus':M,'h':h,'z':z,
                            'window':[threes[z][1],h], 'ordinary_interval':[lo,hi],
                            'root':str(F(-b,a)), 'least_lift':str(R),
                            'bound':str(F(max(abs(f0),abs(f1)),M)),
                            'bound_display':max(abs(f0),abs(f1))/M,
                            'nonzero_by_integer_root_only':True}
    return None


def binomial(x,n):
    out=F(1)
    for j in range(n):
        out *= (x-j)/(j+1)
    return out


def norm(x):
    n,d=abs(x.numerator),x.denominator
    ag.require(n != 0,'nonzero norm')
    return F(n,d)*F(2)**(ag.valuation(d,2)-ag.valuation(n,2))*F(3)**(ag.valuation(d,3)-ag.valuation(n,3))


def main():
    data=json.loads((ag.ASSETS/'sources.json').read_text())
    out={'mass_refinement':[],'signed_guards':[]}
    rows=[(name,w) for name,w,mu,c in data['sources'] if name in ['original 306','modified 306','third 306']]
    rows += [('long '+str(item['trial']),item['word']) for item in data['long']]
    for name,w in rows:
        ns,bits,D,wr,shift=ag.rooted(w)
        low,high=ag.interval(wr)
        guard=signed_guard(bits,low,high)
        if guard:
            value=guard['a']*F(ns[0],D)+guard['b']
            ag.require(value != 0 and norm(value)<1, 'strict signed witness')
            ag.require(value.numerator % guard['modulus']==0,'rational source divisor')
            q=D//gcd(ns[0],D)
            ag.require((q*value).denominator==1 and norm(q*value)>=1,'clearing floor')
            guard['actual_norm_display']=float(norm(value))
        row={'name':name,'guard':guard}
        out['signed_guards'].append(row)
        print('guard',row,flush=True)
        if name=='original 306':
            N=len(bits)
            coeff=[(((i-shift+N//2)%N)-N//2,u) for i,u in [(416,-1),(417,1),(418,-1),(422,1)]]
            for bins in [1,2,4,8,16,32,64]:
                lo,hi=mass_bins(wr,bins)
                ag.require(lo<F(ns[0],D)<hi,'mass bins enclose source')
                f=ag.form_row(ns,bits,D,lo,hi,coeff)
                result={'bins':bins,'low':str(lo),'high':str(hi),
                        'interval_display':[float(lo),float(hi)],'form':f}
                out['mass_refinement'].append(result)
                print('bins',bins,result['interval_display'],f['bound_display'],f['strict'],flush=True)
    # Integer-valued polynomials: correct local integrality, missing nonzero.
    x=F(19,5)
    bb=[]
    for n in [8,16,32]:
        f=binomial(x,n)
        homogeneous_clear=5**n*f
        ordinary_test=binomial(F(19),n)
        bb.append({'degree':n,'value':str(f),'norm':str(norm(f)),
                   'homogeneous_clearing':str(homogeneous_clear),
                   'homogeneous_clearing_integral':homogeneous_clear.denominator==1,
                   'native_binomial_at_19':str(ordinary_test)})
    out['binomial']=bb
    (HERE/'refined_and_signed.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
