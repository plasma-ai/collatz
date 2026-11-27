"""Complete ordinary price tests and exact endpoint controls; the price is open."""

from fractions import Fraction as F
import json
from pathlib import Path
import random


def need(ok, message):
    if not ok:
        raise ValueError(message)


def rational_control():
    n = F(491503, 80001)
    x, y = n, n-1
    P = Q = 1
    first_failure = None
    first_stronger_failure = None
    rows = []
    low = n
    for L in range(1, 24):
        f, e = x.numerator & 1, y.numerator & 1
        x, y = (3**f*x+f)/2, (3**e*y+e)/2
        P *= 3**f
        Q *= 3**e
        low = min(low, x)
        R = min(P, Q)*abs(x/P-y/Q)
        if R >= n and first_failure is None:
            first_failure = L
        if R > 2*n/9 and first_stronger_failure is None:
            first_stronger_failure = L
        if L >= 3:
            need(n < 2**L and 0 < x < P and 0 < y < Q,
                 'endpoint inequalities on rational control')
        rows.append(dict(L=L, X=str(x), Y=str(y), P=P, Q=Q, R=str(R)))
    need(low == n and first_failure is not None and R == 16,
         'retained rational floor and terminal price failure')
    return dict(n=str(n), floor=str(low), endpoint_bounds_from_L=3,
                first_price_failure=first_failure,
                first_stronger_failure=first_stronger_failure,
                first_price_state=rows[first_failure-1], terminal=rows[-1])


def one_lift_control():
    tested = 0
    for L in range(1, 13):
        m = 2**L
        for r in range(1, m, 2):
            X, Y, P, Q = r, r-1, 1, 1
            for _ in range(L):
                f, e = X&1, Y&1
                X = (3*X+1)//2 if f else X//2
                Y = (3*Y+1)//2 if e else Y//2
                P *= 3**f
                Q *= 3**e
            R = min(P,Q)*abs(F(X,P)-F(Y,Q))
            need(0<X<P and 0<=Y<Q, 'ordinary endpoint range')
            Xt,Yt=X+P,Y+Q
            f,e=Xt&1,Yt&1
            Xp,Yp=(3**f*Xt+f)//2,(3**e*Yt+e)//2
            Pp,Qp=P*3**f,Q*3**e
            Rp=min(Pp,Qp)*abs(F(Xp,Pp)-F(Yp,Qp))
            if r==1:
                need(Rp<=F(2,3), 'first nonzero source bit')
            elif R<=F(2*r,9):
                need(Rp<=F(2*(r+m),9), 'stronger one-lift payment')
            tested+=1
    controls=[]
    for mult,sign,n,tstop in ((3,-1,5,6),(5,1,23,16)):
        X,Y,a=(mult*n+sign)//2,(n-1)//2,1
        for _ in range(tstop):
            f,e=X&1,Y&1
            a+=f-e
            X=(mult*X+sign)//2 if f else X//2
            Y=(mult*Y+sign)//2 if e else Y//2
        R=abs(F(X,mult**a)-Y) if a>=0 else abs(X-F(Y,mult**(-a)))
        need(R>n, 'native price failure')
        controls.append(dict(mult=mult, sign=sign,n=n,t=tstop,X=X,Y=Y,a=a,R=str(R)))
    return dict(binary_cylinders=tested, native_controls=controls)


def T(x):
    return (3*x+1)//2 if x&1 else x//2


def inspect(n, cap=100000):
    X,Y,a=T(n),(n-1)//2,1
    low=n
    amin=amax=1
    best=best_floor=F(0)
    peak=peak_floor=None
    count_post=0
    first_nonzero=None
    seen_cycle=0
    for t in range(cap):
        low=min(low,X)
        amin=min(amin,a);amax=max(amax,a)
        if a>=0:
            den=3**a;num=abs(X-den*Y)
        else:
            den=3**(-a);num=abs(den*X-Y)
        if t+1>=n.bit_length():
            count_post+=1
        if num*best.denominator>best.numerator*den*n:
            best=F(num,den*n)
            peak=dict(t=t,X=str(X),Y=str(Y),a=a,low=str(low),
                      lag_range=[amin,amax],post_bits=t+1>=n.bit_length())
        if low>=n and num*best_floor.denominator>best_floor.numerator*den*n:
            best_floor=F(num,den*n)
            peak_floor=dict(t=t,X=str(X),Y=str(Y),a=a,low=str(low),
                            lag_range=[amin,amax],post_bits=t+1>=n.bit_length())
        if X<=2 and Y<=2:
            seen_cycle+=1
            if seen_cycle>=3:
                return dict(n=str(n),steps=t+1,post_bit_clocks=count_post,
                            ratio=str(best),peak=peak,
                            floor_ratio=str(best_floor),floor_peak=peak_floor)
        a+=(X&1)-(Y&1)
        X,Y=T(X),T(Y)
    raise ValueError('complete pair exceeded cap')



def complete_originals(quick=False):
    rng = random.Random(4890)
    sources = set(range(3, 1001 if quick else 100001, 2))
    for h in (27,703,6171,77031,837799,8400511,63728127):
        for j in range(-16,17):
            if 2*h+1+2*j > 2:
                sources.add(2*h+1+2*j)
    for bits in (20,24,32,48,64,96,128):
        for _ in range(400):
            sources.add(rng.getrandbits(bits) | (1 << (bits-1)) | 1)
    extra = json.loads((Path(__file__).parents[1] / 'assets' / 'complete_originals.json').read_text())
    sources.update(map(int, extra))
    clocks = post = 0
    best = F(0)
    for n in sorted(sources):
        row = inspect(n)
        clocks += row['steps']
        post += row['post_bit_clocks']
        ratio = F(row['ratio'])
        need(ratio <= F(2,9), f'stronger finite price failed on {n}: {row}')
        best = max(best, ratio)
    need(best == F(2,9), 'sharp finite ratio at n=3')
    return dict(sources=len(sources), paired_clocks=clocks,
                post_bit_clocks=post, maximum=str(best), quick=quick)


def complete_range(quick=False):
    powers = [3**j for j in range(512)]
    clocks = sources = 0
    stop = 102001 if quick else 2000001
    for n in range(100001, stop, 2):
        X, Y, a = (3*n+1)//2, (n-1)//2, 1
        for t in range(10000):
            if abs(a) >= len(powers):
                raise ValueError('lag cap exceeded; no completion asserted')
            den = powers[abs(a)]
            num = abs(X-den*Y) if a >= 0 else abs(den*X-Y)
            clocks += 1
            if 9*num > 2*den*n:
                raise ValueError(f'stronger finite price failed: n={n},t={t},X={X},Y={Y},a={a}')
            if X <= 2 and Y <= 2:
                # The remaining cycle has R<=2<2n/9 on this range.
                break
            f, e = X & 1, Y & 1
            a += f-e
            X = (3*X+1)//2 if f else X//2
            Y = (3*Y+1)//2 if e else Y//2
        else:
            raise ValueError(f'uncompleted original: {n}')
        sources += 1
    return dict(sources=sources, paired_clocks=clocks, first=100001,
                last=n, quick=quick)
