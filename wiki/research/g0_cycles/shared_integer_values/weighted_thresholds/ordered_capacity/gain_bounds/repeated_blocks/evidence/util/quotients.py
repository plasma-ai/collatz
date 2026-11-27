"""Exact denominator and endpoint-lattice tests for block quotient coupling."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import json
from pathlib import Path
from .common import affine, actual_cycle, need


def rational_cycle(word, m=3, c=1):
    A,B,C=affine(word,m)
    need(A!=B,'nonzero return determinant')
    x=Q(c*C,B-A)
    xs=[]
    for e in word:
        xs.append(x)
        x=(m*x+c)/(1 << e)
    need(x==xs[0],'rational closure')
    return xs


def block_data(xs, word, cuts, m=3, c=1):
    q=xs[0].denominator
    out=[]
    for start,stop in zip(cuts,cuts[1:]):
        pi=word[start:stop]
        A,B,N=affine(pi,m)
        D=A-B
        x=xs[start]
        z=xs[stop % len(xs)]
        k=Q(D*x+c*N,2*B)
        need(k.denominator==q//gcd(q,D),'exact reduced denominator of block quotient')
        need(Q(2*B*k-c*N,D)==x,'source reconstruction')
        need(Q(2*A*k-c*N,D)==z,'shared endpoint reconstruction')
        row=dict(start=start,stop=stop,word=pi,A=A,B=B,N=N,D=D,
                 x=str(x),z=str(z),k=str(k),denominator=k.denominator)
        if k.denominator==1:
            row['source_congruence_residue']=(2*B*int(k)-c*N)%abs(D)
        out.append(row)
    for i,row in enumerate(out):
        nxt=out[(i+1)%len(out)]
        k=Q(row['k']); kk=Q(nxt['k'])
        need(2*nxt['D']*row['A']*k-2*row['D']*nxt['B']*kk
             ==c*(nxt['D']*row['N']-row['D']*nxt['N']),
             'common-endpoint quotient junction')
    return out


def check():
    # A literal +1 rational cycle with every block charge integral. Its
    # blocks have common nonunit D factors, so charge integrality alone
    # is weaker than endpoint integrality.
    controls=[]
    witnesses=[]
    for seed,m,c in ((1,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),
                      (187,3,5),(347,3,5),(217,3,59)):
        ps,w=actual_cycle(seed,m,c)
        xs=list(map(Q,ps))
        native=block_data(xs,w,list(range(len(w)+1)),m,c)
        need(all(r['denominator']==1 and r['source_congruence_residue']==0
                 for r in native),'native controls meet the complete integer lattice')
        controls.append(dict(seed=seed,m=m,c=c,phases=len(w)))
        if m==3 and c>1:
            qs=[Q(p,c) for p in ps]
            residue=ps[0]%c
            cuts=[i for i,p in enumerate(ps) if p%c==residue]+[len(w)]
            need(cuts[0]==0,'rooted residue-return partition')
            rows=block_data(qs,w,cuts,m,1)
            need(all(r['denominator']==1 for r in rows),'all partition charges are integers')
            need(any(r['source_congruence_residue']!=0 for r in rows),
                 'endpoint reconstruction still loses literal integers')
            witnesses.append(dict(seed=seed,offset=c,denominator=qs[0].denominator,
                                  values=[str(x) for x in qs],cuts=cuts,blocks=rows))
    need(Q(Q(187,5)+1,32)==Q(6,5),'primitive four-ascent charge retains denominator five')
    need(Q(5*Q(187,5)+5,32)==6,'imprimitive regrouping cancels the denominator')
    # Test the denominator statement on every nontrivial two-block split
    # of every positive rational cycle with word length <=7, alphabet1..3.
    cases=0; cancelling=0
    for K in range(2,8):
        for w in product((1,2,3),repeat=K):
            if 3**K>=2**sum(w):
                continue
            xs=rational_cycle(w)
            for cut in range(1,K):
                rows=block_data(xs,w,[0,cut,K])
                g=gcd(*(r['D'] for r in rows))
                q=xs[0].denominator
                need(all(r['denominator']==1 for r in rows)==(g%q==0),
                     'all integer charges iff reduced denominator divides common block gcd')
                if q>1 and all(r['denominator']==1 for r in rows):
                    cancelling+=1
                cases+=1
    result=dict(controls=controls,normalized_counterexamples=witnesses,
                complete_two_block_tests=cases,denominator_cancellations=cancelling)
    need(cases==15871 and cancelling==60,
         "complete finite two-block domain and cancellation count")
    return result
