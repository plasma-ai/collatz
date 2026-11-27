"""First tests for the fully coalesced tilted-minus-fair current.

Exact rational intervals enclose the fourth roots and harmonic kernel.
One- and two-step forcing tests have total endpoint depth at most 16.
"""
from collections import defaultdict
from fractions import Fraction as F
import json
from .marked import root_interval, tree, require


SCALE = 2**96


def add(events, point, interval, count=1):
    lo, hi = interval
    if count < 0:
        lo, hi = hi, lo
    events[point][0] += count*lo
    events[point][1] += count*hi


def norm(events, conductor):
    rows = sorted(events.items())
    lower = upper = F(0)
    ml = mh = 0
    for j, (r, (lo, hi)) in enumerate(rows):
        require(0 < r < conductor, ('positive phase', r, conductor))
        ml += lo
        mh += hi
        if j+1 == len(rows):
            # Every measure evaluated here has exact total mass zero.
            require(ml <= 0 <= mh, ('total-mass enclosure', ml, mh))
            break
        ss = rows[j+1][0]
        gap = F(conductor*(ss-r), r*ss)
        lower += max(ml, 0)*gap/SCALE
        upper += max(mh, 0)*(gap+F(2*(ss-r), conductor))/SCALE
    return lower, upper


def integer_interval(pair):
    return (int((SCALE*pair[0]).__floor__()), int((SCALE*pair[1]).__ceil__()))


def product(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def transitions(r, q):
    return (((r+q*(r%2))//2, q, 0),
            ((3*r+1+3*q*(1-r%2))//2, 3*q, 1))


def main():
    b = root_interval(F(1, 2), 4, 10**20)
    c = root_interval(F(3), 4, 10**20)
    a = product(b, c)
    kap = (b[0]*(1+c[0])/2, b[1]*(1+c[1])/2)
    pref = ((a[0]-b[1])/4, (a[1]-b[0])/4)
    require(0 < pref[0] < pref[1], 'positive forcing factor')
    records = []
    for n in range(16):
        layer = tree(n)
        R = 3**(n+1)
        base = ((b[0]/2)**n, (b[1]/2)**n)
        fair = ((kap[0]/2)**n, (kap[1]/2)**n)
        tilted = [product(base, (c[0]**h, c[1]**h)) for h in range(n+1)]
        zeta = [integer_interval((tt[0]-fair[1], tt[1]-fair[0])) for tt in tilted]
        forceweights = [integer_interval(product(pref, tt)) for tt in tilted]
        endpoint = defaultdict(lambda: [0, 0])
        forceactual = defaultdict(lambda: [0, 0])
        forceideal = defaultdict(lambda: [0, 0])
        blocktwo = defaultdict(lambda: [0, 0])
        S_lower = S_upper = carry_upper = F(0)
        block_coeff = [(c[0]**j-(1+c[1])**2/4,
                        c[1]**j-(1+c[0])**2/4) for j in range(3)]
        blockweights = [[integer_interval(product(product(tt, (b[0]**2/4, b[1]**2/4)),
                                                     block_coeff[j]))
                         for j in range(3)] for tt in tilted]
        for (r, q, h), count in layer.items():
            t = 3**(n-h)*r
            d = 3**(n-h)
            add(endpoint, t, zeta[h], count)
            ep = 3*(t+R*(r%2))
            op = 3*(t+R*(1-r%2))
            add(forceactual, op+d, forceweights[h], count)
            add(forceactual, ep, forceweights[h], -count)
            add(forceideal, op, forceweights[h], count)
            add(forceideal, ep, forceweights[h], -count)
            S_lower += count*tilted[h][0]*F(q, 3*r)
            S_upper += count*tilted[h][1]*F(q, 3*r)
            gap_upper = F(6*R*d, op*(op+d))+F(2*d, 6*R)
            carry_upper += F(count, 2)*kap[1]*max(fair[1]-tilted[h][0], 0)*gap_upper
            if n <= 14:
                for rr, qq, j in transitions(r, q):
                    for rrr, qqq, jj in transitions(rr, qq):
                        jo = j+jj
                        tnext = 3**(n+2-h-jo)*rrr
                        add(blocktwo, tnext, blockweights[h][jo], count)
        Q = norm(endpoint, R)
        Phi = norm(forceactual, 6*R)
        ideal = norm(forceideal, 6*R)
        block = norm(blocktwo, 9*R) if n <= 14 else None
        # The actual odd carry can only move this forcing CDF downward,
        # since the tilted input is a positive measure.
        require(Phi[0] <= ideal[1], ('rightward forcing improvement', n))
        require(Q[0] <= 3*S_upper, ('upper pole equivalence', n))
        # H_(3*2^n) <= 1+log3+n log2 < 3+n; this coarse exact
        # replacement avoids uncertified logarithms in the finite test.
        require(Q[1] >= 3*S_lower-kap[1]**n*(1+3*(3+n)),
                ('lower pole equivalence', n))
        if n:
            old = records[-1]
            require(Q[0] <= kap[1]*old['Q'][1]+old['Phi'][1]+old['carry_upper'],
                    ('coalesced recurrence enclosure', n))
        records.append(dict(Q=Q, Phi=Phi, carry_upper=carry_upper, block=block))
        print(json.dumps(dict(n=n, Q=[float(v) for v in Q],
                              S=[float(S_lower), float(S_upper)],
                              forcing=[float(v) for v in Phi],
                              ideal_forcing=[float(v) for v in ideal],
                              carry_upper=float(carry_upper),
                              two_step=[float(v) for v in block] if block else None)), flush=True)
    # The near-half-phase family is actual, with ordinary (moving) sources.
    # It refutes paying every positive branch atom by C*Delta with one C.
    witnesses = []
    for j in (0, 1, 2, 4, 8, 16):
        h = 2*j
        q = 3**(h+1)
        r = (q-1)//2
        source = 3*2**h-1
        x = source
        for _ in range(h):
            require(x%2 == 1, ('same source odd prefix', j))
            x = (3*x+1)//2
        require(x == q-1 and x%2 == 0, ('all odd endpoint', j))
        x //= 2
        require(x == r and r%2 == 1, ('actual near-half odd endpoint', j))
        obase = F(r, 2*q)
        odd = obase+F(1, 6*q)
        even = F(r+q, 2*q)
        require(even == 3*odd, ('endpoint ratio', j))
        force_lower = (1/odd-1/even)/2
        delta_upper = F(1, 6*q)*(1/obase**2+2)
        require(force_lower > F(4, 3), ('forcing lower', j))
        require(delta_upper <= F(7, q), ('carry upper', j))
        require(force_lower/delta_upper > F(4*q, 21), ('unbounded local ratio', j))
        witnesses.append(dict(j=j, source=source, r=r, q=q,
                              certified_ratio_lower=str(F(4*q, 21))))
    require(records[12]['block'][1] < F(1, 100), 'two-step cancellation upper')
    require(kap[0]*records[12]['Phi'][0]+records[13]['Phi'][0] > F(23, 1000),
            'separate one-step forcing lower')
    # A two-step block repairs the old r=1,2 atomic pole, since OO is the
    # only positive word coefficient and its phase stays above 1/4.
    cycle_repairs = 0
    for h in (0, 1, 2, 4, 8, 16, 32):
        qq = 3**(h+1)
        for rr in (1, 2):
            ro, qo, _ = transitions(rr, qq)[1]
            roo, qoo, _ = transitions(ro, qo)[1]
            require(F(roo, qoo) >= F(1, 4), ('cycle block positive phase', rr, qq))
            cycle_repairs += 1
    # The stronger atomic claim still fails. Build actual root words with
    # terminal (7,3^(h+1)) by legitimate positive inverse blocks.
    source, length = 7, 0
    block_witnesses = []
    for h in range(1, 17):
        kk = next(k for k in range(1, 7) if (2**k*source)%9 == 7)
        source = (2**kk*source-1)//3
        length += kk
        x, rr, qq, odds = source, 2, 3, 0
        for _ in range(length):
            bit = x%2
            rr, qq, _ = transitions(rr, qq)[bit]
            if bit:
                x = (3*x+1)//2
                odds += 1
            else:
                x //= 2
        require(x == rr == 7 and qq == 3**(h+1) and odds == h,
                ('same ordinary source block witness', h, source, length))
        require(source%3 == 2 and source < 3*2**length, ('canonical ordinary source', h))
        children = []
        for rx, qx, j in transitions(7, qq):
            for ry, qy, jj in transitions(rx, qx):
                children.append((j+jj, F(ry, qy)))
        require(all(alpha >= F(1, 4) for j, alpha in children if j < 2),
                ('nonpositive block phases', h))
        require([alpha for j, alpha in children if j == 2] == [F(17, 9*qq)],
                ('positive block phase', h))
        require(F(17, 9*qq) < F(1, 4), ('positive pole interval', h))
        if h in (1, 2, 4, 8, 16):
            block_witnesses.append(dict(h=h, source=source, depth=length, q=qq,
                                        pole_lower_factor=str(F(9*qq, 17)-4)))
    print(json.dumps(dict(local_charge_witnesses=witnesses,
                          cycle_block_repairs=cycle_repairs,
                          block_atomic_witnesses=block_witnesses,
                          endpoint_depth_max=16,
                          one_step_test_depth_max=16,
                          block_input_depth_max=14)), flush=True)


if __name__ == '__main__':
    main()
