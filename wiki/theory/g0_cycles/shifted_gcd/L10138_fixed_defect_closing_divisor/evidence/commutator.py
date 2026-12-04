"""Exact full closing cancellation for a repeated block with a fixed defect."""
from fractions import Fraction as F
from math import gcd
import json
from tools import Checker

CHECKER=Checker(quiet=True)


def need(value,label):
    if not CHECKER.check(label,bool(value)):
        raise ValueError(label)


def aff(word,H=2,mul=3,offset=None):
    a,b,c=1,0,1
    for e in word:
        t=offset if offset is not None else ((1<<(e-1))-1)//((1<<H)-1)
        a,b,c=mul*a,mul*b+c*t,c*(1<<e)
    return a,b,c


def coast(gs,H=2):
    return [e for g in gs for e in [1]*(g-1)+[H+1]]


def full(J,Fblock,t):
    A,B,C=J
    a,b,c=Fblock
    aa,cc=a**t,c**t
    geom=(cc-aa)//(c-a)
    D=C*cc-A*aa
    N=aa*B+C*b*geom
    L=(c-a)*B+(A-C)*b
    need((c-a)*N-b*D==aa*L,'full commutator identity')
    if D:
        need(gcd(D,N)==gcd(gcd(D,L),N),'all full cancellation divides the commutator')
        if L:
            need(abs(D)//gcd(D,N)>=abs(D)//gcd(D,L),'reduced denominator lower bound')
    return D,N,L


def compressed_gcd(J,Fblock,t):
    A,B,C=J
    a,b,c=Fblock
    L=(c-a)*B+(A-C)*b
    need(c>a and L!=0,'nonzero defect and contracting base')
    ell=abs(L)
    g=gcd(ell,(C*pow(c,t,ell)-A*pow(a,t,ell))%ell)
    modu=g*(c-a)
    difference=(pow(c,t,modu)-pow(a,t,modu))%modu
    need(difference%(c-a)==0,'geometric quotient is exactly divisible')
    geom=difference//(c-a)
    nn=(pow(a,t,g)*B+C*b*geom)%g
    return gcd(g,nn),g,ell


def run():
    controls=[]
    for word,H,dd in [([1,1,3],2,5),([4,1,1,1,1],3,13),
                       ([1,1,1,4],3,47),([1,3,1,1,1,3],2,59),([2],1,1)]:
        a,b,c=aff(word,H)
        need(F(b,c-a).denominator==dd,'named clearing denominator')
        if len(word)>1:
            D,N,L=full(aff(word[:-1],H),aff(word[-1:],H),1)
            need(D==c-a and N==b,'split retains the whole closing equation')
            need((dd*N)%D==0 and (dd*L)%D==0,'ordinary clearing is preserved')
        controls.append(dict(word=word,d0=dd))
    for word,mul,offset in [([1,2],3,-1),([1,4],5,1)]:
        D,N,L=full(aff(word[:-1],mul=mul,offset=offset),aff(word[-1:],mul=mul,offset=offset),1)
        need(F(N,D).denominator==1 and L%D==0,'changed-sign or changed-multiplier integer control')
    # Common fixed points give the zero-defect exception, not a contradiction.
    for word,H in [([2],1),([1,1,3],2),([4,1,1,1,1],3)]:
        ff=aff(word,H)
        D,N,L=full(ff,ff,3)
        need(L==0 and F(N,D)==F(ff[1],ff[2]-ff[0]),'repeated-word common-center exception')

    # Check the compressed modular gcd formula independently on small words.
    for gs in [[3],[3,4,3],[4,4,3,4,2],[2,3,4]]:
        ff=aff(coast(gs))
        if ff[0]>=ff[2]:
            continue
        jj=aff(coast([2,4,2]))
        for t in range(1,12):
            D,N,L=full(jj,ff,t)
            tau,g,ell=compressed_gcd(jj,ff,t)
            need(tau==gcd(D,N),'compressed gcd equals full exact gcd')

    base=[((i+1)*15601)//4563-(i*15601)//4563 for i in range(4563)]
    ff=aff(coast(base))
    jj=aff(coast([2,2,24,1,2]))
    tau,g,ell=compressed_gcd(jj,ff,322522)
    need(g==5,'only the prime five survives the first intersection')
    need(tau==1,'billion-coast countermodel has no closing cancellation')
    out=dict(controls=controls,repeat=322522,commutator_bits=ell.bit_length(),
             intermediate_gcd=g,full_closing_gcd=tau,
             denominator='2^7975001535 - 3^5031665753')

    # Test whether one-block size bounds alone cover a small high word.
    # The stronger gcd calculation is already equivalent to closure, so do
    # not use exact gcd(D,L) here as an alleged independent supplier.
    gs=[4,4,3,4,2]
    word=coast(gs)
    best=F(0)
    best_split=None
    for rot in range(len(word)):
        ww=word[rot:]+word[:rot]
        for cut in range(1,len(word)):
            J,FB=aff(ww[:cut]),aff(ww[cut:])
            if FB[0]>=FB[2]:
                continue
            D,N,L=full(J,FB,1)
            if not L:
                continue
            z=abs(L)
            for prime in (2,3):
                while z%prime==0:
                    z//=prime
            ratio=F(abs(D),z)
            if ratio>best:
                best,best_split=ratio,[rot,cut]
    out['small_high_word_test']=dict(coasts=gs,best_size_ratio=float(best),split=best_split)
    print(json.dumps(out,indent=2))
    return CHECKER.finish()


if __name__=='__main__':
    raise SystemExit(run())
