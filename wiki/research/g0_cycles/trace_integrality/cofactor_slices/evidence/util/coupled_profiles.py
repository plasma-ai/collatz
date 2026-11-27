"""Full-row profile tests on retained sources, without a new source census.

Checks the symbolic one-phase isolation bound, valuation transfer, the
adjacent-row clipping construction, and coupled two-phase repair.  JSON is
reproducible output, not an independent review or ordinary-source coverage.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import time

from cut_amplitudes import check, data, period
from cofactor_projection import positive_envelopes, valuation, content, canonical
from projection_transport import certify

HERE = Path(__file__).resolve().parents[1]
OUTPUT = HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)


def prefix(e):
    out = [0]
    for x in e[:-1]:
        out.append(out[-1] + x)
    return tuple(out)


def letters(h, A):
    return tuple(h[i+1]-h[i] for i in range(len(h)-1)) + (A+h[0]-h[-1],)


def linop(H, m, A):
    return tuple((H[i+1] if i+1 < len(H) else 2**A*H[0])-m*H[i]
                 for i in range(len(H)))


def profile(H, A):
    q = tuple(valuation(x) for x in H)
    return tuple(x-q[0] for x in q), min(letters(q,A)) > 0


def norm_mod(q, N):
    q = Q(q)
    return q.numerator*pow(q.denominator,-1,N) % N


def polygon_check(m,b,h,A,M,repair,target,ys):
    """Independent cyclic inverse and linear height/rank inequalities."""
    K=len(h);D=2**A-m**K;v=letters(h,A)
    _,_,base=data(m,b,v)
    shifts={repair['i']:repair['z']}
    if repair['kind']=='two':
        shifts[repair['j']]=repair['w']
    t=[Q(2)**shifts.get(s,0) for s in range(K)]
    numerators=[]
    for s in range(K):
        n=base[s]
        for j,z in shifts.items():
            B=Q(b,D)*Q(2)**(h[j]-h[s])
            B*=m**(K-1-j+s) if s<=j else 2**A*m**(s-j-1)
            check(B>0,'positive complete cyclic inverse coefficient')
            n+=B*(Q(2)**z-1)
        check(n/t[s]==ys[s],'two-variable complete inverse reconstruction')
        numerators.append(n)
    legal=all(t[s]<=2**(v[s]-1)*t[(s+1)%K] for s in range(K))
    check(legal==(min(target)>=1),'literal height polygon')
    below=all(n<M*u for n,u in zip(numerators,t))
    check(below==(max(ys)<M),'maximum polygon, with period checked separately')


def isolation():
    for K in range(2,1201):
        p = 3**K
        A = p.bit_length()
        D = 2**A-p
        check(D > 2**(A-K), 'one-height isolation at the least positive A')
        # D-2^(A-K) increases strictly with A. No least-density premise.
        check(2**(A+1)-p-2**(A+1-K) > D-2**(A-K), 'A monotonicity')
    K = 1201
    check(2**(10*K) > 720**10*K**133, 'L328 tail base')
    check(2**10*K**133 > (K+1)**133, 'L328 tail induction')
    return dict(finite_K=[2,1200],tail_K=1201,
                conclusion='D > 2^(A-K) for K>=2, 2^A>3^K; uses qualified L328')


def density_control():
    out=[]
    for K in (17,41,101,1009):
        A=(3**K).bit_length()+1
        e=tuple(((i+1)*A)//K-(i*A)//K for i in range(K))
        D,_,xs=data(3,1,e)
        check(2**A>2*3**K,'outside the least positive density')
        check(min(xs)>Q(K,24),'large minimum rational mechanical control')
        check(period(e)==K,'primitive density control')
        check(all(x.denominator>1 for x in xs),'density controls are not ordinary integer cycles')
        out.append(dict(K=K,A=A,D=D,minimum=str(min(xs)),
                        minimum_lower_bound=str(Q(K,24)),
                        denominator=xs[0].denominator))
    return out


def local_lattice_check():
    # Compare the inherited finite emptiness test with all signed vectors.
    from short_relations import short_relations
    cells=0
    for K in range(2,41):
        for A in range(K+1,2*K):
            D=2**A-3**K
            if D<=1:
                continue
            direct={(s,t) for s in range(1-A,A) for t in range(1-K,K)
                    if (s,t)!=(0,0) and pow(2,s,D)==pow(3,t,D)}
            _,got=short_relations(K,A)
            check(bool(direct)==bool(got),'complete signed relation emptiness')
            cells+=1
    # The claimed "trivial shared modulus" has this printed exception.
    D7=2**12-3**7
    D19=2**31-3**19
    check(gcd(D7,D19)==23,'nontrivial partial cross-density gcd')
    check(cells==320,'all stated signed-lattice cells checked')
    return dict(cells=cells,partial_gcd=[19,7,23])


def adjacent_profile(m,b,e,xs,r):
    S=prefix(e); A=sum(e); K=len(e)
    H=tuple(Q(2)**S[i]*((2**r+m)*xs[i]+b) for i in range(K))
    F=linop(H,m,A)
    explicit=tuple(b*Q(2)**S[i]*(2**r+2**e[i]) for i in range(K))
    check(F==explicit,'every ordinary-source row in adjacent-pair formula')
    h,valid=profile(H,A)
    f=tuple(valuation(v) for v in F)
    valid_F=min(letters(f,A))>0
    check(valid==valid_F,'cofactor/forcing positive-letter equivalence')
    if valid:
        q=tuple(valuation(v) for v in H)
        check(q==f,'complete valuation transfer, including closure')
    if m==3 and b>0 and r>=2:
        predicted=all(not(e[i]==r and e[(i+1)%K]==1) for i in range(K))
        check(valid==predicted,'r>=2 adjacent-pair collision classification')
    if m==3 and b>0 and r==1 and len(set(e))>1 and 1 in e:
        check(not valid,'r=1 end-of-one-run drop')
    return H,h,valid


def repair_profiles(m,b,e,xs,profiles):
    K,A=len(e),sum(e)
    D=2**A-m**K
    E=abs(D)//gcd(abs(D),abs(b))
    source_rank=(period(e),max(xs))
    words={}
    tests=[0,0]
    failure=None
    if K==1:
        # A sole height is common scaling; there is no profile repair.
        _,_,ys=data(m,b,e)
        return dict(profiles=len(profiles),tests=tests,cycles=int(ys[0].denominator==1),
                    descents=[],supported_descents=0,first_failure=None,
                    new_two_phase_pairs=0)
    for h,origin in profiles.items():
        v=letters(h,A)
        check(min(v)>=1,'input positive letters')
        c=[m**(K-1-i)*2**h[i] for i in range(K)]
        R=sum(c)
        word_hits={}
        phase_options={}
        for i in range(K):
            lo=(h[i-1] if i else h[-1]-A)+1-h[i]
            hi=(h[i+1] if i+1<K else A)-1-h[i]
            check(hi-lo<=A-K,'legal single-phase width')
            zs=[]
            for z in range(lo,hi+1):
                hz=list(h); hz[i]+=z
                target=letters(hz,A)
                pred=(R+c[i]*(pow(2,z,E)-1))%E==0
                tests[0]+=1
                if pred:
                    zs.append(z)
                    word_hits[target]=dict(kind='one',i=i,z=z,profile=h,origin=origin)
            phase_options[i]=zs
            if E>2**(A-K)-1:
                check(len(zs)<=1,'unique admitted one-phase height')
            if failure is None and not zs and lo<hi:
                failure=dict(h=h,i=i,bounds=[lo,hi],E=E,
                             rhs=(1-R*pow(c[i],-1,E))%E,
                             powers=[pow(2,z,E) for z in range(lo,hi+1)])
        # Each changed native height lies within A-K of its old height
        # relative to any unchanged phase. K>=3 ensures one exists.
        if K>=3:
            B=A-K
            for i,j in combinations(range(K),2):
                for z,w in product(range(-B,B+1),repeat=2):
                    if z==0 or w==0:
                        continue
                    d=[0]*K;d[i]=z;d[j]=w
                    target=tuple(v[k]+d[(k+1)%K]-d[k] for k in range(K))
                    if min(target)<1:
                        continue
                    tests[1]+=1
                    residual=(R+c[i]*(pow(2,z,E)-1)+c[j]*(pow(2,w,E)-1))%E
                    if residual:
                        continue
                    word_hits.setdefault(target,dict(kind='two',i=i,j=j,z=z,w=w,
                                                      profile=h,origin=origin))
        for target,origin2 in word_hits.items():
            _,_,ys=data(m,b,target)
            check(all(y>0 and y.denominator==1 and y.numerator%2 for y in ys),
                  'all admitted candidates are positive odd integral')
            check(all(m*ys[i]+b==2**target[i]*ys[(i+1)%K] for i in range(K)),
                  'all literal target rows including wrap')
            polygon_check(m,b,h,A,max(xs),origin2,target,ys)
            t=period(target)
            key=canonical(tuple(int(y) for y in ys[:t]))
            rec=dict(word=target,states=ys,rank=(t,max(ys)),repair=origin2)
            old=words.get(key)
            if old is None or (old['repair']['kind']=='two' and origin2['kind']=='one'):
                words[key]=rec
    desc=[r for r in words.values() if r['rank']<source_rank and r['rank'][0]>1]
    certified=[]
    for r in desc:
        certificate=certify(m,b,list(e),list(r['word']))
        r['support']=certificate
        if certificate['supported']:
            certified.append(r)
    return dict(profiles=len(profiles),tests=tests,cycles=len(words),
                descents=desc,supported_descents=len(certified),first_failure=failure,
                new_two_phase_pairs=sum(r['repair']['kind']=='two' for r in desc))


def check_H_rows(m,b,H,A):
    q=tuple(valuation(h) for h in H)
    F=linop(H,m,A)
    qF=tuple(valuation(f) for f in F)
    valid=min(letters(q,A))>0
    check(valid==(min(letters(qF,A))>0),'valuation transfer at actual cofactor')
    if not valid:
        return False
    check(q==qF,'valid forcing valuations equal cofactor valuations')
    Qs=[Q(2)**p for p in q]
    n=[h/u for h,u in zip(H,Qs)]
    a=[f/u for f,u in zip(F,Qs)]
    check(all(z.denominator==1 and z.numerator%2 for z in n+a),
          'full dyadic cofactor odd parts and forcing coefficients')
    K=len(H);D=2**A-m**K
    h=[p-q[0] for p in q]
    c=[m**(K-1-i)*2**h[i] for i in range(K)]
    check(D*n[0]==sum(ci*ai for ci,ai in zip(c,a)),
          'all ordered rows telescope with no mode discarded')
    check((sum(c)*b+sum(ci*(ai-b) for ci,ai in zip(c,a)))==D*n[0],
          'full conductor defect identity')
    if b==1 and D>0:
        check(all(ai>=1 and (ai-1)%2==0 for ai in a),
              'ordinary nonnegative even defects')
    return True


def controls():
    sources=json.loads((HERE/'assets/inputs.json').read_text())
    sources += [dict(m=3,b=1,e=[2])]
    out=[]
    for src in sources:
        m,b,e=src['m'],src['b'],tuple(src['e'])
        _,_,xx=data(m,b,e)
        sign=1 if xx[0]>0 else -1
        xs=tuple(int(sign*x) for x in xx);b_eff=sign*b
        check(all(x.denominator==1 for x in xx),'retained actual integer source')
        A=sum(e)
        profiles={}
        adjacent=[]
        # This is a symbolic row family, not a word census.
        for r in range(1,max(e)+2):
            H,h,valid=adjacent_profile(m,b_eff,e,xs,r)
            adjacent.append(dict(r=r,valid=valid,profile=h))
            if valid:
                check_H_rows(m,b_eff,H,A)
                profiles.setdefault(h,dict(kind='adjacent',r=r,H=H))
        # Re-form the previously specified arithmetic envelopes from source rows.
        # The new operation is coupled repair; the set of sources is unchanged.
        envelopes=positive_envelopes(m,b_eff,e,xs)
        valid_count=0
        for H,origin in envelopes.items():
            if check_H_rows(m,b_eff,H,A):
                h,_=profile(H,A);valid_count+=1
                profiles.setdefault(h,dict(kind='envelope',H=H,origin=origin))
        repaired=repair_profiles(m,b_eff,e,xs,profiles)
        rec=dict(m=m,b=b,b_eff=b_eff,e=e,sign=sign,
                 source_rank=(period(e),max(xs)),adjacent=adjacent,
                 envelope_count=len(envelopes),valid_envelopes=valid_count,repair=repaired)
        out.append(rec)
        print('source',m,b,len(e),'profiles',len(profiles),
              'descents',len(repaired['descents']),
              'two-only',repaired['new_two_phase_pairs'],
              'supported',repaired['supported_descents'],flush=True)
    return out


def counterexamples():
    # Extra integral cone data still does not force an admitted height.
    H=(Q(7),Q(22),Q(68));A=5
    check(check_H_rows(3,1,H,A),'ordinary-operator cone control')
    h,_=profile(H,A)
    rec=repair_profiles(3,1,(1,1,3),(7,11,17),{h:dict(kind='cone',H=H)})
    check(rec['cycles']==0,'no one- or two-phase repair in the full (3,5) word cell')
    return dict(H=H,forcing=linop(H,3,A),repair=rec)


def main():
    started=time.monotonic()
    results=dict(isolation=isolation(),density=density_control(),
                 lattice_small=local_lattice_check(),cone=counterexamples())
    print('symbolic bound, density control, and small lattice checks passed',flush=True)
    results['controls']=controls()
    controls_out=results['controls']
    check(sum(r['envelope_count'] for r in controls_out)==2593,'fixed cofactor family size')
    check(sum(r['valid_envelopes'] for r in controls_out)==1056,'legal cofactor family size')
    check(sum(r['repair']['profiles'] for r in controls_out)==214,'all source-counted profiles')
    check([sum(r['repair']['tests'][i] for r in controls_out) for i in (0,1)]==[3769,9605],
          'complete one-height and nonzero coupled test counts')
    desc=[t for r in controls_out for t in r['repair']['descents']]
    check(len(desc)==49 and all(t['support']['supported'] for t in desc),
          'all forty-nine pairs retain full signed support')
    check(sum(r['repair']['new_two_phase_pairs'] for r in controls_out)==29,
          'twenty-nine pairs absent from the whole one-height family')
    check(sum(t['support']['matrix_rank']<len(t['word']) for t in desc)==4,
          'four singular source certificates')
    check(sum(t['rank'][0]<len(t['word']) for t in desc)==6,
          'six primitive-period decreases')
    results['seconds']=time.monotonic()-started
    (OUTPUT/'coupled_profiles.json').write_text(json.dumps(results,indent=2,default=str)+'\n')
    print('PASS seconds',results['seconds'],flush=True)


if __name__=='__main__':
    main()
