"""Exact finite return cylinders and complete bounded two-sided traversal."""
from math import gcd
from fractions import Fraction
import random
import time
import heapq


def need(test, label):
    if not test:
        raise ArithmeticError(label)


def valuation(n, p):
    need(n != 0, 'nonzero valuation input')
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def composite(word):
    power, exponent, constant = 1, 0, 0
    for a in word:
        p, c = 3**(a+4), 3**(a+4)+2**(a+1)
        constant = p*constant+(c << exponent)
        power *= p
        exponent += a+8
    return power, exponent, constant


def forward_class(word):
    p, e, c = composite(word)
    mod = 2**(e+1)
    return ((2**e-c)*pow(p, -1, mod)) % mod, mod


def backward_class(word):
    # word is listed in the order in which predecessors are visited.
    p, e, c = composite(tuple(reversed(word)))
    mod = 243*p
    return ((131*p+c)*pow(2**e, -1, mod)) % mod, mod


def crt(r, m, s, n):
    need(gcd(m, n) == 1, 'coprime CRT')
    return r + m*((s-r)*pow(m, -1, n) % n), m*n


def forward(n):
    a = valuation(n+1, 2)-1
    if a < 0:
        return None
    z = (n+1) >> (a+1)
    numerator = 3**(a+4)*z+1
    if numerator % 256 != 128:
        return None
    return numerator//128, a


def backward(n):
    b = valuation(128*n-1, 3)-5
    if b < 0:
        return None
    previous = ((128*n-1)//3**(b+5))*(3*2**(b+1))-1
    if previous <= 0 or previous % 243 != 131:
        return None
    need(forward(previous) == (n, b), 'actual inverse return')
    return previous, b


def physical(n, word, phase):
    x = n if phase == 0 else 2*n+1
    start = x
    for a in word:
        out = forward(n)
        need(out is not None and out[1] == a, 'specified canonical return')
        block = (3, 1, 2, 1) if phase == 0 else (1, 2, 1, 5)
        for e in (1,)*a+block:
            numerator = 3*x+1
            need(numerator % 2**e == 0 and (numerator >> e) % 2,
                 'literal odd physical successor, full unit forcing')
            x = numerator >> e
        n, phase = out[0], 1-phase
        need(x == (n if phase == 0 else 2*n+1), 'alternating-sheet literal join')
    return start, x


def first_tests():
    rng = random.Random(870604)
    words = [(3,)*r for r in (1, 2, 4, 8, 20)]
    words += [tuple(rng.randrange(3, 10) for _ in range(rng.randrange(1, 26))) for _ in range(100)]
    for w in words:
        r, m = forward_class(w)
        n, full_mod = crt(r, m, 131, 3**8)
        need(n % 486 == 131 and valuation(n+1, 2) >= 4 and
             5 <= valuation(128*n-1, 3) <= 7, 'every initial L8705 restriction')
        for phase in (0, 1):
            physical(n, w, phase)
        current = n
        for a in w:
            out = forward(current)
            need(out is not None and out[1] == a and out[0] > current,
                 'forced strictly increasing returns')
            current = out[0]
    # Explicit failure of closure of the infinite-alphabet survivor set.
    # The all-3 2-adic fixed point is -2203/139; inverse-branch images
    # for increasing first a converge to -1, where no return is defined.
    z = Fraction(-2203, 139)
    limit_checks = []
    for a in range(3, 20):
        x = Fraction(2**(a+1), 3**(a+4))*(128*z-1)-1
        v2 = valuation(x.numerator+x.denominator, 2)-valuation(x.denominator, 2)
        need(v2 == a+1, 'survivors approach the excluded point -1')
        limit_checks.append((a, v2))
    rows = []
    for depth in range(1, 7):
        fw = (3,)*depth
        rf, mf = forward_class(fw)
        one_sided, _ = crt(rf, mf, 131, 3**8)
        for b in (0, 1, 2):
            bw = (b,)*depth
            rb, mb = backward_class(bw)
            n, mod = crt(rf, mf, rb, mb)
            need(n >= 131 and n % 486 == 131, 'two-sided central integer')
            forward_values = [n]
            backward_values = [n]
            for a in fw:
                out = forward(forward_values[-1])
                need(out is not None and out[1] == a and out[0] > forward_values[-1],
                     'two-sided forward growth')
                forward_values.append(out[0])
            for a in bw:
                out = backward(backward_values[-1])
                need(out is not None and out[1] == a and out[0] > backward_values[-1],
                     'two-sided backward growth')
                backward_values.append(out[0])
            physical(n, fw, 0)
            physical(backward_values[-1], tuple(reversed(bw)), depth % 2)
            rows.append(dict(depth=depth, forward=fw, backward=bw,
                             least_prescribed_start=n, modulus=mod,
                             one_sided_restricted_start=one_sided,
                             forward_values=forward_values, backward_values=backward_values))
    return dict(prefixes=len(words), two_sided_prescribed=rows, boundary=limit_checks)


def exhaustive_two_sided(depth, bound, seconds=20):
    """Branch-and-bound over all paddings, without a padding cutoff.

    A timed cutoff is explicitly reported as incomplete. Positive central
    starts are parametrized r+m*t, t>=0; f+u*t and b+v*t are the two
    current endpoints. Caps preserve every previous minimum inequality.
    """
    started = time.monotonic()
    best, best_words = bound, None
    stack = [(131, 486, 131, 486, 131, 486, (), (), bound)]
    nodes = trials = 0
    complete = True
    while stack:
        nodes += 1
        if seconds is not None and nodes % 256 == 0 and time.monotonic()-started > seconds:
            complete = False
            break
        r, m, f, u, b, v, fw, bw, cap = heapq.heappop(stack)
        if r >= best and best_words is not None:
            break
        cap = min(cap, best)
        if r > cap:
            continue
        side = 0 if len(fw) == len(bw) else 1
        cur, coeff = (f, u) if side == 0 else (b, v)
        maximum = cur+coeff*((cap-r)//m)
        if side == 0:
            pads = range(3 if not fw else 0, (maximum+1).bit_length()-1)
        else:
            padmax = 0
            while 3**(padmax+6) <= 128*maximum-1:
                padmax += 1
            pads = range(min(2, padmax)+1 if not bw else padmax+1)
        for a in pads:
            trials += 1
            p, c, den = 3**(a+4), 3**(a+4)+2**(a+1), 2**(a+8)
            if side == 0:
                mod = 2*den
                target = ((den-c)*pow(p, -1, mod)) % mod
            else:
                mod = 243*p
                target = ((131*p+c)*pow(den, -1, mod)) % mod
            common = gcd(coeff, mod)
            if (target-cur) % common:
                continue
            step = mod//common
            parameter = ((target-cur)//common)*pow(coeff//common, -1, step) % step if step > 1 else 0
            rr, mm = r+m*parameter, m*step
            if rr > cap:
                continue
            ff, uu = f+u*parameter, u*step
            bb, vv = b+v*parameter, v*step
            if side == 0:
                need((p*ff+c) % den == 0 and p*uu % den == 0, 'forward class integrality')
                ff, uu = (p*ff+c)//den, p*uu//den
                fw2, bw2 = fw+(a,), bw
            else:
                need((den*bb-c) % p == 0 and den*vv % p == 0, 'backward class integrality')
                bb, vv = (den*bb-c)//p, den*vv//p
                fw2, bw2 = fw, bw+(a,)
            low, high = 0, (cap-rr)//mm
            for value, slope in ((ff, uu), (bb, vv)):
                h, h_slope = value-rr, slope-mm
                if h_slope > 0:
                    low = max(low, (-h+h_slope-1)//h_slope)
                elif h_slope < 0:
                    high = min(high, h//(-h_slope))
                elif h < 0:
                    high = -1
            if low > high:
                continue
            cap2 = rr+mm*high
            rr, ff, bb = rr+mm*low, ff+uu*low, bb+vv*low
            if len(fw2) == len(bw2) == depth:
                if rr <= best:
                    best, best_words = rr, (fw2, bw2)
            else:
                heapq.heappush(stack, (rr, mm, ff, uu, bb, vv, fw2, bw2, cap2))
    if best_words is not None:
        current = previous = best
        for a in best_words[0]:
            row = forward(current)
            need(row is not None and row[1] == a and row[0] >= best, 'winning forward path')
            current = row[0]
        for a in best_words[1]:
            row = backward(previous)
            need(row is not None and row[1] == a and row[0] >= best, 'winning backward path')
            previous = row[0]
    return dict(depth=depth, initial_bound=bound, minimum=best if complete else None,
                best=best, words=best_words, nodes=nodes, trials=trials,
                complete=complete, seconds=time.monotonic()-started)
