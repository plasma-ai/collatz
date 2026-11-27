"""Full one-even-block congruence classes and their least original prices."""
from .boundary import need,fixed_case,D,C0,N0,P

def price_sign(N,q,b,r):
    # (R-Q)*D*3^(q+r)=L*2^N+K.
    t=q+b+r+2;d=3**(q+r);a=d*2**36
    # K is bounded by 2^t times the following explicit coefficient.
    kco=D+D*3**q+d*abs(D-C0)
    need(N>t+kco.bit_length()+1,'exact sign domination for least b')
    if t>=a.bit_length():return -1
    L=a-D*2**t
    if L:return 1 if L>0 else -1
    K=d*(D-C0)+D*(2**t+3**q*2**r*(2**b-1))
    return (K>0)-(K<0)

def run_checks(depth=64):
    j = fixed_case()['j']
    N = N0 + P * j
    mod = 3 ** (depth + 12)
    Hres = 4 * (pow(2, N, mod) - 1)
    qmax = 0
    while Hres % 3 ** (qmax + 1) == 0:
        qmax += 1
    need(qmax < depth + 10, 'root valuation resolved')
    branches = []
    for q in range(qmax + 1):
        c = (2 ** q * Hres // 3 ** q - 1) % (mod // 3 ** q)
        if c % 3 == 0:
            branches.append(dict(q=q, absorbing=True, reason='H_q=1 mod3; E preserves it'))
            continue
        b = next((b for b in [0, 1] if (pow(2, b, 3) * c + 1) % 3 == 0))
        period = 2
        rows = []
        for r in range(1, depth + 1):
            need((pow(2, b, 3 ** r) * c + 1) % 3 ** r == 0, 'native whole divisor')
            sign = price_sign(N, q, b, r)
            rows.append(dict(r=r, b_min=b, period=period, price_sign=sign))
            if r < depth:
                hits = [b + k * period for k in range(3) if (pow(2, b + k * period, 3 ** (r + 1)) * c + 1) % 3 ** (r + 1) == 0]
                need(len(hits) == 1, 'all three Hensel children checked')
                b = hits[0]
                period *= 3
        branches.append(dict(q=q, absorbing=False, rows=rows))
    out = dict(j=j, N=N, depth=depth, root_odd_valuation=qmax, branches=branches, scope='All O^q E^b O^r with 0<=q<=v3(H0), 1<=r<=depth, b>=0: least congruent b minimizes the actual positive rank. No claim about more alternating E blocks or r>depth.', price_failures=sum((row['price_sign'] < 0 for z in branches for row in z.get('rows', []))), nonfailures=[dict(q=z['q'], **row) for z in branches for row in z.get('rows', []) if row['price_sign'] >= 0])
    return out
