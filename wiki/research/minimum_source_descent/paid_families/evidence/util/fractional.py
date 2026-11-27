"""H1 compiler repair: allow forced ternary denominators at later states.

The initial u is an odd integer, but u'=u*3^e may lie in Z[1/3].
The correct necessary integrality condition is u'*D(R) in Z, NOT u' in Z.
All source prefixes and donor histories are retained in literal replay.
"""

from .checks import need
from fractions import Fraction as F
import json,random,time
import numpy as np
from .words import D1,info,source,follow
from . import decoder as W

A=10;L=14;W.AMAX=A;W.L=L

def v3int(n):
    k=0
    while n%3==0:n//=3;k+=1
    return k

def v3(x):return v3int(x.numerator)-v3int(x.denominator)

def transitions(states,R):
    l,o,_=info(R);D=D1(R);vD=v3int(D);bound=3**(l+A-1)
    out={}
    for a,u in states:
        u=F(u)
        for e in range(-v3(u)-vD,l+A-o-a+1):
            up=u*F(3)**e;op=o+a+e;Dp=up*D
            if op<0 or Dp>bound:continue
            need((Dp.denominator==1), 'exact obligation: Dp.denominator == 1')
            rp=W.decode_word(int(Dp),op)
            if rp and rp.startswith('0') and 1-l<=len(rp)-l<=A:
                out.setdefault((len(rp)-l,up),((a,u),rp))
    return out

def replay(tape,layers,final):
    states=[final];outputs=[]
    for i in range(len(tape),0,-1):
        prev,w=layers[i][states[-1]];states.append(prev);outputs.append(w)
    states.reverse();outputs.reverse();d=13
    bits=''.join('1'*d+r for r in tape)+'1'*16
    n=source(bits)+2**len(bits);alpha0=states[0][1]*F(2)**(-states[0][0])
    b=alpha0*(n+1)-1
    need((b.denominator==1 and 0<b<n), 'exact obligation: b.denominator == 1 and 0 < b < n')
    x,y=n,int(b);cx=cy=F(1)
    for r,rp,(a,u),(ap,up) in zip(tape,outputs,states,states[1:]):
        wi,wo='1'*d+r,'1'*(d-a)+rp
        x,y=follow(x,wi),follow(y,wo)
        ni,oi,_=info(wi);no,oo,_=info(wo)
        cx*=F(3**oi,2**ni);cy*=F(3**oo,2**no)
        alpha=up*F(2)**(-ap)
        need((y+1==alpha*(x+1) and cy/cx==alpha/alpha0), 'exact obligation: y + 1 == alpha * (x + 1) and cy / cx == alpha / alpha0')
    return dict(tape=tape,states=[[a,str(u)] for a,u in states],outputs=outputs,
                price=str(alpha0),source=str(n),donor=str(b))

def census():
    words=['0'+format(i,'013b') for i in range(8192)]
    Ds=np.array([D1(w) for w in words],dtype=np.int64)
    Os=np.array([w.count('1') for w in words],dtype=np.int64)
    old=np.zeros(8192,dtype=bool);new=old.copy();bound=3**(L+A-1)
    need(int(Ds.min()) > 0, 'positive deposits in the decoder domain')
    need((bound // int(Ds.min())) * int(Ds.max()) < 2 ** 54,
         'positive-exponent products fit in the declared int64 bound')
    need((2 ** A - 1) * int(Ds.max()) < 2 ** 54 and 3 ** 39 < 2 ** 63,
         'negative-exponent products and power lookup fit in int64')
    maxv=max(v3int(int(d)) for d in Ds)
    for a in range(1,A+1):
        for u in range(1,2**a,2):
            vu=v3int(u)
            for e in range(-vu-maxv,L+A-a+1):
                if e<0:
                    den=3**(-e);raw=u*Ds
                    valid=raw%den==0;Dp=raw//den
                else:
                    up=u*3**e
                    if up>bound//int(Ds.min()):break
                    Dp=up*Ds;valid=np.ones(8192,dtype=bool)
                op=Os+a+e
                valid &= (op>=0)&(op<=L+A)&(Dp<=bound)
                ln=W.decode_len(Dp,np.where(valid,op,-1))
                ok=(ln>=1)&(ln<=L+A)
                new|=ok
                if e>=-vu:old|=ok
    need((int(old.sum())==5749), 'exact obligation: int(old.sum()) == 5749')
    return words,dict(old_integer_exit=int(old.sum()),ternary_exit=int(new.sum()),
                      added_words=[words[i] for i in np.flatnonzero(new&~old)])

def main():
    start=time.monotonic();words,result=census()
    print('first-exit counts',result['old_integer_exit'],result['ternary_exit'],flush=True)
    initial={(a,F(u)):None for a in range(1,A+1) for u in range(1,2**a,2)}
    rng=random.Random(441);counts={k:[0,0] for k in [1,2,3,4,6,8,12]};examples=[]
    for trial in range(120):
        tape=[rng.choice(words) for _ in range(12)];layers=[initial]
        merged=False
        for k,r in enumerate(tape,1):
            layers.append(transitions(layers[-1],r));merged|=(0,F(1)) in layers[-1]
            if k in counts:counts[k][0]+=bool(layers[-1]);counts[k][1]+=bool(layers[-1]) and merged
            if len(examples)<10 and layers[-1] and any(u.denominator>1 for a,u in layers[-1]):
                final=next(s for s in layers[-1] if s[1].denominator>1)
                examples.append(replay(tape[:k],layers,final))
            if not layers[-1]:break
    # A complete symbolic two-stretch join missed by the integer-u compiler.
    layers=[{(1,F(1)):None}]
    for r in ['00','00']:layers.append(transitions(layers[-1],r))
    need(((0,F(1)) in layers[-1]), 'exact obligation: (0, F(1)) in layers[-1]')
    need(result['ternary_exit']==5749 and result['added_words']==[], 'fractional first-exit census')
    need({k:v[0] for k,v in counts.items()}=={1:73,2:62,3:58,4:57,6:57,8:57,12:57}, 'nested fractional live counts')
    need(all(counts[k][1]==57 for k in (4,6,8,12)), 'all later survivors have a join')
    need(len(examples)==10, 'ten fractional-state integer replays')
    result.update(counts=counts,examples=examples,two_gap_join=replay(['00','00'],layers,(0,F(1))),
                  seconds=time.monotonic()-start)
    print('nested counts [live, already joined]',counts,flush=True)
    print('two gap join',result['two_gap_join']['states'],flush=True)

if __name__=='__main__':main()
