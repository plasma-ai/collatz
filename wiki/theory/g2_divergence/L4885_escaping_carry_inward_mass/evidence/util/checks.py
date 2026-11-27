"""Exact finite checks; no infinite-source inference from a sample."""

from fractions import Fraction as F
import json
from pathlib import Path

def step(a, c, f):
    e = f ^ (c & 1)
    ap = a + f - e
    k = f + min(a, 0) - min(ap, 0)
    num = 3**k * c + 3**max(-ap, 0) * (1-f) - 3**max(ap, 0) * (1-e)
    if num % 2:
        raise ValueError('nonintegral edge')
    return ap, num // 2


def need(ok, message):
    if not ok:
        raise ValueError(message)


def drift_edge(a, c, f):
    e = f ^ (c & 1)
    ap, cp = step(a, c, f)
    q, qp = 3**max(-a, 0), 3**max(-ap, 0)
    E, Ep = F(c, q), F(cp, qp)
    A = F(3**f, 2)
    eta = (1-f-F(3)**ap*(1-e))/2
    need(Ep == A*E+eta, 'signed impulse recurrence')
    if E:
        u = eta/(A*E)
        J = q*(1-f)-3**max(a,0)*(1-e)
        need(u == F(J,c), 'integer impulse simplification')
        need(Ep/E == A*(1+u), 'finite product factor')
        if u < 0:
            if c > 0:
                need((f,e)==(1,0) or ((f,e)==(0,0) and a>0),
                     'positive-carry inward pattern')
            else:
                need((f,e)==(0,1) or ((f,e)==(0,0) and a<0),
                     'negative-carry inward pattern')
        return ap, cp, u
    return ap, cp, None



def signed_products():
    feedback = json.loads((Path(__file__).parents[1] / 'assets' / 'feedback.json').read_text())
    a, c = 1, 0
    finite_product = F(1)
    s = 0
    segment_start = None
    word = feedback['formal_input']
    ordinary_word = '1'*33 + word[:1024]
    need(len(ordinary_word) == feedback['prefix_length'], 'literal original prefix length')
    original = int(feedback['original_prefix'])
    z, low = original, original
    for bit in ordinary_word:
        f = int(bit)
        need(z & 1 == f, 'fixed ordinary realization of the stated finite prefix')
        z = (3*z+1)//2 if f else z//2
        low = min(low, z)
    need(low == original, 'whole finite ordinary input floor')
    for j, b in enumerate(word):
        f = int(b)
        ap, cp, u = drift_edge(a,c,f)
        # One exact finite product after the source has entered the positive band.
        if c > 100 and cp > 100 and segment_start is None:
            segment_start = (j,a,c)
        if segment_start is not None and j < segment_start[0]+256:
            need(c>0 and cp>0 and u is not None, 'positive product segment')
            finite_product *= 1+u
            s += f
            if j == segment_start[0]+255:
                j0,a0,c0 = segment_start
                E0 = F(c0,3**max(-a0,0))
                need(finite_product == F(cp,3**max(-ap,0))/E0 * F(2**256,3**s),
                     'exact 256-step telescope')
        a,c=ap,cp
    need(segment_start is not None and len(word) >= segment_start[0]+256,
         'complete nonvacuous product segment')
    checks = 0
    zero_lift_impulse = None
    ordinary_sources = [3,7,9,27,111,167,5535,23547,
        111420956763341629685369560629247,int(feedback['original_prefix'])]
    for n in ordinary_sources:
        X,Y,a,c=(3*n+1)//2,(n-1)//2,1,0
        low=n
        for t in range(100000):
            low=min(low,X)
            f=X&1
            ap,cp,u=drift_edge(a,c,f)
            if n==5535 and t==20:
                need((X,Y,a,c)==(113642,12635,2,-81) and u==F(-1,81)
                     and low==n and t+1>=n.bit_length(),
                     'ordinary zero-lift inward impulse with the whole floor')
                zero_lift_impulse=dict(n=n,t=t,X=X,Y=Y,a=a,c=c,
                                       u=str(u),floor=low,source_bits=n.bit_length())
            e=Y&1
            X=(3*X+1)//2 if f else X//2
            Y=(3*Y+1)//2 if e else Y//2
            a,c=ap,cp
            need(c==3**max(-a,0)*(X+1)-3**max(a,0)*(Y+1),
                 'ordinary whole-prefix carry')
            checks+=1
            if X<=2 and Y<=2:
                break
        else:
            raise ValueError('uncompleted ordinary pair')
    # Ordinary periodic control: an inward-mass budget cannot omit escape.
    n=11
    X,Y,a,c=(3*n+1)//2,(n-1)//2,1,0
    for _ in range(9):
        f,e=X&1,Y&1
        a,c,_=drift_edge(a,c,f)
        X=(3*X+1)//2 if f else X//2
        Y=(3*Y+1)//2 if e else Y//2
    need((X,Y,a,c)==(1,2,0,-1), 'ordinary periodic inward-mass control')
    a,c,u0=drift_edge(a,c,1)
    a,c,u1=drift_edge(a,c,0)
    need((a,c)==(0,-1) and u0==1 and u1==F(-1,3),
         'one-third inward mass per exact cycle')
    return dict(zero_lift_inward_impulse=zero_lift_impulse,
                periodic_inward_mass='1/3', formal_clocks=len(word),
                finite_product_steps=256, ordinary_sources=len(ordinary_sources),
                ordinary_edges=checks)
