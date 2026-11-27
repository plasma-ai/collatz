"""Exact first tests for asynchronous transport and uniform acquisition.

Finite original replay supplements the written all-clock deposit proof.
All integers are reconstructed from words; no divergent realization is claimed.
"""

from fractions import Fraction as F
from itertools import product

from tools import Checker

CHECKER = Checker(quiet=True)


class EvidenceFailure(Exception):
    """A named mathematical obligation failed."""


I = '110'
P = '11110110111011011110'
V = '1111101110'
C6 = F(1339332, 7153)


def require(value, message):
    if not CHECKER.check(message, bool(value)):
        raise EvidenceFailure(message)


def affine(w, p=3, sign=1):
    a, b = F(1), F(0)
    for bit in w:
        a, b = (p*a/2, (p*b+sign)/2) if bit == '1' else (a/2, b/2)
    return a, b


def cylinder(w):
    a, b = affine(w)
    mod = 1 << len(w)
    return (-int(b*mod)*pow(int(a*mod), -1, mod)) % mod


def step(x, p=3, sign=1):
    return (p*x+sign)//2 if x % 2 else x//2


def trace(x, length):
    values, gains, deposits, words = [x], [F(1)], [F(0)], ''
    for _ in range(length):
        bit = x % 2
        words += str(bit)
        deposits.append(deposits[-1]+(1/gains[-1] if bit == 0 else 0))
        gains.append(gains[-1]*F(3 if bit else 1, 2))
        x = step(x)
        values.append(x)
    return values, gains, deposits, words


def original(word):
    padded = word+'0'*(2*len(word))
    r, period = cylinder(padded), 1 << len(padded)
    return next(r+k*period for k in (1, 2, 3) if (r+k*period) % 3 == 0)


def depth(x):
    return ((x+1) & -(x+1)).bit_length()-1


def price(x):
    return ((x+1) >> depth(x))**9 << depth(x)


def full_depth(x):
    best, t = 0, 0
    while True:
        best = max(best, 3*depth(x)-2*t)
        if (x+1)**3 <= 1 << (2*t+best):
            return best
        x, t = step(x), t+1


def w(r):
    return I*r+'0'


def uniform_source():
    r = cylinder(P+I*6)
    period = 1 << 38
    K, C = 1379997, 696813
    require(r == 17831996532847 % period, 'least binary residue')
    m = F(K*r+C, 1 << 20)
    require(m.denominator == 1 and m > 0, 'uniform source integrality')
    m = int(m)
    av, bv = affine(V)
    ap, bp = affine(P)
    require(av*F(K, 1 << 20) == F(631, 1024)*ap, 'slope identity')
    require(av*F(C, 1 << 20)+bv == F(631, 1024)*(bp+5)-5, 'intercept identity')
    ratio = F(m+1, r+1)
    require(ratio < F(131607, 100000), 'stated ratio at actual least member')
    require(ratio**9/256 < F(463, 10000), 'strict 0.0463 price')
    classes = set()
    for j in range(81):
        n, source = r+j*period, m+j*(K << 18)
        xx, _, _, iw = trace(n, 38)
        yy, _, _, ow = trace(source, 10)
        require(iw == P+I*6 and ow == V, 'complete literal guards')
        require(yy[10] == F(631, 1024)*(xx[20]+5)-5, 'actual meeting')
        require(depth(n) == 4 and depth(source) == 5 and price(source) < price(n), 'payment')
        classes.add(n % 81)
    require(len(classes) == 81, 'all ternary classes')
    print('Uniform acquisition:', r, m, 'exact price ratio', ratio**9/256)


def payment_scope_counterexample():
    # u=11, v=110, g(x)+1=(x+1)/2-4.  The horizon condition is met.
    # On n=7 mod 8 the literal inverse source is m=n-4, of depth two.
    for n in (7, 15, 23):
        x = trace(n, 2)[0][-1]
        m = n-4
        y = F(x+1, 2)-5
        require(trace(n, 2)[3] == '11' and trace(m, 3)[3] == '110', 'literal counterexample words')
        require(trace(m, 3)[0][-1] == y and depth(m) == 2, 'inverse identity below horizon')
        print('Price-scope witness', n, m, 'depths', depth(n), depth(m), 'J pair', price(n), price(m))
    require(price(3) < price(7) and price(19) > price(23), 'least member does not decide price')
    require(depth(7) == depth(23) == 3, 'counterexample even at fixed input depth')


def elastic_case(label, head, source_a, source_c, cut_a, cut_b, prefix_len, expected_gamma, r):
    future = w(r)+w(6)
    n = original(head+future+I*6)
    m = source_a*n+source_c
    require(m.denominator == 1 and m > 0 and price(int(m)) < price(n), 'fixed originally paid source')
    m = int(m)
    xs, _, _, iw = trace(n, len(head))
    ys, _, _, _ = trace(m, len(head))
    require(iw == head, 'actual complete input head')
    x, y = xs[-1], ys[-1]
    require(y+1 == cut_a*(x+1)+cut_b, 'exact reached state')
    xv, px, dx, xw = trace(x, len(future))
    yv, py, dy, yw = trace(y, len(future))
    require(xw == future, 'whole two-block future')
    gamma = cut_b+dy[prefix_len]-cut_a*C6
    require(gamma == expected_gamma and gamma > 0, 'positive excess')
    require(max(dx) < C6, 'finite input deposit')
    checked = 0
    # All pairs of asynchronous clocks in the two-block window.
    for t, s in product(range(len(future)+1), range(prefix_len, len(future)+1)):
        a = cut_a*py[s]/px[t]
        b = yv[s]+1-a*(xv[t]+1)
        e = cut_b+dy[s]-cut_a*dx[t]
        require(b/py[s] == e and e >= gamma, 'asynchronous excess identity')
        require(b/a >= (gamma/cut_a)*px[t], 'all-clock ratio bound')
        require(a*px[t]/py[s] == cut_a, 'completed coefficient stays fixed')
        checked += 1
    print(label, 'r', r, 'original bits', n.bit_length(), 'D(n)', full_depth(n),
          'checked cut pairs', checked, 'output prefix', yw[:prefix_len], 'gamma', gamma)


def main():
    uniform_source()
    payment_scope_counterexample()
    head_f = P+w(8)*2+w(16)+w(32)
    cases = [('F', head_f, F(129, 256), F(-239, 256), F(43, 6912), F(569, 576), 2, F(10508, 21459))]
    head_h = I*6+'1110'+I*6+'11110'
    specs = [
        ('13', 13, 16, F(13, 144), F(49, 36), 14, F(1053687808, 64377)),
        ('631', 631, 1024, F(631, 6718464), F(3935863, 1679616), 8, F(213438976, 46930833)),
        ('835', 835, 1024, F(835, 6718464), F(3182659, 1679616), 8, F(312060928, 46930833)),
        ('15', 15, 16, F(5, 229582512), F(70399337, 57395628), 14, F(2327838949376, 102637731771)),
    ]
    for label, num, den, a, b, prefix_len, gamma in specs:
        cases.append((label, head_h, F(num, den), F(5*num, den)-5, a, b, prefix_len, gamma))
    for case in cases:
        for r in (6, 9, 16, 32):
            elastic_case(*case, r)
    for p, sign, seeds in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for seed in seeds:
            x, count = seed, 0
            while True:
                bit, z = x % 2, (p-2)*x+sign
                nxt = step(x, p, sign)
                require(2*((p-2)*nxt+sign) == p**bit*z+sign*(1-bit), 'native control recurrence')
                x, count = nxt, count+1
                if x == seed:
                    break
                require(count < 100, 'control closes')
            print('Native control:', p, sign, seed, 'period', count)
    print('PASS: exact finite tests; no infinite positive realization is inferred.')


if __name__ == '__main__':
    main()
