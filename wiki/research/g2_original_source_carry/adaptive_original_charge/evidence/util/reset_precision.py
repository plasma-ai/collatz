"""Exact primitive reset height and relative-cost checks.

Reconstructs
the same original paid source and both reset coordinates, then computes the
primitive pullback quotient independently. Large words use exact whole-cylinder
formulas rather than a step-by-step long trace. All checks survive python -O.
"""

from fractions import Fraction as F
import json

from .core import I, P, w, affine, trace, step, depth, price, original, full_depth, require
from .reset_words import compose, literal, repeat_i, apply, select, q_mod
from .size_charge import rising_edge


def vp(n, p):
    require(n != 0, 'finite valuation')
    n = abs(n)
    lo, hi = 0, 1
    while n % p**hi == 0:
        lo, hi = hi, 2*hi
    while lo+1 < hi:
        mid = (lo+hi)//2
        if n % p**mid == 0:
            lo = mid
        else:
            hi = mid
    return lo


def rational_word(x, word):
    for bit in word:
        require((x.numerator % 2) == int(bit), 'negative-center literal parity')
        x = (3*x+1)/2 if bit == '1' else x/2
        require(x < 0, 'negative-center whole-word sign')
    return x


def original_pullback(L):
    k = select((1 << L)-1, L+1)
    r, s = 6+256*k, max(6, (L+11)//3)
    e, B = r//2+4, (3*r-8)//2
    head = P+w(8)*2+w(16)+w(32)
    cut = compose(literal(head), repeat_i(r, True))
    whole = compose(compose(cut, repeat_i(s, True)), repeat_i(6, False))
    Aall, Ball, length = whole
    modulus = 1 << (3*length)
    residue = -Ball*pow(Aall, -1, modulus) % modulus
    n = next(residue+j*modulus for j in (1, 2, 3) if (residue+j*modulus) % 3 == 0)
    require((129*n-239) % 256 == 0, 'original source integrality')
    m = (129*n-239)//256
    require(m > 0 and price(m) < price(n), 'original J9 payment')
    xv, _, _, input_head = trace(n, len(head))
    yv, _, _, _ = trace(m, len(head))
    xF, yF = xv[-1], yv[-1]
    require(input_head == head, 'entire original input head')
    require(yF == F(43, 6912)*(xF+5)-F(1, 27), 'both original F coordinates')
    require((xF+5) % (1 << (3*r)) == 0, 'entire input reset cylinder')
    H = (xF+5) >> (3*r)
    require(H > 0, 'positive original conductor')
    x = apply(*cut, n)
    require(x == (3**(2*r)*H-5)//2, 'independent input reset endpoint')
    six, _, _, prefix = trace(yF, 6)
    require(prefix == '100101', 'actual source six-bit preperiod')
    N = (3*r-14)//2
    require((six[-1]-1) % (1 << (2*N)) == 0, 'whole alternating source guard')
    z = 1+3**N*((six[-1]-1) >> (2*N))
    require(z == 1+43*3**N*H, 'source conductor before nine-bit tail')
    tail, _, _, word = trace(z, 9)
    require(word == '010101000', 'actual full nine-bit tail')
    y = tail[-1]
    require(512*y == 101+43*3**B*H, 'both originals give integer reset identity')
    require((x+5) % (1 << (3*s)) == 0, 'next input guard')
    require(depth(y) == L and 3*s >= L+9, 'full source depth and contact horizon')
    a, q = F(43, 256*3**e), F(101*3**e-215, 512*3**e)
    require(y == a*(x+5)+q, 'complete variable-slope comparison')
    require(vp(613*3**e-215, 2)-9 == L, 'reset rational determines exact source depth')

    # Repair attempt: pay the whole reset using original input size, rather
    # than pretending that its contact quotient is one. No continuation is
    # presumed after this one exact F reset.
    source_weight = (3*r-2)//2
    G = F(3**source_weight, 1 << (3*r+1))
    cost = F(613, 512)/G-F(26, 27)
    require(F(y+1)/G-(yF+1) == cost, 'exact whole reset deposit')
    aF = F(43, 6912)
    cap, cap_next = aF*aF*(xF+5), a*a*(x+5)
    require(cost/cap < F(156928, 16641), 'original-size charge uniformly below ten')
    require(cap-cap_next/G >= cap/2, 'first reset has half-margin')
    require(cost+20*cap_next/G <= 20*cap, 'twentyfold budget pays whole first reset')
    relative_cost = cost/(yF+1)
    require(relative_cost**4*(xF+5)**3 < F(49653, 43)**4,
            'first-reset relative cost has a uniform three-quarter power bound')

    # The source-based negative center makes y=-1 at this input cut.
    u, v, K = (613*3**e+215)//2, 43, L+8
    require(F(-u, v) == -5-(q+1)/a, 'center belongs to this exact paid source')
    require(vp(x*v+u, 2) == K, 'full binary contact')
    a_cut, A, t = cut
    o = 143+2*r
    require(a_cut == 3**o and t == 217+3*r, 'original input clocks and odd count')
    c = min(o, vp(x*v+u, 3))
    require(c == e and (y+1) % 3 != 0, 'exact primitive ternary cancellation')
    U = ((1 << t)*u+A*v)//3**c
    V = 3**(o-c)*v
    require(__import__('math').gcd(U, V) == 1, 'primitive original pullback')
    h = (x*v+u)//((1 << K)*3**c)
    require(n*V+U == (1 << (t+K))*h, 'original contact identity')
    require(h == (y+1) >> L, 'contact quotient equals actual source odd part')
    require((1 << (L+9))*h == 613+43*3**B*H, 'exact precision cost with original conductor')
    require(h >= 11, 'height one excluded at every selected reset')
    require(F(h, H) > F(43, 613)*F(3)**(r-8), 'positive explicit quotient lower bound')
    negative_word = (I*((K+2)//3))[:K]
    rational_word(F(-u, v), negative_word)
    extended = compose(cut, literal(negative_word))
    Aext, Bext, text = extended
    # (U+V) / (C*2^(t+K)) > h, with C=(1+beta)/(n+beta).
    margin_left = (U+V)*(Aext*n+Bext)
    margin_right = h*(1 << text)*(Aext+Bext)
    require(margin_left > margin_right, 'whole-sign original height surplus')
    endpoint = apply(Aall, Ball, 3*length, n)
    require(depth(n) == 4 and (endpoint+1)**3 <= 1 << (6*length+12), 'full input D=12 cutoff')
    result = dict(L=L, k=k, r=r, e=e, B=B, K=K, c=c, t=t,
                  original_bits=n.bit_length(), conductor_bits=H.bit_length(),
                  quotient_bits=h.bit_length(), primitive_V_v3=o-c,
                  no_height_one=True, full_input_D=12)
    print('original reset', json.dumps(result, sort_keys=True))
    return result


def height_one_is_not_a_meeting():
    # Full L4680 contact and strict budget; the two paid original orbits have
    # no shared value in the entire three-step contact window.
    n, m, u, v, K = 7, 1, 1, 1, 3
    xs, _, _, word = trace(n, K)
    ys, _, _, _ = trace(m, K)
    require(price(m) < price(n), 'small original is paid')
    require(n*v+u == 1 << K, 'primitive contact quotient one')
    rational_word(F(-u, v), word)
    a, b = affine(word)
    beta = b/a
    C = (1+beta)/(n+beta)
    require(u+v < 2*C*(1 << K), 'strict original height budget')
    require(set(xs).isdisjoint(ys), 'no meeting through either contact window')
    print('height-one witness', dict(n=n, m=m, input=xs, source=ys, C=str(C)))


def reset_modular_tests():
    for precision in range(1, 11):
        values = {q_mod(k, precision) for k in range(1 << precision)}
        require(len(values) == 1 << precision, 'reset binary isometry finite reduction')
    for k in range(65):
        r, e = 6+256*k, 7+128*k
        B = (3*r-8)//2
        L = vp(613*3**e-215, 2)-9
        require(L >= 0, 'integral reset rational')
        lower = F(613+43*3**B, 1 << (L+9))
        require(lower > 10, 'reset lower bound before any original lift')
    print('reset modular checks: bijections K<=10; exact quotient lower bound k=0..64')


def changed_map_first_test():
    def changed(x):
        return 3*x if x % 3 == 0 else step(x)
    require([changed(x) for x in (1, 2, 3, 9)] == [2, 1, 9, 27], 'modified-map first branches')
    x = 3
    for t in range(80):
        require(x == 3**(t+1) and depth(x) in (1, 2), 'explicit divergent bounded-depth ray')
        x = changed(x)
    require(price(1) == 2 and price(3) == 4, 'modified-map minimum has singleton paid bank')
    # J(x)>=x+1 excludes x>=4 from having smaller J; 1 and 2 are cyclic.
    require(2*(changed(3)+1) != 3*(3+1), 'modified map FAILS exact native transport')
    print('relativization first test: divergent H2 minimum 3, bank {1} cyclic; native transport fails 20 != 12')


def word_window_and_dual_limit_first_tests():
    best = 0
    for i in range(3):
        for j in range(2):
            run = 0
            for t in range(60):
                run = run+1 if I[(i+t) % 3] == '10'[(j+t) % 2] else 0
                best = max(best, run)
    require(best == 3, 'uniform no long matching window in reset middles')
    print('window first test: longest common consecutive parity run in reset middles = 3')
    for p in (3, 5):
        a, b = affine(I, p=p)
        center = -b/(a-1)
        require(center < 0, 'expanding repeated word has negative rational fixed point')
        for count in (1, 2, 4, 8, 16):
            word = I*count
            aa, bb = affine(word, p=p)
            modulus = 1 << len(word)
            rho = -int(bb*modulus)*pow(int(aa*modulus), -1, modulus) % modulus
            n = rho+modulus
            x = n
            for bit in word:
                require(x % 2 == int(bit), 'positive exact finite dual-limit prefix')
                x = step(x, p=p)
            if p == 3:
                padded_n = original(word)
                require(full_depth(padded_n) == 6, 'positive finite realization has full D six')
        print('dual-limit first test', dict(p=p, density='2/3', real_negative_center=str(center)))


def controls():
    for p, sign, seeds, periods in ((3, -1, (1, 5, 17), (1, 3, 11)),
                                    (5, 1, (1, 13, 17), (5, 7, 7))):
        for seed, period in zip(seeds, periods):
            x = seed
            for t in range(period):
                bit, z = x % 2, (p-2)*x+sign
                xn = step(x, p, sign)
                require(2*((p-2)*xn+sign) == p**bit*z+sign*(1-bit), 'native control recurrence')
                require(t == period-1 or xn != seed, 'minimal control period')
                x = xn
            require(x == seed, 'native control closure')
            print('native control', p, sign, seed, period)


def main():
    height_one_is_not_a_meeting()
    reset_modular_tests()
    for L in (1, 2, 4, 6):
        original_pullback(L)
    # A newly paid first reset does not make the ungrouped quadratic budget
    # telescope: this unchanged-original reached edge has negative margin.
    rising_edge(strict=True)
    changed_map_first_test()
    word_window_and_dual_limit_first_tests()
    controls()
    print('PASS: scoped exact first tests; no divergent original or cofinal supplier asserted.')
