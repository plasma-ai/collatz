"""Exact shared checks and finite native realizations; no infinite lift."""
from math import gcd
from tools import Checker

checker = Checker(quiet=True)

def require(ok, name):
    if not checker.check(str(name), bool(ok)):
        raise ValueError(name)

def realized(p, q, word, chart=(1, 0, 1)):
    c, modulus = p-q, q**len(word)
    residue = -c * sum(e*q**i*pow(p, -i-1, modulus) for i, e in enumerate(word)) % modulus
    a, b, h = chart
    target = b*pow(h, -1, a) % a if a > 1 else 0
    y0 = residue + ((target-residue)*pow(modulus, -1, a) % a)*modulus if a > 1 else residue
    while h*y0 <= b:
        y0 += a*modulus
    ys = [y0]
    for e in word:
        num = p*ys[-1]+c*e
        require(num % q == 0, 'integral endpoint')
        ys.append(num//q)
    return ys


def rank_mod(rows, ell):
    rows=[[v%ell for v in r] for r in rows]
    rank=0
    for col in range(len(rows[0])):
        hit=next((i for i in range(rank,len(rows)) if rows[i][col]),None)
        if hit is None:
            continue
        rows[rank],rows[hit]=rows[hit],rows[rank]
        inv=pow(rows[rank][col],-1,ell)
        rows[rank]=[(x*inv)%ell for x in rows[rank]]
        for i in range(rank+1,len(rows)):
            mult=rows[i][col]
            rows[i]=[(x-mult*y)%ell for x,y in zip(rows[i],rows[rank])]
        rank+=1
        if rank == len(rows):
            break
    return rank


def full_pair(ys, word, row, p, q, chart, k):
    a, b, h = chart
    R = len(row)-1
    require(len(word) >= R+k, 'all relation digits retained')
    require(len(ys) >= R+k+1, 'all required integer endpoints retained')
    for j in range(k):
        require(sum(row[r]*word[r+j] for r in range(R+1)) == 0,
                'exact contact')
    phi = sum(row[r]*ys[r] for r in range(R+1))
    require(phi != 0 and phi % q**k == 0, 'nonzero divided integer value')
    alpha = sum(row[r]*p**r*q**(R-r) for r in range(R+1))
    carry = sum(row[r]*(q**r*ys[r]-p**r*ys[0])*q**(R-r)
                for r in range(R+1))
    ao, bo = a*alpha, b*alpha+h*carry
    N = (h*ys[0]-b)//a
    require(a*N+b == h*ys[0] and N > 0, 'native positive original')
    require(ao*N+bo == h*q**R*phi, 'complete original pullback')
    g = gcd(ao, bo)
    value = (ao*N+bo)//g
    price = sum(abs(row[r])*ys[r] for r in range(R+1))
    ambient = (R+k)*(q.bit_length()-1)+(h & -h).bit_length()-1
    refunded_v2 = (g & -g).bit_length()-1
    return dict(N=N, y0=ys[0], R=R, k=k, row=row, phi=phi, price=price,
                raw_price_less_than_floor=price < q**k, full_pair=[ao, bo],
                full_gcd=g, primitive_pair=[ao//g, bo//g], primitive_value=value,
                ambient_K=ambient, guaranteed_K_after_refund=ambient-refunded_v2,
                actual_v2=(abs(value) & -abs(value)).bit_length()-1)


def content_and_cycles():
    controls = [(3,-1,[5,7],[1,2]),
                (3,-1,[17,25,37,55,41,61,91],[1,1,1,2,1,1,4]),
                (5,1,[13,33,83],[1,1,5]), (5,1,[17,43,27],[1,3,3])]
    for multiplier, offset, cycle, valuations in controls:
        for i, (n,v) in enumerate(zip(cycle, valuations)):
            numerator = multiplier*n+offset
            require(numerator % 2**v == 0 and (numerator//2**v) % 2 == 1,
                    'exact control valuation')
            require(numerator//2**v == cycle[(i+1)%len(cycle)], 'control cycle')
    for p,q in [(9,8),(243,128),(2187,2048),(3,2)]:
        require(p*0+(p-q)*0 == q*0, 'signed fixed point zero')
        require(p*(-1)+(p-q)*1 == q*(-1), 'signed fixed point minus one')
    y = 1
    for _ in range(80):
        e = y%2
        require((3*y+e)%2 == 0, 'infinite q=2 rule remains integral')
        y = (3*y+e)//2
    require(4*3**2 > 2**3, 'q=2 fails the proposed exponential saving')
    return dict(cycles=controls, q2_prefix_length=80, signed_fixed_points=[0,-1])
