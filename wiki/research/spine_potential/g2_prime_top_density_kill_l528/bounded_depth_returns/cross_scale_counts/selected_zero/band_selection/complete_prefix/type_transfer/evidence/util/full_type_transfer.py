"""Full fixed-count lattice-path transfer, without discarding packet phases.

Integer group-algebra checks are exact. Larger character evaluations use
outward-rounded mpmath intervals and are finite tests, not an asymptotic bound.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb, isfinite
import json
from mpmath import iv

from straightening_check import HERE, state, need, core_bounds, kb, ceildiv
from packet_transfer import near_resonance


def parameters(prefix,t,q=3,sign=1):
    # All orders of t twos and t threes, after the prescribed prefix and before
    # one frozen terminal two. The two next-depth populations have equal size.
    ap,bp=prefix.count(2),prefix.count(3)
    aend,bend=ap+t,bp+t
    full=prefix+(2,)*t+(3,)*t+(2,)
    j,k,_=state(full,q);jp,kp,cp=state(prefix,q)
    modulus=2**(j+4);inverse=pow(q**k,-1,modulus)
    prefix_phase=(-sign*2**(j-jp)*cp*inverse)%modulus
    def increment(a,b):
        jj=3*a+4*b;kk=2*a+3*b
        return (-sign*2**(j-jj-1)*q**kk*inverse)%modulus
    return ap,bp,aend,bend,j,k,modulus,inverse,prefix_phase,increment


def exact_test(prefix,t,q,sign):
    ap,bp,ae,be,j,k,m,inv,base,inc=parameters(prefix,t,q,sign)
    def shift(poly,x):return Counter({(a+x)%m:v for a,v in poly.items()})
    @lru_cache(None)
    def dp(a,b):
        if (a,b)==(ae,be):return Counter({inc(a,b):1})
        children=Counter()
        if a<ae:children.update(dp(a+1,b))
        if b<be:children.update(dp(a,b+1))
        return shift(children,inc(a,b))
    plus=dp(ap+1,bp);minus=dp(ap,bp+1)
    difference=Counter(plus)
    for a,v in minus.items():difference[a]-=v
    middle=shift(difference,(base+inc(ap,bp))%m)
    poly=Counter()
    for r,rsign in ((8,1),(12,-1)):
        delta=(2**j*r*inv)%m
        for a,v in middle.items():poly[(a+delta)%m]+=rsign*v
    poly={a:v for a,v in poly.items() if v}
    expected=Counter()
    for positions in combinations(range(2*t),t):
        ss=set(positions);tail=tuple(2 if i in ss else 3 for i in range(2*t))
        word=prefix+tail+(2,);_,_,c=state(word,q)
        for r,rsign in ((8,1),(12,-1)):
            phase=((2**j*r-sign*c)*inv)%m
            expected[phase]+=rsign*(1 if tail[0]==2 else -1)
    expected={a:v for a,v in expected.items() if v}
    need(poly==expected,"full fixed-count signed path transfer")
    need(sum(dp(ap,bp).values())==comb(2*t,t),"all word orders retained once")
    return dict(prefix=prefix,t=t,q=q,sign=sign,words=comb(2*t,t),signed_terms=len(poly))


def character_test(prefix,t,frequency,q=3,sign=1):
    ap,bp,ae,be,j,k,m,inv,base,inc=parameters(prefix,t,q,sign)
    iv.dps=50
    def character(a):
        residue=a*frequency%m
        if residue>m//2:residue-=m
        angle=2*iv.pi*iv.mpf(residue)/iv.mpf(m)
        return iv.mpc(iv.cos(angle),iv.sin(angle))
    values={}
    for a in range(ae,ap-1,-1):
        for b in range(be,bp-1,-1):
            phase=character(inc(a,b))
            if (a,b)==(ae,be):values[a,b]=phase
            else:
                total=iv.mpc(0)
                if a<ae:total+=values[a+1,b]
                if b<be:total+=values[a,b+1]
                values[a,b]=phase*total
    row=character((2**j*8*inv)%m)-character((2**j*12*inv)%m)
    mixed=character(base+inc(ap,bp))*row*(values[ap+1,bp]-values[ap,bp+1])
    plain=character(base)*row*values[ap,bp]
    number=comb(2*t,t)
    normalized=abs(mixed)/number
    current=abs(plain)/number
    # 'iv' comparisons certify disjoint endpoint ranges; enclosures are kept.
    below_half=bool(normalized < iv.mpf(1)/2)
    below_sqrt=bool(normalized < iv.mpf(1)/iv.sqrt(number))
    band=(q**k).bit_length()-2
    need(kb(band,q)==k,"frozen terminal gives original first crossing")
    lo,hi=core_bounds(2**band,2**(band+1),ae+1,be,q,sign)
    lo=max(4,lo)
    def sine_pi(numerator,denominator):
        whole,residue=divmod(numerator,denominator)
        if 2*residue>denominator:residue-=denominator;whole+=1
        # Reduce around the nearest exact integer before introducing pi. This
        # retains tiny denominators at frequencies next to M/3 even when M is
        # much larger than the interval working precision.
        return (-1 if whole%2 else 1)*iv.sin(iv.pi*iv.mpf(residue)/iv.mpf(denominator))
    def progression(first,step,count):
        if count<=0:return iv.mpc(0)
        exponent=-frequency*(2*first+(count-1)*step)
        residue=exponent%(2*m)
        if residue>m:residue-=2*m
        angle=iv.pi*iv.mpf(residue)/iv.mpf(m)
        phase=iv.mpc(iv.cos(angle),iv.sin(angle))
        return phase*sine_pi(frequency*step*count,m)/sine_pi(frequency*step,m)
    lattice=q-2
    first=1+lattice*ceildiv(lo-1,lattice)
    total=(hi-first)//lattice+1
    # Terminal depth two is canonically owned only when the oldest is not
    # divisible by q. For q=5 also retain the ordinary anchor lattice mod3.
    excluded_base=next(a for a in range(q*lattice) if a%q==0 and a%lattice==1%lattice)
    excluded=excluded_base+q*lattice*ceildiv(lo-excluded_base,q*lattice)
    excluded_count=(hi-excluded)//(q*lattice)+1
    window=progression(first,lattice,total)-progression(excluded,q*lattice,excluded_count)
    weighted=window*mixed/m
    weighted_root=abs(weighted)/iv.sqrt(number)
    need(isfinite(float(weighted_root.b)),"finite outward-rounded terminal-window bound")
    return dict(prefix=prefix,t=t,q=q,sign=sign,frequency=frequency,modulus=m,
                words=number,states=(t+1)**2,
                mixed_normalized_interval=str(normalized),current_normalized_interval=str(current),
                mixed_midpoint_approx=float(normalized.mid),
                below_half=below_half,below_word_square_root=below_sqrt,
                above_word_square_root=bool(normalized > iv.mpf(1)/iv.sqrt(number)),
                band=band,oldest_interval=[lo,hi],window_fourier_magnitude=str(abs(window)),
                window_term_over_sqrt_words=str(weighted_root),
                window_term_over_sqrt_words_approx=float(weighted_root.mid),
                window_below_843e4=bool(weighted_root < iv.mpf(843)/10000))


def main():
    identities=[exact_test(prefix,t,q,sign) for prefix in ((),(2,3,3))
                for t in (1,2,3,4) for q,sign in ((3,1),(3,-1),(5,1))]
    rows=[]
    for t in (4,8,16,32,64):
        near=near_resonance((2,3,3),t)
        m=near["modulus"]
        ff=[near["frequency"],1,3,5,7] if t<=32 else [near["frequency"],1,3]
        ff+=list(dict.fromkeys([m//3,(m+2)//3,m//9,(m+8)//9]))
        for f in ff:
            row=character_test((2,3,3),t,f)
            row["packet_resonant_frequency"]=f==near["frequency"]
            row["frequency_class"]=("paired_word_resonance" if f==near["frequency"] else
                                    ("low" if f<=7 else "terminal_rational"))
            need(row["window_below_843e4"],"whole retained enclosure is below .08430")
            if f==near["frequency"]:need(row["above_word_square_root"],"certified full-type pointwise square-root counterexample")
            rows.append(row)
            print(json.dumps({k:row[k] for k in ("t","frequency_class","mixed_normalized_interval","below_word_square_root","window_term_over_sqrt_words")}),flush=True)
    # Signed and quinary variants are the same exact algebra; no exclusion
    # follows from these finite character evaluations.
    controls=[character_test((2,3,3),8,near_resonance((2,3,3),8,q,sign)["frequency"],q,sign)
              for q,sign in ((3,-1),(5,1))]
    out=dict(exact_identities=identities,character_tests=rows,controls=controls,
             standing="Exact full-order transfer; finite interval character tests only. The interval-weighted uniform estimate is open.")
    (HERE/"full_type_transfer_result.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":main()
