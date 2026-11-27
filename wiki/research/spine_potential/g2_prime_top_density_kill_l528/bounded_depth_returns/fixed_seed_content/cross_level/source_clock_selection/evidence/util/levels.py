"""Literal partial clearing and complete original cancellation, from the stated formulas."""
from fractions import Fraction as F
from math import gcd
from common import need

def vp(n, p=2):
    need(n != 0, 'finite valuation')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def original(n, N, multiplier=3):
    x, s, C = n, 0, 0
    floor = True
    for t in range(N):
        bit = x % 2
        if bit:
            C = multiplier * C + 2**t
        x = (multiplier*x+1)//2 if bit else x//2
        s += bit
        floor &= x >= n
    need(multiplier**s*n+C == 2**N*x, 'literal original prefix')
    return dict(n=n, N=N, X=x, s=s, C=C, floor=floor)

def partial_rows(z, offset, multiplier=3):
    t = z['N']-offset
    if t < 0:
        return {}
    cycle = (1, 2) if multiplier == 3 else (1, 3, 8, 4, 2)
    Y = cycle[t % len(cycle)]
    r = (t//len(cycle))*sum(x%2 for x in cycle)+sum(x%2 for x in cycle[:t%len(cycle)])
    a = z['s']-r
    if a <= 0:
        return {}
    p = multiplier**a*Y-z['X']
    if p <= 0:
        return {}
    initial = F(p, multiplier**a)
    q, k, Cw = a, 0, 0
    word, rows = [], {}
    while True:
        if q:
            while p%2 == 0:
                p //= 2
                k += 1
                word.append(0)
        need(k < 10000, 'finite clearing guard')
        need(2**k*p == multiplier**a*Y-z['X']+multiplier**q*Cw, 'literal terminal identity')
        if q:
            need(p%2 == 1 and p%multiplier != 0, 'positive remaining conductor is reduced')
        rows[q] = dict(z, offset=offset, Y=Y, r=r, a=a, q=q, p=p, k=k,
                       Cw=Cw, c=initial, word=tuple(word), multiplier=multiplier)
        if q == 0:
            return rows
        Cw = multiplier*Cw+2**k
        p = (p+multiplier**(q-1))//2
        q -= 1
        k += 1
        word.append(1)

def raw_row(a, b):
    need(a['n'] == b['n'] and a['q'] == b['q'], 'one source and one remaining conductor')
    m = a['multiplier']
    wi, wj = (2**(x['N']+x['k'])*x['p'] for x in (a,b))
    return wj*m**a['s']-wi*m**b['s'], wj*a['C']-wi*b['C']

def level_row(a, b, p=3):
    raw = raw_row(a,b)
    need(all(x%p**a['q'] == 0 for x in raw), 'forced conductor divides both coefficients')
    return tuple(x//p**a['q'] for x in raw)

def pair(a, b):
    m, q = a['multiplier'], a['q']
    raw = raw_row(a,b)
    full = gcd(*raw)
    need(full > 0, 'nonzero coefficient vector')
    A, B = (x//full for x in raw)
    value = A*a['n']+B
    mi, mj = (x['p']//2**vp(x['p']) for x in (a,b))
    terminal_gcd = gcd(mi,mj)
    alpha, beta = mi//terminal_gcd, mj//terminal_gcd
    d = b['N']+b['k']+vp(b['p'])-a['N']-a['k']-vp(a['p'])
    dp, dm = max(d,0), max(-d,0)
    gap = b['s']-a['s']
    need(gap > 0, 'positive intervening odd count')
    deposit = (b['C']-m**gap*a['C'])//2**a['N']
    delta = beta*2**dp-alpha*2**dm*m**gap
    aa = m**a['s']*delta
    bb = delta*a['C']-alpha*2**(a['N']+dm)*deposit
    content = gcd(aa,bb)
    rho = vp(content,m)
    need(content == m**rho*gcd(delta,2**(a['N']+dm)*deposit), 'complete content formula')
    need((A,B) == (aa//content,bb//content), 'raw and factored primitive vectors agree')
    need(rho >= q, 'remaining conductor included in complete content')
    need((value == 0) == (F(a['X'],2**a['k']*a['p']) == F(b['X'],2**b['k']*b['p'])), 'nonvanishing uses the same pair')
    out = dict(n=a['n'],Ni=a['N'],Nj=b['N'],bi=a['offset'],bj=b['offset'],q=q,
               ai=a['a'],aj=b['a'],pi=a['p'],pj=b['p'],ki=a['k'],kj=b['k'],
               rho=rho,excess=rho-q,A=A,B=B,d=d,zero=value == 0)
    if value:
        out.update(value=value,nu=vp(value),Q=F(2**vp(value),abs(A)+abs(B)))
    return out

def charge(a, b, result):
    q, p = a['q'], a['multiplier']
    need(q > 0 and not result['zero'], 'positive conductor and nonzero same-row value')
    g = gcd(a['p'],b['p'])
    alpha,beta = a['p']//g,b['p']//g
    d = b['N']+b['k']-a['N']-a['k']
    dp,dm = max(d,0),max(-d,0)
    gap,length = b['s']-a['s'],b['N']-a['N']
    delta = beta*2**dp-alpha*2**dm*p**gap
    deposit = (b['C']-p**gap*a['C'])//2**a['N']
    A = p**a['s']*delta
    B = delta*a['C']-alpha*2**(a['N']+dm)*deposit
    gamma = gcd(delta,deposit)
    gamma //= 2**vp(gamma)
    eta = F(alpha*2**dm*p**gap,beta*2**dp)
    need(eta != 1, 'nonzero leading coefficient')
    vi,vj = vp(a['X']),vp(b['X'])
    extra = vp(beta*(a['X']//2**vi)-alpha*(b['X']//2**vj)) if d == length+vj-vi else 0
    J = (F(2)**(extra+min(vi,length-d+vj))*p**(result['rho']-q)*g*gamma
         /(F(b['p'],p**q)*abs(1-eta)*(1+abs(F(B,A)))))
    need(result['Q'] == F(2**a['N'],p**a['s'])*J, 'same-row full-height identity')
    return J
