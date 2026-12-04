"""First tests of ternary rank credit and periodic post-unblocking repair.

Finite positive original lifts only. No infinite-survivor assertion.
"""
import json
from fractions import Fraction
from .common import need

A0, DA = 121033243190, 125524238436
FIXED_J = 326211293769454532
PREFIX = '111100110101101101011011011010110110101101101101011011010110110'


def val(n, p):
    need('n', n)
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def step(x, a=3, eps=1):
    return (a*x+eps)//2 if x & 1 else x//2


def rho(x):
    y = x >> val(x, 2)
    r = val(y+1, 3)
    return ((y+1)//3**r) * 2**r


def run_credit():
    count, resonances, descent = 0, [], []
    for x in range(1, 100001, 2):
        k = val(x+1, 2)
        v = (x+1) >> k
        r = val(v, 3)
        z = 3**k*v-1
        q = val(z, 2)
        y = z >> q
        rp = val(y+1, 3)
        s = 0 if q % 2 else 1 + val(q//2, 3)
        need('s == val(2 ** q - 1, 3)', s == val(2**q-1, 3))
        if s != k+r:
            need('rp == min(s, k + r)', rp == min(s, k+r))
        else:
            need('rp >= s', rp >= s)
            resonances.append(dict(x=x, y=y, k=k, q=q, r=r, rp=rp))
        ratio = Fraction(3, 2)**(k+r-rp) / 2**q
        ratio *= 1 + Fraction(2**q-1, 3**k*v)
        need('ratio == Fraction(rho(y), rho(x))', ratio == Fraction(rho(y), rho(x)))
        if rp >= k+r:
            need('q >= 2 and rho(y) < rho(x)', q >= 2 and rho(y) < rho(x))
            descent.append(x)
        count += 1
    return dict(run_exits=count, resonant_examples=resonances[:12],
                resonance_count=len(resonances),
                noncancelling_resonance=next(z for z in resonances if z['rp']==z['k']+z['r']),
                high_credit_descents=len(descent))


def lift_word(word):
    o, D = 0, 0
    for t, b in enumerate(word):
        if b == '1':
            o += 1
            D = 3*D + (1 << t)
    T = len(word)
    mod = 1 << T
    yres = (10-D*pow(3, -o, mod)) % mod
    need('yres % 16 == 9', yres % 16 == 9)
    j = 0
    for h in range(4, T):
        m = 1 << (h+1)
        if pow(3, A0+DA*j, m) != yres % m:
            j += 1 << (h-4)
        need('pow(3, A0 + DA * j, m) == yres % m', pow(3, A0+DA*j, m) == yres % m)
    return j


def fixed_prefix_search(j, word):
    T = len(word)
    A = A0+DA*j
    N = 3*(A-2)//2
    mod = 1 << (T+32)
    x = (pow(3, A, mod)-10) % mod
    c, o = -10, 0
    counts, cs, states = [o], [c], []
    U = None
    max_q, max_r, rank_ok = 0, 0, True
    for t in range(T+1):
        q = val(x, 2)
        need('q < 32', q < 32)
        carry = c+(1 << (t+q))
        need('carry', carry)
        r = val(carry, 3)
        need('r < A + o', r < A+o)
        # x_t>=3^(A-1)/2^t, and rho>=3^(A-1-r)/2^(t+q).
        rank_ok &= 19*((A-1-r)//12)-(t+q) >= N
        max_q, max_r = max(max_q, q), max(max_r, r)
        states.append([o,c,q,r])
        if c+(1 << t) >= 0 and U is None:
            U = t
        if t == T:
            break
        need('x & 1 == int(word[t])', x & 1 == int(word[t]))
        if x & 1:
            c, o = 3*c+(1 << t), o+1
        x = step(x)
        counts.append(o)
        cs.append(c)
    lo, hi = o-T, o
    need('1 <= A + lo and A + hi < N - 1', 1 <= A+lo and A+hi < N-1)
    power = pow(3, A+lo, mod)
    best, hit = None, None
    for d in range(lo, hi+1):
        z, do, dc = (power-1) % mod, 0, -1
        for t in range(T if best is None else best):
            if z & 1:
                do, dc = do+1, 3*dc+(1 << t)
            z = step(z)
            s = t+1
            if d+do == counts[s] and dc == cs[s]:
                if best is None or s < best:
                    best, hit = s, d
                break
        power = 3*power % mod
    return dict(j=j, A=A, N=N, clocks=T, U=U,
                first_formal=None if best is None else [best,hit],
                complete_offset_interval=[lo,hi],
                source_rank_above_original_through_prefix=rank_ok,
                max_v2=max_q, max_odd_part_v3=max_r,
                source_states=states)


def periodic_tests():
    prefix = PREFIX
    out = []
    for block in ('110','101','110101','11110111000','11110110100',
                  '1101110','1110110'):
        word = prefix + block*24
        j = lift_word(word)
        row = fixed_prefix_search(j, word)
        row.update(block=block, repetitions=24, word=word)
        del row['source_states']
        out.append(row)
        print(json.dumps({k:row[k] for k in ('block','clocks','U','first_formal')}), flush=True)
    return out


def actual_continuation():
    j, T = FIXED_J, 256
    A = A0+DA*j
    mod = 1 << (T+16)
    x, z = (pow(3,A,mod)-10)%mod, (pow(3,A+13,mod)-1)%mod
    os, od, cs, cd, word, states = 0, 0, -10, -1, '', []
    for t in range(T+1):
        e = 13+od-os
        u, v = 3**max(-e,0), 3**max(e,0)
        need('(u * cd - v * cs) % (1 << t) == 0', (u*cd-v*cs)%(1<<t) == 0)
        c = (u*cd-v*cs)//(1<<t)
        if 59 <= t <= 85 or (e,c)==(0,0):
            states.append([t,e,c,x&1])
        if t == 63:
            need('(e, c) == (1, 2) and word == PREFIX', (e,c)==(1,2) and word==PREFIX)
        if (e,c)==(0,0):
            break
        if x&1:
            os,cs = os+1,3*cs+(1<<t)
        if z&1:
            od,cd = od+1,3*cd+(1<<t)
        word += str(x&1)
        x,z = step(x),step(z)
    need('t == 121', t == 121)
    out = fixed_prefix_search(j,word)
    out.pop('source_states')
    out.update(word=word,d13_states=states,d13_first_clock=t)
    need("out['first_formal'] == [121, 5]", out['first_formal'] == [121,5])
    return out


def two_sided_probe():
    out = []
    for j,T in ((0,226),(37,129),(FIXED_J,121)):
        A = A0+DA*j
        mod = 1 << (T+4)
        x, o, c = (pow(3,A,mod)-10)%mod, 0, -10
        so,sc = [0],[c]
        for t in range(T):
            if x&1:
                o,c = o+1,3*c+(1<<t)
            x=step(x)
            so.append(o);sc.append(c)
        lo,hi = o-T-1,o+1
        plus,minus = {},{}
        power = pow(3,A+lo,mod)
        for d in range(lo,hi+1):
            z,od,cd = (power-1)%mod,0,-1
            for t in range(T+1):
                if d+od==so[t]+1 and cd==3*sc[t]+(1<<(t+1)):
                    plus.setdefault(t,[]).append(d)
                if d+od==so[t]-1 and 3*cd==sc[t]-(1<<(t+1)):
                    minus.setdefault(t,[]).append(d)
                if t==T:
                    break
                if z&1:
                    od,cd = od+1,3*cd+(1<<t)
                z=step(z)
            power=3*power%mod
        both=sorted(set(plus)&set(minus))
        need('not both', not both)
        out.append(dict(j=j,T=T,plus_times=sorted(plus),minus_times=sorted(minus),both=both,
                        complete_offset_interval=[lo,hi]))
    return out


def compact_rules():
    checked = 0
    for x0 in range(1,2001):
        for sign in (1,-1):
            if sign==1:
                z0 = 3*x0+2
            elif x0>2 and (x0-2)%3==0:
                z0 = (x0-2)//3
            else:
                continue
            x,z=x0,z0
            while x&1:
                need('z & 1', z&1)
                x,z=step(x),step(z)
            x,z=step(x),step(z)
            p=x&1
            x,z=step(x),step(z)
            pays = (sign==1 and p==1) or (sign==-1 and p==0)
            need('(x == z) == pays', (x==z)==pays)
            if not pays:
                need('z == 9 * x + 2 if sign == 1 else 9 * z == x - 2', z==9*x+2 if sign==1 else 9*z==x-2)
            checked += 1
    # The fixed integral carry and finite odd phase are map-specific.
    need('step(5, 5, 1) != 3 * step(1, 5, 1) + 2', step(5,5,1) != 3*step(1,5,1)+2)
    need('step(1, 3, -1) == 1', step(1,3,-1)==1)
    return dict(native_compact_departures=checked,
                five_x_plus_one_fixed_carry_fails=True,
                three_x_minus_one_positive_all_odd_source=1)
