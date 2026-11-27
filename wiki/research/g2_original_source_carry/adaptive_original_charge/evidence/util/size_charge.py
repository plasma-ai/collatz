"""First tests of an unbounded-state completed-deposit budget.

Test Bellman budgets C*a**theta*(x+5) at actual F-reachable states.
The local cycle family at the end is explicitly outside F-reachability.
"""

from fractions import Fraction as F
from collections import deque

from .core import P, I, w, original, trace, price, require, full_depth


def binary_size(value):
    e = value.numerator.bit_length()-value.denominator.bit_length()
    return f'log2 in ({e-1},{e+1})'


def rational_trace(q, length):
    word = ''
    for _ in range(length):
        require(q.denominator % 2 == 1, 'odd denominator')
        bit = q.numerator % 2
        word += str(bit)
        q = (3*q+1)/2 if bit else q/2
    return q, word


def reset(delta, q, r):
    qk, pre = rational_trace(q, 3*r-8)
    e = delta+pre.count('1')-2*r
    qn, post = rational_trace(qk-215*F(3)**e, 9)
    return e+post.count('1'), qn, pre+post


def first_block_ratios():
    af = F(43, 6912)
    head = P+w(8)*2+w(16)+w(32)
    for r in (6, 12, 24, 48, 96):
        n = original(head+w(r)+I*6)
        m = F(129*n-239, 256)
        require(m.denominator == 1 and price(int(m)) < price(n), 'original payment')
        x = trace(n, len(head))[0][-1]
        y = trace(int(m), len(head))[0][-1]
        xv, _, _, iw = trace(x, 3*r+1)
        yv, gains, dep, ow = trace(y, 3*r+1)
        dn, qn, rw = reset(-3, F(-1, 27), r)
        require(iw == w(r) and rw == ow, 'actual block reset')
        gain, cost = gains[-1], dep[-1]
        an = F(43, 256)*F(3)**dn
        X, Xn = x+5, xv[-1]+5
        budgets = {}
        for theta in (0, 1, 2):
            margin = af**theta*X-an**theta*Xn/gain
            budgets[theta] = 'no C works' if margin <= 0 else binary_size(cost/margin)
        # This bound holds for any output word, using only the input binary guard.
        require(cost < 2**(3*r+1) and cost < 2*X, 'one-block input-size charge')
        print('First block', r, 'odd count', ow.count('1'), 'G', binary_size(gain),
              'A/(x+5)', binary_size(cost/X), 'minimal C by theta', budgets)


def rising_edge(strict=False):
    queue = deque([((), -3, F(-1, 27))])
    edges = 0
    alphabet = (6, 7, 8, 12, 20, 32)
    while queue:
        path, delta, q = queue.popleft()
        if len(path) == 4:
            continue
        for r in alphabet:
            dn, qn, word = reset(delta, q, r)
            edges += 1
            if (dn > delta) if strict else (dn >= delta):
                fullpath = path+(r,)
                print('Slope edge (strict='+str(strict)+')', fullpath, 'delta', delta, dn,
                      'q', q, 'q_next', qn, 'output', word, 'edges tested', edges)
                # Same fixed original, through the entire path; no local substitute.
                head = P+w(8)*2+w(16)+w(32)
                n = original(head+''.join(w(j) for j in fullpath)+I*6)
                m = F(129*n-239, 256)
                require(m.denominator == 1 and price(int(m)) < price(n), 'original F bank')
                offset = len(head)+sum(3*j+1 for j in path)
                x = trace(n, offset)[0][-1]
                y = trace(int(m), offset)[0][-1]
                a = F(43, 256)*F(3)**delta
                an = F(43, 256)*F(3)**dn
                require(y == a*(x+5)+q, 'reached original state')
                xv, _, _, iw = trace(x, 3*r+1)
                yv, gains, costs, ow = trace(y, 3*r+1)
                require(iw == w(r) and ow == word, 'reached edge words')
                require(yv[-1] == an*(xv[-1]+5)+qn, 'reached endpoint')
                R, Rn = (q+1)/a, (qn+1)/an
                H = F(3**(2*r), 1 << (3*r+1))
                require(Rn == H*(R+costs[-1]/a)-F(5, 2), 'intercept-normalized charge identity')
                margin = a*a*(x+5)-an*an*(xv[-1]+5)/gains[-1]
                require(margin < 0 and costs[-1] > 0, 'quadratic-slope Bellman failure')
                print('Same-source witness bits', n.bit_length(), 'full input D', full_depth(n),
                      'quadratic-slope margin negative; no constant C can repair it')
                return
            queue.append((path+(r,), dn, qn))
    print('No rising edge within', edges, 'exact edges; no global monotonicity conclusion.')


def local_cycle_scope():
    # All these input cuts begin W6 I^6.  They are genuine positive pairs,
    # but not asserted reachable from F or to be global J minima.
    modulus = 1 << 19
    u = (-5*pow(3**12, -1, modulus)) % modulus
    q = 1-43*(1 << 10)*u
    for h in (0, 1 << 17):
        require(pow(3, h, modulus) == 1, 'fixed ternary phase')
        x = (1 << 18)*u*3**h-5
        a = F(43, 256*3**h)
        y = a*(x+5)+q
        require(y == 1 and price(1) < price(x), 'paid positive cyclic companion')
        xv, _, _, word = trace(x, 37)
        require(word == w(6)+I*6, 'complete local binary guard')
        require(all(price(z) >= price(x) for z in xv), 'finite forward floor')
        # The first source-even deposit is 2/3.  With theta=2 the budget
        # tends to zero on this family even though the same q is retained.
        budget = a*a*(x+5)
        if h:
            require(budget < F(2, 3), 'quadratic-slope size budget misses even first deposit')
        print('Local cycle family h', h, 'input bits', x.bit_length(), 'fixed q', q,
              'budget below first even deposit', budget < F(2, 3))


def positive_intercept_scope():
    x = original(w(6)+I*6)
    a = F(43, 256*3**256)
    q = 1-a*(x+5)
    R = (q+1)/a
    require(0 < q < 1 and q.denominator % 2 == 1, 'positive odd-denominator reference')
    require(a*(x+5)+q == 1 and price(1) < price(x), 'same paid local source')
    xv, _, _, iw = trace(x, 19)
    yv, gains, costs, ow = trace(1, 19)
    an = a*F(3)**(ow.count('1')-12)
    qn = yv[-1]-an*(xv[-1]+5)
    Rn = (qn+1)/an
    H = F(3**12, 1 << 19)
    require(iw == w(6), 'full local input word')
    require(Rn == H*(R+costs[-1]/a)-F(5, 2) and Rn > R, 'R increases even for cyclic output')
    budget = a*(x+5)/R
    require(budget < F(2, 3), 'reciprocal-R budget misses first even deposit')
    print('Positive-q local state: input bits', x.bit_length(), 'D(input)', full_depth(x),
          'q in (0,1), R increases, C=1 reciprocal-R budget below 2/3;',
          'increasing h gives the same failure for every fixed C.')


def main():
    first_block_ratios()
    rising_edge()
    rising_edge(strict=True)
    local_cycle_scope()
    positive_intercept_scope()
    print('PASS: budget tests have the stated finite/local scope.')
