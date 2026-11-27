"""All bounded closing exponents and the coupled all-phase interval."""

from fractions import Fraction
from .common import carry, literal, rank, need


def ceiling(a,b):return -((-a)//b)


def test(c):
    e=tuple(c['source']); xs=c['source_values']; K=len(e); m=c['m']; b=c['b']
    M=max(xs)
    stats=dict(windows=0,closing_exponents=0,unique_q_in_source_box=0,
               long_window_bound=0,integer_closures=0,nonfixed=0,
               nonfixed_inside_source_box=0)
    examples=[]
    for j in range(K):
        rot=e[j:]+e[:j]; x=xs[j:]+xs[:j]
        for t in range(2,K):
            P=rot[:t-1]; S=sum(P); A0=x[0]; C0=m*x[t-1]+b
            br=(1<<S)*C0-m**t*A0
            need(br==b*carry(P+(1,),m) and br*b>0,'complete source affine row')
            coeff=[(1<<(S+1-sum(P[:i])))*m**i for i in range(t)]
            low=max(ceiling(x[i]-M,coeff[i]) for i in range(t))
            high=min((x[i]-1)//coeff[i] for i in range(t))
            need(low<=0<=high,'the actual source is in the interval')
            unique=(low==high==0)
            long=2*m**(t-1)>M-1
            if long:need(unique,'quantitative long-window pruning')
            stats['windows']+=1;stats['unique_q_in_source_box']+=unique
            stats['long_window_bound']+=long
            if b>0:
                kmin=max(1,(m**t).bit_length()-S)
                kmax=(m**t+br).bit_length()-1-S
            else:
                lower=m**t+br
                kmin=max(1,(lower-1).bit_length()-S) if lower>0 else 1
                kmax=(m**t-1).bit_length()-1-S
            for k in range(kmin,kmax+1):
                Dp=(1<<(S+k))-m**t
                need((0<Dp<=br) if b>0 else (br<=Dp<0),
                     'exact finite closing exponent range')
                y0=Fraction(br,Dp)
                q=Fraction((1<<k)*A0-C0,2*Dp)
                need(y0==A0-(1<<(S+1))*q,'inverse-word residue identity')
                need(Fraction(C0-2*m**t*q,A0-(1<<(S+1))*q)==1<<k,
                     'actual endpoint ratio')
                ys=[x[i]-coeff[i]*q for i in range(t)]
                for i in range(t):
                    a=P[i] if i<t-1 else k
                    need(m*ys[i]+b==(1<<a)*ys[(i+1)%t],'all rational rows')
                word=P+(k,)
                integral=y0.denominator==1
                # Odd target closure propagates the whole inverse-word residue.
                need(integral==(q.denominator==1),'coupled integer residue')
                stats['closing_exponents']+=1
                if not integral:continue
                need(q!=0,'proper primitive source window cannot close at source value')
                need(literal(word,m,b)==ys,'actual literal target')
                in_box=all(1<=y<=M for y in ys)
                need(in_box==(low<=q<=high),'exact all-phase source box interval')
                if unique:need(not in_box,'unique-zero interval excludes proper target in box')
                stats['integer_closures']+=1
                nonfixed=rank(word,ys)[0]>1
                stats['nonfixed']+=nonfixed
                stats['nonfixed_inside_source_box']+=nonfixed and in_box
                if nonfixed and len(examples)<3:
                    examples.append(dict(j=j,t=t,k=k,q=str(q),word=word,
                                         values=[str(y) for y in ys],in_box=in_box))
    print(m,b,stats,flush=True)
    return dict(m=m,b=b,K=K,M=M,stats=stats,examples=examples)
