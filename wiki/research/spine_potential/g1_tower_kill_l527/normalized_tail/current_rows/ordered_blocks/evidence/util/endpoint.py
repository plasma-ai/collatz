"""Complete root-excluded endpoint one-norm minimum and exhaustive exact oracles."""
from fractions import Fraction as F
from math import floor
import json
from common import ROOT, OUTPUT, check
import sources as d

def minimum(rho,e,Y,sa,sb):
    sa, sb = F(sa), F(sb)
    check(isinstance(e, int) and e >= 1 and isinstance(rho, int) and isinstance(Y, int),
          'integer congruence parameters and positive precision')
    check(sb>sa,'nondegenerate endpoint metric')
    delta=sb-sa
    def xy(w):
        u,v=w
        return ((sb*u-v)/delta,(v-sa*u)/delta)
    def dot(w,z):
        x,y=xy(w); xx,yy=xy(z)
        return x*xx+y*yy
    def cost(w):
        x,y=xy(w)
        return abs(x)+abs(y)
    b1,b2=(1,-rho),(0,2**e)
    while True:
        if dot(b2,b2)<dot(b1,b1):
            b1,b2=b2,b1
        t=dot(b1,b2)/dot(b1,b1)
        k=floor(t+F(1,2))
        if not k:
            break
        b2=tuple(b2[i]-k*b1[i] for i in (0,1))
    candidates=[b1,b2]
    x1,y1=xy(b1); x2,y2=xy(b2)
    for leading,constant in ((x1,x2),(y1,y2)):
        if not leading:
            continue
        kink=-constant/leading
        lo=floor(kink)
        # Include neighbors if the exact best integer is the forbidden root.
        for i in range(lo-1,lo+3):
            candidates.append(tuple(i*b1[j]+b2[j] for j in (0,1)))
    eligible=[w for w in candidates if Y*w[0]+w[1] != 0]
    check(bool(eligible),'root-safe candidates exist')
    best=min(eligible,key=cost)
    check((best[0]*rho+best[1])%2**e==0,'full congruence')
    return best,cost(best)


def norm(w,sa,sb):
    u,v=w
    return abs((sb*u-v)/(sb-sa))+abs((v-sa*u)/(sb-sa))


def exact_small(rho,e,Y,sa,sb):
    # Every no-more-expensive vector has |u|<=D and |v|<=max(|sa|,|sb|)D.
    mod=2**e
    best=(0,mod)
    bestD=norm(best,sa,sb)
    for u in range(-8,9):
        v0=(-rho*u)%mod
        for v in (v0-mod,v0,v0+mod):
            if u*Y+v and norm((u,v),sa,sb)<bestD:
                best,bestD=(u,v),norm((u,v),sa,sb)
    umax=bestD.numerator//bestD.denominator
    vmax=max(abs(sa),abs(sb))*bestD
    vmax=vmax.numerator//vmax.denominator
    for u in range(-umax,umax+1):
        v0=(-rho*u)%mod
        low=(-vmax-v0+mod-1)//mod
        high=(vmax-v0)//mod
        for k in range(low,high+1):
            v=v0+k*mod
            if u*Y+v and norm((u,v),sa,sb)<bestD:
                best,bestD=(u,v),norm((u,v),sa,sb)
    return best,bestD



def window_cost(rho, e, Y, sa, sb):
    """Deliberately incomplete fixed-window search, only for its regression witness."""
    def xy(w):
        u, v = w
        return ((sb*u-v)/(sb-sa), (v-sa*u)/(sb-sa))
    def dot(w, z):
        x, y = xy(w)
        xx, yy = xy(z)
        return x*xx+y*yy
    b1, b2 = (1, -rho), (0, 2**e)
    while True:
        if dot(b2, b2) < dot(b1, b1):
            b1, b2 = b2, b1
        c = floor(dot(b1, b2)/dot(b1, b1)+F(1, 2))
        if not c:
            break
        b2 = tuple(b2[i]-c*b1[i] for i in (0, 1))
    costs = []
    for j in range(-4, 5):
        base = tuple(j*x for x in b2)
        center = floor(-dot(b1, base)/dot(b1, b1)) if j else 0
        for i in range(center-4, center+5):
            w = tuple(i*b1[t]+base[t] for t in (0, 1))
            if Y*w[0]+w[1]:
                costs.append(norm(w, sa, sb))
    return min(costs)


def run():
    from pathlib import Path
    import importlib.util
    path = ROOT / 'wiki/theory/g1_tower/L3360_direct_source_congruence/evidence/util/direct_geometry.py'
    spec = importlib.util.spec_from_file_location('held_endpoint_geometry', path)
    held = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(held)
    count = 0
    for e in range(1, 7):
        for rho in range(2**e):
            for Y in (1, 4, 8):
                for sa, sb in ((F(0), F(2, 3)), (F(-3), F(-1)), (F(1), F(4))):
                    w, cost = minimum(rho, e, Y, sa, sb)
                    _, oracle = exact_small(rho, e, Y, sa, sb)
                    check(cost == oracle, 'complete bounded-coordinate oracle')
                    price = max(abs(Y+sa), abs(Y+sb))
                    c = (Y-rho) % 2**e
                    if not c:
                        check(cost*price >= 2**e, 'matching-bank integer ceiling')
                    else:
                        s = d.v2(c)
                        K = (abs(sa)+abs(sb)+2)/(sb-sa)
                        Kp = (abs(sa)+abs(sb)+2*abs(Y)+4)/(sb-sa)
                        check(cost**2 <= K**2*2**e if e > 2*s else cost <= Kp*2**s,
                              'conditional mismatch bound')
                    count += 1
    actual = []
    for seed in (27, 97, 871, 77031):
        word = d.actual(seed, 700, 3, 1)
        sa, sb = d.source(word, 3, 1, 6)[0::6]
        Y = seed+1
        for e in (8, 16, 100, 300, 596):
            rho = d.bank(word, e, 3, 1)
            w, cost = minimum(rho, e, Y, sa, sb)
            other = held.actual_minimum(Y, sb, e)
            check(cost == held.norm(other, sb), 'held exact value-coset optimizer agrees')
            check(cost*(Y+sb) >= 2**e, 'actual positive integer ceiling')
            actual.append(dict(seed=seed, e=e, image=list(map(str, w)), cost=str(cost)))
    w, cost = minimum(28, 16, 28, F(0), F(4, 9))
    price = F(256, 9)
    check(cost*price == 65536 and tuple(abs(t) for t in w) == (2304, 1024),
          'seed-27 exact endpoint regression')
    check(window_cost(28, 16, 28, F(0), F(4, 9))*price == F(593152, 9),
          'fixed Euclidean window misses the one-norm minimum')
    word = [1, 0]+d.suffix()
    sa, sb = d.source(word, 3, 1, 1)
    rho = d.bank(word, 2, 3, 1)
    w, cost = minimum(rho, 2, 8, sa, sb)
    check((sa, sb, rho, cost*(8+sb)) == (0, F(2, 3), 2, F(52, 3)),
          'first mismatch bit need not have a positive paid margin')
    check(count == 1134 and len(actual) == 20, 'complete declared endpoint comparison coverage')
    OUTPUT.joinpath('endpoint.json').write_text(json.dumps(dict(exhaustive_cases=count, actual=actual), indent=2)+'\n')
    print('endpoint exhaustive cases', count, 'actual comparisons', len(actual))
