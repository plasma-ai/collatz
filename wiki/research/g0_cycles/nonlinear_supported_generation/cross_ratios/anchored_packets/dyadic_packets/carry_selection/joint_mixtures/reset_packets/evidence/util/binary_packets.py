"""Two binary-source generators with one exact positive dyadic anchor."""
from fractions import Fraction as F
from pathlib import Path
import json
from arithmetic import carry,disc,orbit,need
from affine import pref

E=tuple(map(int,'12211121122'))
VE=tuple(map(int,'11211321211'))
FWORD=tuple(map(int,'1222'))
VF=tuple(map(int,'2131'))
R=(1,2,2)
VR=(1,3,1)
S=FWORD+R
VS=VF+VR
PRE=(1,2,2)
P,C,Q=39,19,32


def h(x):return F(P*x+C,Q)


def witness(u,v,j,k):
    need(len(u)==len(v) and sum(u)==sum(v),'packet clocks')
    need(Q*carry(v)==P*carry(u)+C*disc(u),'functional packet')
    src=pref(u);dst=[(a*F(P,Q),a*F(C,Q)+b) for a,b in pref(v)]
    need((src[1][0]+3*src[2][0])/4==F(P,Q),'convex slope')
    need((src[1][1]+3*src[2][1])/4==F(C,Q),'convex intercept')
    for a,b in src:
        da,db=src[j][0]-a,src[j][1]-b
        need(da>=0 and 17*da+db>=0,'complete source peak')
    for a,b in dst:
        da,db=dst[k][0]-a,dst[k][1]-b
        need(da>=0 and 17*da+db>=0,'complete target peak')
    da,db=src[j][0]-dst[k][0],src[j][1]-dst[k][1]
    need(da>0 and 17*da+db>0,'strict packet peak')
    # Exact ordinary window, including the next common anchor prefix.
    word=u+PRE;A=sum(word);mod=2**(A+1)
    x=((2**A-carry(word))*pow(3**len(word),-1,mod))%mod
    while x<17:x+=mod
    xs=[x]
    for a in word:
        z=3*xs[-1]+1;need((z&-z).bit_length()-1==a,'source valuation');xs.append(z>>a)
    z=h(x);need(z.denominator==1 and z.numerator%2,'integer anchor')
    zs=[int(z)]
    for a in v:
        z=3*zs[-1]+1;need((z&-z).bit_length()-1==a,'target valuation');zs.append(z>>a)
    need(F(zs[-1])==h(xs[len(u)]),'exact shared endpoint')
    need(max(zs)<xs[j],'ordinary peak witness')
    # The actual donor blocks straddle the next source prefix. Both have
    # the same clock, so the initial weights return unchanged.
    d1=word[1:len(u)+1];d2=word[2:len(u)+2]
    need(sum(d1)==sum(d2)==sum(u),'donor clock')
    need(carry(d1)+3*carry(d2)==4*carry(v),'literal donor carry')
    return dict(source_word=u,target_word=v,clock=[len(u),sum(u)],D=disc(u),C_u=carry(u),C_v=carry(v),
                donor_words=[d1,d2],source_peak_phase=j,target_peak_phase=k,
                source_peak=list(map(str,src[j])),target_peak=list(map(str,dst[k])),
                peak_difference=list(map(str,(da,db))),source=xs,target=zs)


def cycle_test(n,m,contract='F'):
    # A balanced order of the two packet types keeps the normalized phases
    # comparable. This chooses source packets before making the target.
    types=[((i+1)*n//(n+m)-i*n//(n+m)) for i in range(n+m)]
    ff,vf=(FWORD,VF) if contract=='F' else (S,VS)
    w=tuple(a for t in types for a in (E if t else ff))
    v=tuple(a for t in types for a in (VE if t else vf))
    need(disc(w)>0,'positive assembled clock')
    xs=orbit(w);zs=orbit(v);pos=0
    for t in types:
        u,vv=(E,VE) if t else (ff,vf)
        need(zs[pos]==h(xs[pos]),'cyclic packet join')
        need(zs[pos]==(xs[(pos+1)%len(w)]+3*xs[(pos+2)%len(w)])/4,'positive source boundary')
        pos+=len(u)
    if min(xs)>=17:need(max(zs)<max(xs),'least-maximum native first test')
    return dict(n=n,m=m,contract=contract,types=types,source_word=w,target_word=v,l=len(w),A=sum(w),
                source_min=str(min(xs)),source_max=str(max(xs)),target_max=str(max(zs)),
                source_class=xs[0].denominator,target_class=zs[0].denominator,
                above17=min(xs)>=17,strict_max=max(zs)<max(xs))


def main():
    result={'F':witness(FWORD,VF,1,2),'E':witness(E,VE,9,5),'S':witness(S,VS,1,2)};tests=[]
    # The bare 122 packet is literal but fails its unguarded peak.
    need(Q*carry(VR)==P*carry(R)+C*disc(R),'bare R literal identity')
    need(3*h(F(23,5))+1==2*F(49,5),'native-5 peak control retained')
    # Three preceding exponent-2 contractions give (64*x-37)/27.
    for x in (F(17),F(100)):
        need(F(64*x-37,27)-(3*h(x)+1)/2==F(937*x-4771,1728),'R preceding guard identity')
    for contract in ('F','S'):
        ff=FWORD if contract=='F' else S
        for n in range(1,21):
            m=1
            while 2**(16*n+sum(ff)*m)<=3**(11*n+len(ff)*m):m+=1
            z=cycle_test(n,m,contract);tests.append(z)
            print('cyclic',json.dumps({k:z[k] for k in ('n','m','contract','l','A','source_min','source_max','target_max','above17','strict_max')}),flush=True)
            if z['above17']:break
    result['cyclic_tests']=tests
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(result,indent=1))
    print('packets',json.dumps({a:{k:b[k] for k in ('source_word','target_word','D','C_u','C_v','source_peak','target_peak','peak_difference','source','target')} for a,b in result.items() if a in ('E','F','S')}),flush=True)


if __name__=='__main__':main()
