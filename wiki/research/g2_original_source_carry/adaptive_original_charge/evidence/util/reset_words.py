"""An exact F reset that programs arbitrary finite source parity words.

The output source is always (129*n-239)/256 at the ORIGINAL n.  The
2-adic parameter is used only to choose a finite input word, never as an
infinite positive realization or as a replacement source.
"""

from fractions import Fraction as F
from .core import I, P, w, trace, affine, cylinder, price, require, depth
from .size_charge import rational_trace


def q_mod(k, precision):
    modulus = 1 << (precision+9)
    residue = (101-215*pow(3, -(7+128*k), modulus)) % modulus
    require(residue % 512 == 0, 'complete binary denominator cancellation')
    return residue//512


def select(target, precision):
    k = 0
    for j in range(precision):
        mod = 1 << (j+1)
        choices = [v for v in (k, k+(1 << j)) if q_mod(v, j+1) == target % mod]
        require(len(choices) == 1, 'unique next binary lift')
        k = choices[0]
    require(q_mod(k, precision) == target % (1 << precision), 'selected whole target residue')
    return k


def compose(left, right):
    a, b, length = left
    c, d, length2 = right
    return c*a, c*b+(d << length), length+length2


def literal(word):
    a, b = affine(word)
    length = len(word)
    return int(a*(1 << length)), int(b*(1 << length)), length


def repeat_i(r, extra_zero):
    a = 3**(2*r)
    return a, 5*(a-(1 << (3*r))), 3*r+int(extra_zero)


def apply(a, b, length, x):
    top = a*x+b
    require(top % (1 << length) == 0, 'whole literal affine output is integral')
    return top >> length


def positive_replay(L):
    k = select((1 << L)-1, L+1)
    r = 6+256*k
    s = max(6, (L+11)//3)
    head = P+w(8)*2+w(16)+w(32)
    whole = literal(head)
    whole = compose(whole, repeat_i(r, True))
    whole = compose(whole, repeat_i(s, True))
    whole = compose(whole, repeat_i(6, False))
    A, B, length = whole
    modulus = 1 << (3*length)
    n0 = (-B*pow(A, -1, modulus)) % modulus
    n = next(n0+j*modulus for j in (1, 2, 3) if (n0+j*modulus) % 3 == 0)
    m = F(129*n-239, 256)
    require(m.denominator == 1 and price(int(m)) < price(n), 'positive originally paid source')
    m = int(m)
    xvals, input_gains, _, xword = trace(n, len(head))
    yvals, _, _, _ = trace(m, len(head))
    x, y = xvals[-1], yvals[-1]
    require(xword == head and all(price(z) >= price(n) for z in xvals), 'complete head and finite J-floor')
    guarded_head = head+I*6
    for t, gain in enumerate(input_gains):
        d = len(guarded_head[t:])-len(guarded_head[t:].lstrip('1'))
        require(gain**9*F(2)**(8*(4-d)) >= 1, 'uniform homogeneous proof of the head J-floor')
    require(y == F(43, 6912)*(x+5)-F(1, 27), 'original F comparison')
    # The long input block is checked by its exact full parity cylinder.
    require((x+5) % (1 << (3*r)) == 0, 'all r input I blocks')
    xp = apply(*repeat_i(r, False), x)
    require(xp % 2 == 0, 'final extra input even')
    xn = xp//2
    require(xn >= x >= n, 'long block boundary stays above original value')
    # Source: six literal steps, then an actual (10)^N cylinder, then nine
    # literal steps.  This avoids iterating a long finite word.
    six, _, _, first = trace(y, 6)
    require(first == '100101', 'complete source preperiod')
    repeats = (3*r-14)//2
    z = six[-1]
    require((z-1) % (1 << (2*repeats)) == 0, 'entire long actual alternating cylinder')
    z = (3**repeats*((z-1) >> (2*repeats)))+1
    tail, _, _, last = trace(z, 9)
    require(last == '010101000', 'complete final nine source guards')
    yn = tail[-1]
    h = 7+128*k
    a = F(43, 256*3**h)
    q = F(101*3**h-215, 512*3**h)
    require(yn == a*(xn+5)+q, 'both exact propagated affine coordinates')
    require((xn+5) % (1 << (3*s)) == 0, 'next input guard')
    require(depth(yn) == L, 'prescribed full source odd depth')
    require(tail[-3] == 4*yn, 'last first-passage cut is two source even steps before the spike')
    # Independently read the finite pattern at r=6: appending each further
    # six clocks of the alternating middle lowers the defect by one.  The
    # final minimum of the complete first block is attained two clocks early.
    ref, output = rational_trace(F(-1, 27), 10)
    _, nine = rational_trace(ref-215*F(3)**-10, 9)
    delta = low = 0
    record = 0
    for t, (ib, ob) in enumerate(zip(w(6), output+nine)):
        delta += int(ob)-int(ib)
        if delta < low:
            low, record = delta, t+1
    require(record == 17, 'last micro-record is two clocks before the boundary')
    # Full input D=12: every odd run in the specified head/future has length
    # <=4, then there are 2*length even steps, and this exact endpoint bound
    # pays its WHOLE subsequent future using 27<32.
    endpoint = apply(A, B, 3*length, n)
    require((endpoint+1)**3 <= 1 << (6*length+12), 'complete-future depth cutoff after zero padding')
    require(depth(n) == 4, 'full original D equals 12')
    print('Positive original spike:', 'L', L, 'k', k, 'r', r, 's', s,
          'original bits', n.bit_length(), 'D(input)=12, fixed source record D >=', 3*L-4)


def main():
    # Exhaust the claimed bijection at low precision, not just one target.
    for precision in range(1, 10):
        require(len({q_mod(k, precision) for k in range(1 << precision)}) == 1 << precision, 'all residue targets covered')
    for L in (2, 4, 6, 8, 12, 24, 40):
        k = select((1 << L)-1, L+1)
        print('Exact-depth parameter:', 'L', L, 'k', k, 'r', 6+256*k)
    # A whole arbitrary requested word, including alternating and long odd patterns,
    # is only a finite source word; it cannot certify convergence/divergence.
    for word in ('0'*12, '1'*12, '10'*6, '110001011011', '111110101000'):
        k = select(cylinder(word), len(word))
        q = F(101*3**(7+128*k)-215, 512*3**(7+128*k))
        _, got = rational_trace(q, len(word))
        require(got == word, 'arbitrary selected finite source word')
        print('Finite word programmed', word, 'k', k)
    for L in (2, 4, 6):
        positive_replay(L)
    print('PASS: exact reset isometry and same-original positive finite spikes; no infinite positive realization asserted.')


if __name__ == '__main__':
    main()
