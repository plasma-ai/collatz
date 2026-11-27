"""Exact checks for denominator-priced words and adaptive gain cylinders.

All conclusions are author checks; every guard and clock uses exact arithmetic.
"""
from fractions import Fraction as F
from itertools import product
from util.repair_checks import coeff, need, orbit
from util.repair_checks import W


def exponent(den, a):
    e=0
    while den%a==0:
        den//=a;e+=1
    need(den==1, 'denominator is a power of the map multiplier')
    return e


def priced(x, v, a=3, c=1):
    M,P,C=coeff(v,a,c)
    q=F(2**M*x-C,a**P)
    e=exponent(q.denominator,a)
    h=0
    if e:
        h=next(j for j in range(1,M+1) if v[:j].count('1')==e)
    tail=v[h:]
    mt,pt,ct=coeff(tail,a,c)
    z=F(2**mt*x-ct,a**pt)
    need(z.denominator==1 and z>0, 'positive integral suffix source')
    score=F(a**P,2**M)/F(a,2)**e
    kt=F(a**pt,2**mt)
    need(kt==score*2**(h-e) and score<=kt, 'sharp clearing penalty')
    return q,e,h,score,kt


def legal_envelope(x, depth, a=3, c=1):
    level=[(x,F(1))];best=F(1)
    for _ in range(depth):
        after=[]
        for z,k in level:
            after.append((2*z,k/2))
            if (2*z-c)%a==0 and (2*z-c)//a>0:
                after.append(((2*z-c)//a,F(a,2)*k))
        level=after
        best=max(best,*(k for z,k in level))
    return best


def main():
    comparisons=[]
    for a,c,x in ((3,1,3),(3,1,23),(3,1,47),(3,1,767),
                  (3,-1,5),(5,1,13),(5,1,5)):
        depth=10;best=F(1);count=0
        for M in range(depth+1):
            for bits in product('01',repeat=M):
                v=''.join(bits)
                q,e,h,score,kt=priced(x,v,a,c)
                best=max(best,score);count+=1
        exact=legal_envelope(x,depth,a,c)
        need(best==exact, 'formal penalty envelope equals independent legal inverse tree')
        comparisons.append(dict(a=a,c=c,x=x,depth=depth,words=count,envelope=str(exact)))
    # A failed full guard cannot be repaired by arbitrary earlier words.
    failures=[]
    x=45077114
    q,e,h,score,kt=priced(x,W)
    need(e==20 and h==27 and score/F(27,16)==F(3**13,2**32), 'coherent lift price')
    for length in range(7):
        for bits in product('01',repeat=length):
            prefix=''.join(bits)
            Q=prefix.count('1')
            qp,ep,hp,sp,ktp=priced(x,prefix+W)
            need(ep==e+Q, 'full incoming denominator defect grows by Q')
            need(sp==score/F(2)**(length-Q), 'only inverse even edges cost priced credit')
            failures.append((length,Q))
    need(priced(3,'1')[0]==F(5,3), 'positive sharp-penalty witness')
    need(legal_envelope(3,10)==1, 'finite calibration for analytically branchless endpoint 3')
    # The adaptive cylinder is an exact affine family, not its census.
    word='11011101100'
    need(coeff(word)==(11,7,3223), 'retained original word coefficients')
    family=[]
    for ell in (0,1,2,25498,3**40,2**100):
        n=1627+2048*ell;y=1159+1458*ell;x=1739+2187*ell
        ns,os,w=orbit(n,11)
        need(w==word and ns[-1]==x, 'one fixed original integer and its parity word')
        need(3*y==2*x-1 and orbit(y,1)[0][-1]==x, 'entire head conductor')
        need(0<y<n and F(3,2)/F(3**7,2**11)==F(1024,729), 'strict gain and source reduction')
        need(all(F(3**os[t],2**t)>=1 for t in range(12)), 'all original prefix clocks are noncontracting')
        family.append(dict(ell=str(ell),n=str(n),source=str(y),endpoint=str(x)))
    # This cylinder occurs at j=2 modulo 128 in the coherent packet family.
    base=1203195;step=16*3**13
    need(base+2*step==52221531 and (base+2*step-1627)//2048==25498,
         'coherent packet member')
    need(128*step%2048==0, 'packet binary lift')
    # Neither control receives an all-source conclusion.
    minus_n=421
    minus_x=orbit(minus_n,11,c=-1)[0][-1]
    need(orbit(minus_n,11,c=-1)[2]==word and minus_x==448, 'minus literal word')
    need(orbit(299,1,c=-1)[0][-1]==448, 'minus local gain only')
    m5,p5,c5=coeff(word,5,1)
    r5=(-c5*pow(5**p5,-1,2**m5))%(2**m5)
    x5=orbit(r5,11,a=5)[0][-1]
    need(orbit(r5,11,a=5)[2]==word, 'five literal word')
    need((2*x5-1)%5!=0 and F(1024,5**6)<1, 'five guard and clock fail')
    # The original packet's odd-j repair is a value descent on a whole cylinder.
    odd_j=[]
    for j in (1,3,7,2**50+1):
        n=base+step*j
        ns,os,w=orbit(n,5)
        need(w=='11010' and ns[-1]==F(27*n+23,32)<n, 'odd packet lift descends')
        odd_j.append(dict(j=str(j),n=str(n),endpoint=str(ns[-1])))
    return dict(finite_envelopes=comparisons,
                failed_word=dict(e=e,cut=h,score=str(score),relative_score=str(score/F(27,16)),
                                 legal_suffix_clock=str(kt),legal_suffix_gain=str(kt/F(27,16)),
                                 incoming_prefix_tests=len(failures)),
                adaptive_family=family,odd_packet_lifts=odd_j,
                controls=dict(minus=dict(n=421,source=299,endpoint=448),
                              five=dict(n=r5,endpoint=str(x5),formal_one_odd_source=str(F(2*x5-1,5)),
                                        formal_gain=str(F(1024,5**6)))))
