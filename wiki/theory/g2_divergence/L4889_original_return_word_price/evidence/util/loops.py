"""Actual carry-loop occupation, original divisibility, and inverse prices."""

from fractions import Fraction as F
from math import gcd

from util.preparation import orbit, pair, at, depth, require



def affine(word):
    p, b = 1, 0
    for j, e in enumerate(word):
        if e == '1':
            p *= 3
            b = 3*b + 2**j
    return p, b


def forced(word):
    a, c = 1, 0
    states, fw = [(a, c)], []
    for bit in word:
        e = int(bit)
        f = (e+c) & 1
        aa = a+f-e
        k = f+min(a, 0)-min(aa, 0)
        num = 3**k*c+3**max(-aa, 0)*(1-f)-3**max(aa, 0)*(1-e)
        require(num % 2 == 0, 'integral carry')
        a, c = aa, num//2
        states.append((a, c))
        fw.append(str(f))
    return ''.join(fw), states


def ordinary_source(word):
    p, b = affine(word)
    return (-b*pow(p, -1, 2**len(word))) % 2**len(word)


def qstep(x):
    require(x.denominator & 1, 'odd denominator')
    return (3*x+1)/2 if x.numerator & 1 else x/2


def qword(x, word):
    for bit in word:
        require(x.numerator % 2 == int(bit), 'rational original parity')
        x = qstep(x)
    return x


def val(n, p):
    require(n != 0, 'finite valuation')
    n = abs(n)
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


def fval(x, p):
    return val(x.numerator, p)-val(x.denominator, p)


def ds(values):
    out = [0]*len(values)
    future = 3
    for i in range(len(values)-1, -1, -1):
        future = max(3*depth(values[i]), future-2)
        out[i] = future
    return out


def depth_at(values, scores, t):
    return scores[t] if t < len(values) else 3 if at(values, t) == 1 else 1


def loop_data(n, t, length):
    rows = pair(n)
    require(rows[t][3:] == rows[t+length][3:], 'actual carry return')
    v = ''.join(str(r[2] & 1) for r in rows[t:t+length])
    u = ''.join(str(r[1] & 1) for r in rows[t:t+length])
    vp = ''.join(str(r[2] & 1) for r in rows[:t])
    up = ''.join(str(r[1] & 1) for r in rows[:t])
    require(v.count('1') == u.count('1'), 'return weights')
    P, B = affine(vp)
    R, C = affine(v)
    D = 2**length-R
    rho = F(C, D)
    kappa = (F(B)-2**t*rho)/P
    Y = rows[t][2]
    N = D*Y-C
    A0, B0 = D*P, D*B-2**t*C
    require(A0*((n-1)//2)+B0 == 2**t*N, 'entire original numerator')
    actual_copies = 0
    values = orbit((n-1)//2)
    while actual_copies < 1000:
        start = t+actual_copies*length
        vv = ''.join(str(at(values, k) & 1) for k in range(start, start+length))
        if vv != v:
            break
        actual_copies += 1
    if N:
        require(actual_copies <= val(N, 2)//length, 'word repetition source price')
    inv = []
    for j in range(1, 7):
        hm = F(2**length, R)**j*(F(n-1, 2)+kappa)-kappa
        nm = 2*hm+1
        if R > 2**length and F(n-1, 2)+kappa > 0:
            require(nm < n, 'expanding-loop rational descent')
        if hm > 0:
            yy = qword(hm, vp)
            xx = qword(qstep(nm), up)
            for _ in range(j):
                yy, xx = qword(yy, v), qword(xx, u)
            require((xx, yy) == (rows[t][1], rows[t][2]), 'rational original join')
        if fval(kappa, 3) < 0:
            require(fval(hm, 3) == fval(kappa, 3)-j*v.count('1'),
                    'whole-source ternary denominator obstruction')
        inv.append(dict(j=j, source=str(nm), positive=nm > 0, integral=nm.denominator == 1))
    return dict(original=n, t=t, length=length, entry=list(rows[t]),
                exit=list(rows[t+length]), input=u, output=v,
                prefix_weight=vp.count('1'), prefix_carry=B,
                multiplier=str(F(R, 2**length)), rho=str(rho), kappa=str(kappa),
                v3_kappa=fval(kappa, 3), original_A=A0, original_B=B0,
                original_N=A0*((n-1)//2)+B0, repetitions=actual_copies,
                repetition_bound=val(N, 2)//length if N else None,
                displayed_floor=min(r[1] for r in rows[:t+length+1]),
                inverse_candidates=inv)


def family():
    rows = pair(5535)
    prefix = ''.join(str(r[2] & 1) for r in rows[:25])
    padding = None
    for k in range(20):
        fw, states = forced('1'*k+prefix+'101')
        full = '1'+fw
        s = 0
        good = True
        for j, bit in enumerate(full, 1):
            s += bit == '1'
            if 3**s < 2**j:
                good = False
        if good:
            padding = k
            break
    require(padding is not None, 'finite floor-paying prefix')
    prefix = '1'*padding+prefix
    t = len(prefix)
    records = []
    for copies in (1, 2, 4, 8, 16, 32, 64):
        ew = prefix+'101'*copies
        fw, states = forced(ew)
        n = ordinary_source('1'+fw)
        require(n >= 3 and n & 1, 'positive original')
        actual = pair(n)
        require(''.join(str(r[1] & 1) for r in actual[:len(fw)]) == fw,
                'fixed original input')
        require(''.join(str(r[2] & 1) for r in actual[:len(ew)]) == ew,
                'fixed original companion')
        require(min(r[1] for r in actual[:len(ew)+1]) >= n, 'entire displayed floor')
        require(all(states[t+3*j] == (-1, -21) for j in range(copies+1)),
                'same carry state returns')
        inward = F(0)
        for tt in range(t, t+3*copies):
            _, x, y, a, c = actual[tt]
            p, q = 3**max(a, 0), 3**max(-a, 0)
            J = q*(1-(x&1))-p*(1-(y&1))
            inward += max(F(0), F(-J, c))
        require(inward == F(copies, 7), 'loop inward expenditure')
        nv, hv = orbit(n), orbit((n-1)//2)
        nx, hy = ds(nv), ds(hv)
        quiets = [dict(t=t+3*j,
                       dx=depth_at(nv, nx, t+3*j+1),
                       dy=depth_at(hv, hy, t+3*j)) for j in range(copies)]
        data = loop_data(n, t, 3)
        require(data['output'] == '101' and data['input'] == '011', 'same loop words')
        require(data['v3_kappa'] < 0, 'nonintegral pulled-back pole')
        require(data['kappa'] == '1116403817/387420489', 'fixed original pole')
        source_form = 387420489*n+1845387145
        require(val(source_form, 2) >= 27+3*copies, 'fixed original repetition charge')
        records.append(dict(copies=copies, original=n, bits=n.bit_length(),
                            history_length=len(nv), companion_length=len(hv),
                            inward=str(inward), repetition_bound=data['repetition_bound'],
                            quiets=quiets, first_inverse=data['inverse_candidates'][0],
                            kappa=data['kappa']))
    return dict(padding=padding, prefix=prefix, t=t, rows=records)


def checks():
    loops = [loop_data(17023, 26, 2), loop_data(17023, 12, 57), loop_data(5535, 25, 3)]
    first, second = loops[:2]
    residual = second['original_A']*first['original_B']-first['original_A']*second['original_B']
    require(residual == second['original_A']*first['original_N']-first['original_A']*second['original_N'],
            'whole original subtraction')
    require(residual != 0, 'nonzero actual two-window residual')
    need = min(first['t']+first['length'], second['t']+second['length'])
    require(residual % 2**need == 0, 'retained dyadic precision')
    require((2**57-2**2) % 3 != 0, 'odd gap difference unit')
    primitive = []
    for row in (first, second):
        g = gcd(row['original_A'], row['original_B'])
        primitive.append((row['original_A']//g, row['original_B']//g))
    a1, b1 = primitive[0]
    a2, b2 = primitive[1]
    common = gcd(a1, a2)
    primitive_residual = (a2//common)*b1-(a1//common)*b2
    require(primitive_residual != 0 and val(primitive_residual, 2) == need,
            'primitive original subtraction precision')
    return dict(loops=loops, family=family(),
                two_window=dict(original=17023, lengths=[2, 57],
                                difference=str(F(first['kappa'])-F(second['kappa'])),
                                residual=residual, v2_residual=val(residual, 2),
                                forced_precision=need,
                                residual_bits=abs(residual).bit_length(),
                                primitive_forms=primitive,
                                primitive_residual=primitive_residual,
                                primitive_residual_bits=abs(primitive_residual).bit_length()))
