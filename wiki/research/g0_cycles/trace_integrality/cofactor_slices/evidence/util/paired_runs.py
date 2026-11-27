"""Source-derived paired-run multiplier, exact prime powers and rank.

Seven named algebraic fixtures test the symbolic law; no source census is
performed.  The two obstructed fixtures receive the already defined coupled
repair.  Only the best supported repaired witness is claimed as transported.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json

from cut_amplitudes import check, data, period
from coupled_profiles import prefix, letters, linop, norm_mod, polygon_check
from projection_transport import certify

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE/"output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def shift(F,A):
    return tuple(F[1:])+(2**A*F[0],)


def verify_multiplier(F,V,A):
    # Y^2(Y+2)V = 4(Y^2+8)F; neither a field projection nor an
    # inversion of the source mass matrix is used.
    YF=shift(F,A);YYF=shift(YF,A)
    YV=shift(V,A);YYV=shift(YV,A);YYYV=shift(YYV,A)
    check(tuple(a+2*b for a,b in zip(YYYV,YYV))==
          tuple(4*a+32*b for a,b in zip(YYF,F)),
          'full cyclic multiplier identity')
    K=len(F)
    check(2**A!=(-2)**K,'Y+2 invertible on every rational mode')


def repaired_fixture(m,b,e,xs,h):
    K,A=len(e),sum(e)
    D=2**A-m**K;E=D//gcd(D,b)
    source_rank=(period(e),max(xs))
    c=[m**(K-1-i)*2**h[i] for i in range(K)]
    R=sum(c);base=letters(h,A)
    candidates={}
    tested=0
    for i,j in combinations(range(K),2):
        # A complete bound relative to an unchanged phase (K>=3).
        for z,w in product(range(K-A,A-K+1),repeat=2):
            if z==w==0:
                continue
            hz=list(h);hz[i]+=z;hz[j]+=w
            v=letters(hz,A)
            if min(v)<1:
                continue
            tested+=1
            predicted=(R+c[i]*(pow(2,z,E)-1)+c[j]*(pow(2,w,E)-1))%E==0
            if not predicted:
                continue
            _,_,ys=data(m,b,v)
            check(all(y>0 and y.denominator==1 and y.numerator%2 for y in ys),
                  'complete admission of repaired positive odd word')
            for s in range(K):
                check(m*ys[s]+b==2**v[s]*ys[(s+1)%K],'all repaired literal rows')
            rank=(period(v),max(ys))
            if rank<source_rank and rank[0]>1:
                rec=dict(word=v,states=ys,rank=rank,repair=dict(kind='two',i=i,j=j,z=z,w=w))
                candidates.setdefault(v,rec)
    best=None
    replayed=0
    for rec in sorted(candidates.values(),key=lambda c:c['rank']):
        replayed+=1
        proof=certify(m,b,list(e),list(rec['word']))
        polygon_check(m,b,h,A,max(xs),rec['repair'],rec['word'],rec['states'])
        if proof['supported']:
            best=dict(**rec,support=proof)
            break
    return dict(tested=tested,descending_words=len(candidates),replayed=replayed,best=best)


def fixture(twos,repair=False):
    e=tuple(v for t in twos for v in (1,1)+(2,)*t)
    K,A=len(e),sum(e)
    D,c,unit=data(3,1,e)
    check(D>0,'positive cell')
    E=gcd(D,sum(c));b=D//E
    _,_,xs=data(3,b,e)
    check(all(x.denominator==1 and x.numerator%2 for x in xs),'actual integer source')
    J=[];pos=0
    for t in twos:
        check(t>=2,'paired-run domain')
        J.append(pos);pos+=2+t
    mask=[0]*K
    for j in J:
        for d in (1,2,3):
            check(mask[(j+d)%K]==0,'disjoint smoothing blocks')
            mask[(j+d)%K]=1
    S=prefix(e)
    h=tuple(S[i]+mask[i] for i in range(K))
    v=letters(h,A)
    check(min(v)>=1,'literal positive target word')
    _,cv,ys=data(3,b,v)
    RJ=sum(c[i] for i in J)
    RP=sum(c[i] for i,p in enumerate(mask) if p)
    RT=sum(c[i] for i,a in enumerate(e) if a==1)
    check(RT%E==0,'integer neutral cut from actual source')
    check((3*RT-5*RJ)%E==0,'paired first-one sums')
    check((27*RP-46*RJ)%E==0,'three-phase block smoothing charge')
    check((5*RJ)%E==0,'all but one possible five-adic digit transferred')
    admitted=all(y.denominator==1 for y in ys)
    check(admitted==(RJ%E==0),'full prime-power admission, no first-order shortcut')
    for j in J:
        check((xs[j]-b)%18==0,'two preceding down steps and odd source states')
        check(ys[j]==b+Q(68,45)*(xs[j]-b),'exact affine source-state law at each first one')
    check(admitted==all((xs[j]-b)%5==0 for j in J),'actual-state fifth after all full-conductor cancellation')
    if gcd(E,5)==1:
        check(admitted,'all-mode source admission when five is a unit')
    F=tuple(2**s for s in S);V=tuple(2**q for q in h)
    verify_multiplier(F,V,A)
    C=tuple(F[i]*xs[i] for i in range(K))
    Y=tuple(V[i]*ys[i] for i in range(K))
    verify_multiplier(C,Y,A)
    check((45*sum(cv)-68*sum(c))%D==0,'selected scalar of full multiplier')
    # Positive cut decomposition and the quantitative maximum bound.
    check(all(x>b for x in xs),'positive nonconstant binary cycle lies above b')
    k0=Q(b*RP,D)
    ks=[];current=k0
    for a,p in zip(e,mask):
        ks.append(current);current=(3*current+b*p)/2**a
    check(current==k0,'complete cut closure')
    for i,p in enumerate(mask):
        check(0<ks[i]<xs[i],'positive proper cut')
        pred=(xs[i]+ks[i])/(2 if p else 1)
        check(pred==ys[i],'exact smoothed state law')
        if not p:
            check(ys[i]<=Q(119,73)*xs[i],'block comparison at every unraised phase')
            check(ys[i]-b==Q(68,45)*(xs[i]-b),'exact centered block comparison')
            check(xs[i]<=Q(9*max(xs)+7*b,16),'two completed down steps before every unraised phase')
    check(max(ys)<=b+Q(17,20)*(max(xs)-b)<max(xs),'uniform strict rational maximum descent')
    check(period(v)==period(e),'invertible full-algebra multiplier retains primitive period')
    if admitted:
        support=certify(3,b,list(e),list(v))
        check(support['supported'],'complete signed source support, including singular modes')
    else:
        support=None
    result=dict(twos=twos,m=3,b=b,e=e,D=D,E=E,source=xs,source_rank=(period(e),max(xs)),
                J=J,mask=mask,profile=h,word=v,target=ys,target_rank=(period(v),max(ys)),
                RJ=RJ,RJ_mod_E=RJ%E,RP_mod_E=RP%E,admitted=admitted,support=support)
    if repair:
        result['coupled']=repaired_fixture(3,b,e,xs,h)
        # Repair by smoothing only selected whole paired-one blocks.  Empty
        # selection is the source rotation; all selections are tested.
        partial=[]
        admitted_blocks=[]
        for bits in product((0,1),repeat=len(J)):
            p=[0]*K
            for j,bit in zip(J,bits):
                p[j+1]=p[j+2]=1
                p[j+3]=bit
            hh=tuple(s+t for s,t in zip(S,p))
            w=letters(hh,A)
            _,_,zz=data(3,b,w)
            charge=sum(c[j] for j,bit in zip(J,bits) if bit)
            okay=all(z.denominator==1 for z in zz)
            check(okay==(charge%E==0),'selected-block full-residual equivalence')
            rank=(period(w),max(zz))
            if okay:
                admitted_blocks.append(dict(blocks=bits,word=w,rank=rank,charge=charge))
            if okay and rank<(period(e),max(xs)) and rank[0]>1:
                proof=certify(3,b,list(e),list(w))
                partial.append(dict(blocks=bits,charge=charge,word=w,rank=rank,support=proof))
        result['selected_blocks']=dict(tests=2**len(J),residues=[c[j]%E for j in J],
                                       admitted=admitted_blocks,descents=partial)
        check(len(admitted_blocks)==1 and not any(admitted_blocks[0]['blocks']),
              'only the original rotation survives the two selected-block control tests')
    return result


def binary_two_height_isolation():
    # Uses L328 with its recorded literature qualification. No
    # least-positive-density premise is used.
    exceptions=[]
    for K in range(2,1201):
        A=(3**K).bit_length()
        A+=(3*K-A)%4
        if A>=2*K:
            continue
        D=2**A-3**K
        check(D%5==0,'least positive full-five density')
        bound=max(52,2*(3**(K//2)+4**(K//2)))
        if D//5<=bound:
            exceptions.append((K,A))
    check(exceptions==[(3,5),(6,10)],'only two small cells survive the sparse bound')
    K=1201
    check(3**(10*K)>2**(10*K)*14400**10*K**133,'two-height L328 tail base')
    check(3**10*K**133>2**10*(K+1)**133,'two-height tail induction')
    counts=[]
    for K,A in exceptions:
        words=0
        for cuts in combinations(range(1,A),K-1):
            positions=(0,)+cuts+(A,)
            word=tuple(positions[i+1]-positions[i] for i in range(K))
            D,c,_=data(3,1,word)
            words+=1
            check(sum(c)%D!=0,'no ordinary source in the small exceptional cell')
        counts.append((K,A,words))
    # All adjacent legal changes of a binary base.  The common unchanged
    # neighbors bound z in [-1,2], w in [-2,1]; clearing quarters gives 52.
    local=0
    for a,b,c in product((1,2),repeat=3):
        for z,w in product(range(-2,3),repeat=2):
            if z==w==0 or min(a+z,b+w-z,c-w)<1:
                continue
            N=4*(3*(Q(2)**z-1)+2**b*(Q(2)**w-1))
            check(N.denominator==1 and 0<abs(N)<=52,
                  'adjacent sparse numerator is nonzero and bounded')
            local+=1
    return dict(finite_K=[2,1200],tail_K=1201,exceptions=counts,local_adjacent_cases=local)


def main():
    specs=[((3,),False),((4,),True),((2,4),False),((2,5),False),((3,4),False),
           ((8,),False),((2,3,3,4,4),True)]
    out=[]
    for ts,repair in specs:
        r=fixture(ts,repair)
        out.append(r)
        print('fixture',ts,'K',len(r['e']),'E',r['E'],'source b',r['b'],
              'admitted',r['admitted'],'ranks',r['source_rank'],r['target_rank'],flush=True)
        if repair:
            c=r['coupled']
            print('coupled',c['tested'],'descending words',c['descending_words'],
                  'best',None if c['best'] is None else c['best']['rank'],flush=True)
    q=out[-1]
    check(q['E']==25 and q['RJ_mod_E']==15 and q['RP_mod_E']==20,
          'five squared obstruction passes first-order and fails full modulus')
    check(all(y.denominator==5 for y in q['target']), 'retained missing fifth in every target state')
    for r,tests,words,maximum,delta in (
        (out[1],70,2,559,26),
        (q,1306,18,1876991080463,128849018880),
    ):
        repair=r['coupled']
        check((repair['tested'],repair['descending_words'],repair['replayed'])==(tests,words,1),
              'exact coupled-repair scope and signed replay count')
        best=repair['best']
        check(best['rank']==(len(r['e']),Q(maximum)), 'retained best repair rank')
        shifts=best['repair']
        change=Q(0)
        for phase,height in ((shifts['i'],shifts['z']),(shifts['j'],shifts['w'])):
            change+=3**(len(r['e'])-1-phase)*2**r['profile'][phase]*(Q(2)**height-1)
        change=norm_mod(change,r['D']//5)
        check(change==delta,'changed-forcing repair does not preserve D/5')
        repair['carry_change_mod_D_over_5']=change
    check(q['selected_blocks']['residues']==[18,17,14,13,3],
          'full-square selected-block charges')
    check(q['coupled']['best']['support']['coefficient_denominator']==1087881,
          'complete signed coefficient denominator for full-square repair')
    bound=binary_two_height_isolation()
    (OUTPUT/'paired_runs.json').write_text(json.dumps(dict(fixtures=out,isolation=bound),indent=2,default=str)+'\n')
    print('PASS: paired-run full-algebra source transfer, strict rank and five-adic obstruction')


if __name__=='__main__':
    main()
