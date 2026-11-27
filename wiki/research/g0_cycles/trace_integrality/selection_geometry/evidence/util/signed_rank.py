"""Correct original primitive ranks in the signed-family exceptional census."""
import json
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path

from algebra import matQ, mm, inv, odd_den
from census import words, carry, numerators, period, canon, need

HERE = Path(__file__).resolve().parents[1] / "output"


def ops(K,A):
    result=[]
    I=[[F(i==j) for j in range(K)] for i in range(K)]
    D=(1<<A)-3**K
    for c in range(1,K):
        for s in range(c*A//K-2, -((-c*A)//K)+3):
            Q=matQ(K,A,c,s)
            Q2=mm(Q,Q)
            Phi=[[I[i][j]-Q[i][j]+Q2[i][j] for j in range(K)] for i in range(K)]
            G=inv(Phi)
            den=lcm(*(x.denominator for row in G for x in row))
            mat=[[int(x*den) for x in row] for row in G]
            odd=den//(den&-den)
            need(odd==odd_den(G),'full common odd denominator')
            result.append((c,s,mat,den,odd,gcd(odd,D)==1))
    return result


def decode(mat,den,odd,e):
    ps=[0]
    for x in e[:-1]:ps.append(ps[-1]+x)
    f=[1<<p for p in ps]
    z=[]
    for row in mat:
        n=sum(a*b for a,b in zip(row,f))
        if n<=0 or n%odd:return None
        n//=odd
        if n&(n-1):return None
        z.append(n.bit_length()-1)
    v=tuple(z[i+1]-z[i] for i in range(len(e)-1))+(sum(e)-z[-1]+z[0],)
    return v if min(v)>0 else None


def run(K,A,heightfails=None):
    D=(1<<A)-3**K
    Os=ops(K,A)
    W=list(words(K,A))
    info={e:(period(e),max(numerators(e))) for e in W}
    tally=dict(K=K,A=A,D=D,words=len(W),primitive_words=0,
               old_descendable=0,true_descendable=0,primitive_descendable=0,
               old_false_sources=0,least_rational_false_descents=0)
    wrong=[]
    least=min(x[1] for x in info.values())
    height_unrepaired=[]
    for e in W:
        if canon(e)!=e:continue
        p,M=info[e]
        tally['primitive_words']+=p*(p==K)
        oldhit=newhit=False
        oldwitness=None
        E=gcd(D,carry(e))
        any_height_repair=False
        for c,s,mat,den,odd,fullunit in Os:
            v=decode(mat,den,odd,e)
            if v is None:continue
            vp,vM=info[v]
            scalar=carry(v)%E==0
            need(not fullunit or scalar,'full-D unit preserves actual source')
            if scalar and (vp,vM)<(p,M):any_height_repair=True
            if not fullunit:continue
            old=vM<M or (vp<K and set(v)!={2})
            new=(vp,vM)<(p,M)
            oldhit|=old
            newhit|=new
            if old and not new and oldwitness is None:
                oldwitness=dict(source=e,target=v,source_rank=[p,str(F(M,D))],
                                target_rank=[vp,str(F(vM,D))],op=[c,s],odd_den=odd)
        tally['old_descendable']+=p*oldhit
        tally['true_descendable']+=p*newhit
        tally['primitive_descendable']+=p*(p==K and newhit)
        tally['old_false_sources']+=p*(oldhit and not newhit)
        tally['least_rational_false_descents']+=p*(M==least and oldhit and not newhit)
        if oldhit and not newhit and len(wrong)<5:wrong.append(oldwitness)
        if heightfails is not None and e in heightfails and not any_height_repair:
            height_unrepaired.append(dict(source=e,E=E,D=D,
                                          q=sum(2*x<M for x in numerators(e)),
                                          spread=str(F(M,min(numerators(e))))))
    tally['primitive_X']=tally['primitive_words']-tally['primitive_descendable']
    print(json.dumps(tally),flush=True)
    return dict(tally,wrong=wrong,height_unrepaired=height_unrepaired)


if __name__=='__main__':
    H=json.loads((HERE/'heights.json').read_text())['cells']
    results=[]
    for row in H:
        fails={tuple(r['source']) for r in row['failures_actual_source']}
        results.append(run(row['K'],row['A'],fails))
    results.append(run(10,16))
    (HERE/'signed_rank.json').write_text(json.dumps(results,indent=2)+'\n')
