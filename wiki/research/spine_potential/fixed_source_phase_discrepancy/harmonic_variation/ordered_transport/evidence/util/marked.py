"""Exact first tests for the marked carry payment and parity forcing.

The endpoint domain stays within n<=16.
All checks survive python -O; rounded diagnostics are never certificates.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb
import json


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def root_interval(target, degree, denominator=10**12):
    low, high = 0, 2*denominator
    while high-low > 1:
        middle = (low+high)//2
        if middle**degree*target.denominator <= target.numerator*denominator**degree:
            low = middle
        else:
            high = middle
    return F(low, denominator), F(high, denominator)


def tails(n, p):
    result = [F(0)]*n
    mass = F(0)
    for j in range(n, 0, -1):
        mass += comb(n, j)*p**j*(1-p)**(n-j)
        result[j-1] = mass
    return result


def tree(n):
    layer = {(2, 3, 0): 1}
    for _ in range(n):
        nxt = defaultdict(int)
        for (r, q, h), count in layer.items():
            nxt[((r+q*(r%2))//2, q, h)] += count
            nxt[((3*r+1+3*q*(1-r%2))//2, 3*q, h+1)] += count
        layer = nxt
    return layer


def norm_interval(events, conductor):
    """N of integer masses at positive integer / conductor endpoints."""
    rows = sorted((t, c) for t, c in events.items() if c)
    mass = 0
    lower = upper = F(0)
    for j, (r, count) in enumerate(rows):
        require(0 < r < conductor, ('positive fine phase', r, conductor))
        mass += count
        ss = rows[j+1][0] if j+1 < len(rows) else conductor
        if mass > 0:
            pole = F(conductor*(ss-r), r*ss)
            lower += mass*pole
            upper += mass*(pole+F(2*(ss-r), conductor))
    require(mass == 0, ('zero mass norm', mass))
    return lower, upper


def normal_dict(events):
    return {x: y for x, y in events.items() if y}


def main():
    b = root_interval(F(1, 2), 80)
    c = root_interval(F(3), 80)
    eight = root_interval(F(1, 2), 8)
    kap = (b[0]*(1+c[0])/2, b[1]*(1+c[1])/2)
    pp = ((c[0]-1)/(c[0]+1), (c[1]-1)/(c[1]+1))
    # Slightly wider rational p endpoints keep the finite tests inexpensive.
    pden = 10**9
    pp = (F((pp[0]*pden).__floor__(), pden),
          F((pp[1]*pden).__ceil__(), pden))
    delta = F(1999, 2000)
    require(kap[1]*(1+pp[1]/8) < delta, 'low-count contraction')
    require(kap[1]*(1+3*pp[1])*eight[1] < delta, 'high-count contraction')
    require(kap[1] < 1, 'positive-map fair contraction')
    coefficient_checks = tail_checks = recurrence_checks = 0
    for n in range(1, 17):
        for p in (F(1, 1000), F(1, 100), F(1, 7)):
            tt = tails(n, p)
            nn = tails(n+1, p)
            for k in range(n):
                require(F(n-k, n+1)*nn[k]+F(k+1, n+1)*nn[k+1] == tt[k],
                        ('tail transport', n, k, p))
                tail_checks += 1
        tt = tails(n, pp[1])
        for h in range(n+1):
            negative = F(0)
            for k in range(n):
                den = (n-k)*comb(n, k)*2**(n-k)
                eta = F(choose(h, k)*(2*h-n-k), den)
                negative += tt[k]*max(-eta, 0)
            if 16*h <= 9*n:
                bound = F(8, 2**n)*(1+pp[1]/8)**n
            else:
                # Raise the exact inequality to the eighth power to avoid
                # an uncertified floating 2^(-n/8).
                require((negative*2**n)**8*2**n <= (1+3*pp[1])**(8*n),
                        ('high-count coefficient bound', n, h))
                bound = F(8, 2**n)*(delta/kap[1])**n
            require(negative <= bound, ('negative coefficient bound', n, h))
            require(kap[1]**n*negative <= F(8, 2**n)*delta**n,
                    ('weighted coefficient bound', n, h))
            coefficient_checks += 1
    # The Chernoff repair covers the ORIGINAL p=1/7, rho=487/500
    # weights, not just the exploratory small-exponent split above.
    rho, gamma = F(487, 500), F(99, 100)
    require(F(61, 10)**2 > 37, 'rational square-root enclosure')
    require(rho*F(71, 70) < gamma, 'original-weight contraction')
    original_checks = 0
    for n in range(1, 17):
        tt = tails(n, F(1, 7))
        for h in range(n+1):
            negative = F(0)
            for k in range(n):
                den = (n-k)*comb(n, k)*2**(n-k)
                eta = F(choose(h, k)*(2*h-n-k), den)
                negative += tt[k]*max(-eta, 0)
            require(rho**n*negative <= F(n, 6*2**n)*gamma**n,
                    ('original marked coefficient theorem', n, h))
            original_checks += 1
    pp = (F(1, 7), F(1, 7))
    kap = (rho, rho)
    result = []
    previous_R = (F(0), F(0))
    for n in range(16):
        layer = tree(n)
        R = 3**(n+1)
        tt = (tails(n+1, pp[0]), tails(n+1, pp[1]))
        force_lower = force_upper = carry_upper = F(0)
        next_layer = tree(n+1) if n <= 8 else None
        for k in range(n+1):
            Z = comb(n, k)*2**(n-k)
            denominator = 4*(n+1)*Z
            forcing = defaultdict(int)
            ideal = defaultdict(int)
            actual = defaultdict(int)
            decomposition = defaultdict(int)
            local_carry = F(0)
            for (r, q, h), count in layer.items():
                t = 3**(n-h)*r
                d = 3**(n-h)
                xi = 2*(k+1)*choose(h, k)-(n-k+1)*choose(h, k-1)
                en = choose(h, k)*(2*h-n-1-k)
                on = choose(h+1, k)*(2*h+1-n-k)
                require(on-en == xi, ('full forcing coefficient', n, h, k))
                sign = 2*(r%2)-1
                forcing[t] += count*sign*xi
                forcing[t+R] -= count*sign*xi
                low, high = 3*t, 3*(t+R)
                ep = low if r%2 == 0 else high
                op = high if r%2 == 0 else low
                ideal[ep] += 2*count*en
                ideal[op] += 2*count*on
                actual[ep] += 2*count*en
                actual[op+d] += 2*count*on
                decomposition[low] += count*(en+on+sign*xi)
                decomposition[high] += count*(en+on-sign*xi)
                if on < 0:
                    # Delta = L(op/(6R))-L((op+d)/(6R)).
                    gap_upper = F(6*R*d, op*(op+d))+F(2*d, 6*R)
                    local_carry += F(-2*count*on, denominator)*gap_upper
            require(normal_dict(ideal) == normal_dict(decomposition),
                    ('ideal fair plus forcing measure', n, k))
            if next_layer is not None:
                direct = defaultdict(int)
                for (rr, qq, hh), count in next_layer.items():
                    # Actual next common conductor is 3R; lift it to 6R.
                    tnext = 2*3**(n+1-hh)*rr
                    direct[tnext] += 2*count*choose(hh, k)*(2*hh-n-1-k)
                require(normal_dict(actual) == normal_dict(direct),
                        ('terminal signed measure', n, k))
                recurrence_checks += 1
            lo, hi = norm_interval(forcing, 2*R)
            force_lower += tt[0][k]*lo/denominator
            force_upper += tt[1][k]*hi/denominator
            carry_upper += tt[1][k]*local_carry
        scaled_F = (kap[0]**(n+1)*force_lower, kap[1]**(n+1)*force_upper)
        scaled_C = kap[1]**(n+1)*carry_upper
        # A separate direct current norm at depth n tests the actual state.
        root_lower = root_upper = F(0)
        nt = (tails(n, pp[0]), tails(n, pp[1]))
        for k in range(n):
            events = defaultdict(int)
            den = (n-k)*comb(n, k)*2**(n-k)
            for (r, q, h), count in layer.items():
                events[3**(n-h)*r] += count*choose(h, k)*(2*h-n-k)
            lo, hi = norm_interval(events, R)
            root_lower += nt[0][k]*lo/den
            root_upper += nt[1][k]*hi/den
        scaled_R = (kap[0]**n*root_lower, kap[1]**n*root_upper)
        # Quantities are exact rational enclosures; this inequality only
        # checks consistency, not the unproved all-depth forcing supplier.
        if n > 0:
            previous = result[-1]
            require(scaled_R[0] <= kap[1]*previous_R[1]+previous['F_upper']+previous['C_upper'],
                    ('weighted recurrence enclosure', n))
        result.append(dict(n=n, R_lower=scaled_R[0], R_upper=scaled_R[1],
                           F_lower=scaled_F[0], F_upper=scaled_F[1], C_upper=scaled_C))
        previous_R = scaled_R
        print(json.dumps(dict(n=n, R=[float(x) for x in scaled_R],
                              forcing=[float(x) for x in scaled_F],
                              carry_upper=float(scaled_C))), flush=True)
    # The first actual parity forcing already has a positive interval:
    # at n=1,k=0, (1,3) is odd below the even endpoint (8,9).
    require(result[1]['F_lower'] > 0, 'actual first forcing is nonzero')
    print(json.dumps(dict(coefficient_checks=coefficient_checks,
                          original_coefficient_checks=original_checks,
                          tail_checks=tail_checks,
                          recurrence_checks=recurrence_checks,
                          p_interval=[str(x) for x in pp],
                          homogeneity_interval=[str(x) for x in kap],
                          exploratory_delta=str(delta),
                          original_decay=str(gamma))), flush=True)


if __name__ == '__main__':
    main()
