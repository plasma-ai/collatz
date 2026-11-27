"""Exact finite checks for negative-center bridges and capped optimality.

Standalone: no library files, search cache, or private input is required.
The infinite statements have algebraic proofs in L1553 and L1554; this module checks
their identities, finite obstructions, ordinary realizers, and map controls.
Checks remain active with Python -O.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


checks = 0


def need(condition, reason):
    global checks
    checks += 1
    if not condition:
        raise RuntimeError(reason)


def data(word, multiplier=3, offset=1):
    p = 0
    c = 0
    for t, bit in enumerate(word):
        if bit == '1':
            p += 1
            c = multiplier*c + offset*2**t
    return len(word), p, c


def clock(word):
    return F(3**word.count('1'), 2**len(word))


def formal(x, word, multiplier=3, offset=1):
    x = F(x)
    for bit in word:
        x = (multiplier*x+offset)/2 if bit == '1' else x/2
    return x


def literal(x, word, multiplier=3, offset=1):
    need(isinstance(x, int) and x > 0, 'source is not a positive integer')
    for bit in word:
        need(x % 2 == int(bit), 'wrong literal parity')
        x = (multiplier*x+offset)//2 if bit == '1' else x//2
        need(x > 0, 'nonpositive intermediate value')
    return x


def least_source(word, multiplier=3, offset=1):
    t, p, c = data(word, multiplier, offset)
    modulus = 2**t
    n = -c*pow(multiplier**p, -1, modulus) % modulus
    return n if n else modulus


def noncontracting(word):
    p = 0
    for t, bit in enumerate(word, 1):
        p += int(bit)
        if 3**p < 2**t:
            return False
    return True


def budget(y, word):
    z = y
    k = F(1)
    payment = F(0)
    for bit in word[::-1]:
        if bit == '1':
            need((2*z-1) % 3 == 0, 'missing ternary guard')
            z = (2*z-1)//3
            k *= F(3, 2)
        else:
            z *= 2
            k /= 2
            payment += k
        need(z > 0, 'nonpositive inverse source')
        need(k*(z+1) == y+1-payment, 'unpaid inverse-even cost')
    return z, k


@lru_cache(None)
def from_minus_one(a, h):
    """Exact decision at the reduced denominator 2**h, no search horizon."""
    if a < -1 or a > 3**(h-1)-2**h:
        return False
    if h == 1:
        return a == -1
    if from_minus_one(a, h-1):
        return True
    numerator = a-2**(h-1)
    return numerator % 3 == 0 and from_minus_one(numerator//3, h-1)


def valuation3(x):
    x = F(x)
    need(x != 0 and x.denominator % 3 != 0, 'valuation input')
    a = abs(x.numerator)
    v = 0
    while a % 3 == 0:
        a //= 3
        v += 1
    return v


def verify_capped_period():
    visits = 0
    for r in range(1, 5):
        for phase, center in enumerate((5, 7, 10)):
            w = '110'*r+'1'*phase
            cap = w.count('1')
            for q in (1, 2, 3):
                n = 2**len(w)*q-5
                y = 3**cap*q-center
                need(literal(n, w) == y, 'periodic cylinder')
                need(noncontracting(w), 'periodic prefix clock')
                stack = [(y, center, 0, 0)]
                while stack:
                    z, m, p, e = stack.pop()
                    visits += 1
                    need(m >= 5, 'negative control entered 1..4')
                    need(p <= 2*e+phase, 'shifted-potential bound')
                    need(F(3**p, 2**(p+e)) <= clock(w), 'capped clock bound')
                    if p+e == 12:
                        continue
                    stack.append((2*z, 2*m, p, e+1))
                    if p < cap:
                        need(((2*z-1) % 3 == 0) == ((2*m+1) % 3 == 0),
                             'full ternary guard transfer')
                        if (2*z-1) % 3 == 0:
                            stack.append(((2*z-1)//3, (2*m+1)//3, p+1, e))
    return visits


def verify_original_family():
    R = '10'*3+'110'*2+'101'
    Q = '01011000100100'
    need(formal(-5, R) == formal(-1, Q) == F(3095, 16384), 'first bridge')
    families = 0
    for j in range(3, 25):
        w = '110'*j+R
        need(noncontracting(w) == (j >= 8), 'first bridge threshold')
        if j < 8:
            continue
        v = '1'*(2*j+3)+Q
        n0 = least_source(w)
        for u in (0, 1, 10**6):
            n = n0+2**len(w)*u
            need(3*(n+5) % 2**(j-2) == 0, 'first bridge integer')
            m = 3*(n+5)//2**(j-2)-1
            y = literal(n, w)
            need(0 < m < n and m % 3 == 2, 'first bridge unit rank')
            need(literal(m, v) == y, 'first bridge ordinary join')
            need(clock(v)/clock(w) == F(2**(j-2), 3), 'first bridge gain')
            need(budget(y, v) == (m, clock(v)), 'first bridge full budget')
            families += 1
    return families


def verify_adaptive_and_same_center():
    R0 = '000001'
    R = R0+'01'
    Q = '00111100'
    Q5 = '000111'
    need(formal(-5, R0) == F(17, 64), 'obstructed endpoint')
    need(formal(-5, R) == formal(-1, Q) == F(179, 256), 'adaptive bridge')
    need(formal(-5, Q5) == formal(-5, R0), 'same-center bridge')
    for j in range(65):
        need(noncontracting('110'*j+R0) == (j >= 30), 'five-zero threshold')
        need(noncontracting('110'*j+R) == (j >= 32), 'adaptive threshold')
    examples = []
    for j in (*range(32, 41), 64, 100):
        a = 37*pow(9**j, -1, 256) % 256
        w = '110'*j+R
        v = '1'*(2*j-3)+Q
        need(8**j*a-5 == least_source(w), 'adaptive least cylinder')
        need(noncontracting(v), 'adaptive donor prefix clocks')
        for u in (0, 1, 2, 10**6):
            n = 8**j*(a+256*u)-5
            m = 3*2**(2*j-3)*(a+256*u)-1
            y = literal(n, w)
            need(0 < m < n and m % 3 == 2, 'adaptive unit rank')
            need(literal(m, v) == y, 'adaptive ordinary join')
            need(clock(v)/clock(w) == F(2**(j+3), 3), 'adaptive gain')
            need(budget(y, w) == (n, clock(w)), 'adaptive original budget')
            need(budget(y, v) == (m, clock(v)), 'adaptive donor budget')
            if j == 32 and u == 0:
                examples.append({'type': 'adaptive', 'j': j, 'n': n, 'm': m,
                                 'y': y, 'relative_clock': str(clock(v)/clock(w))})
    for j in (*range(2, 41), 64, 100):
        w = '110'*j+R0
        v = ('110'*(j-1)+Q5)[1:]
        n0 = least_source(w)
        for u in (0, 1, 10**6):
            n = n0+2**len(w)*u
            need(3*(n+5) % 16 == 0, 'same-center integer')
            m = 3*(n+5)//16-7
            y = literal(n, w)
            need(0 < m < n and m % 3 == 2, 'same-center unit rank')
            need(literal(m, v) == y, 'same-center ordinary join')
            need(clock(v)/clock(w) == F(16, 3), 'same-center gain')
            need(budget(y, v) == (m, clock(v)), 'same-center full budget')
            if j == 30 and u == 0:
                examples.append({'type': 'same_center', 'j': j, 'n': n, 'm': m,
                                 'y': y, 'relative_clock': str(clock(v)/clock(w))})
    return examples


def verify_obstructions():
    nums = sorted({int(64*formal(-1, '0'+''.join(t)))
                   for t in product('01', repeat=5)})
    need(nums == [-1, 1, 5, 11, 13, 19, 29, 31, 35, 47, 49, 65, 71, 89, 125, 179],
         'complete reduced-denominator census')
    need(not from_minus_one(17, 6), '17/64 exact obstruction')
    need(formal(-5, '10'*6+'1') == F(1631, 4096), 'separated target')
    need(not from_minus_one(1631, 12), 'separated exact obstruction')
    for P in range(4, 129):
        need(3**P > 2**(P+2)-1, 'all-zero exception')
        for k in range(1, P+1):
            need(3**P-2**(P+2)+2**k-3**(k-1)
                 >= 2*3**(P-1)-3*2**P > 0, 'last zero-block bound')
        z = -1+F(3**P, 2**(P+2))
        need(formal(z, '01') == formal(-1, '00'+'1'*P+'00'), 'all-ones adaptive repair')
        if P <= 14:
            need(not from_minus_one(z.numerator, P+2), 'all-ones exact finite decision')
    for P in range(4):
        need(3**P < 2**(P+2)-1, 'terminal stripping lower bound')
    # The congruence test is exact for every binary lift when p <= O.
    R = '000001'
    z = F(17, 64)
    cap = 0
    guards = 0
    for length in range(1, 9):
        for rest in product('01', repeat=length-1):
            Q = '0'+''.join(rest)
            delta = z-formal(-1, Q)
            need(delta != 0, 'fixed tail unexpectedly hits obstruction')
            cap = max(cap, valuation3(delta))
            for h in (0, 1, 4, 8):
                v = '1'*h+Q
                s, p, c = data(v)
                for j in (30, 31):
                    w = '110'*j+R
                    for u in (0, 1):
                        n = least_source(w)+u*2**len(w)
                        y = (3**w.count('1')*n+data(w)[2])//2**len(w)
                        m = F(2**s*y-c, 3**p)
                        need((m.denominator == 1) == (valuation3(delta) >= p),
                             'whole-cylinder fixed-tail guard')
                        guards += 1
    need(clock('110'*100+R) > F(3, 2)**cap, 'finite-menu asymptotic clock comparison')
    return {'numerators_at_64': nums, 'guard_comparisons': guards,
            'max_valuation_for_tails_at_most_8': cap}


def verify_controls():
    need(literal(5, '110', 3, -1) == 5, 'positive minus control cycle')
    need(literal(5, '110'*100, 3, -1) == 5, 'minus repeated control')
    for j in (8, 15, 32):
        w = '110'*j+'000001'
        v = ('110'*(j-1)+'000111')[1:]
        n = least_source(w, 3, -1)
        need(3*(n-5) % 16 == 0, 'minus unit rewrite integer')
        m = 3*(n-5)//16+7
        need(m % 3 == 1 and m > 0, 'minus unit rewrite source')
        need(literal(n, w, 3, -1) == literal(m, v, 3, -1), 'minus literal local join')
    need(formal(F(-7, 17), '110', 5) == F(-7, 17), 'five cycle center')
    need(formal(F(-1, 3), '1', 5) == F(-1, 3), 'five odd center')
    for length in range(7):
        for bits in product('01', repeat=length):
            w = ''.join(bits)
            a = formal(F(-7, 17), w, 5).denominator
            b = formal(F(-1, 3), w, 5).denominator
            need(a % 17 == 0 and b % 3 == 0 and a % 3 != 0 and b % 17 != 0,
                 'five persistent distinct odd denominators')


def minus_trace(n):
    seen = {}
    values = []
    while n not in seen:
        need(len(values) < 1000, 'finite negative-head classification unfinished')
        seen[n] = len(values)
        values.append(n)
        n = (3*n-1)//2 if n % 2 else n//2
    return seen[n], values[seen[n]:], values


def verify_eventual_capped_optimality():
    # An independent complete enumeration of all 4096 possible tails.
    heads = {}
    for bits in product('01', repeat=12):
        word = ''.join(bits)
        _, p, c = data(word)
        if (1631-c) % 3**p == 0:
            u = (1631-c)//3**p
            need(formal(u, word) == F(1631, 4096), 'integer-head identity')
            heads.setdefault(u, []).append(word)
    negative = [u for u in heads if u < 0]
    positive = [u for u in heads if u > 0]
    need((len(heads), len(negative), len(positive), 0 in heads) == (63, 33, 29, True),
         'complete integer-head census')
    need(max(abs(u) for u in heads) < 4096, 'head size bound')
    cycles = []
    classifications = []
    for u in sorted(negative):
        mu, cyc, orbit = minus_trace(-u)
        need(min(cyc) in (1, 5, 17), 'unexpected head eventual cycle')
        if mu == 0:
            cycles.append(-u)
        classifications.append({'M': -u, 'preperiod': mu, 'cycle': cyc, 'trace': orbit})
    need(sorted(cycles) == [5, 7, 10, 17, 41], 'on-cycle head census')
    expected = {-5: ['011010010001'], -7: ['010101010101'],
                -10: ['101001000101'],
                -17: ['010001010101', '010100000001'],
                -41: ['000100010101']}
    for u, words in expected.items():
        need(sorted(heads[u]) == words, 'complete on-cycle tails')
    for m in range(1, 17):
        _, cyc, _ = minus_trace(m)
        need(min(cyc) in (1, 5), 'cycle-seventeen small-ancestor exclusion')
    # K=8/(1-2**(-1/40))<480; exp(K/2)<3**240 follows from e<3.
    need(60**40 < 2*59**40, 'uniform reciprocal constant below 480')
    # Exact certificates for the distinct-prefix bound, unchanged for minus.
    need(5**40 < 2**55*3**24, 'exceptional parity count')
    need(3**24 < 2**39 and 3**40 < 2**79, 'compression constants')
    # Negative-cycle-17 growth is strictly slower per odd step.
    need(33**5 < 3**9*2**11, 'cycle-seventeen potential coefficient')
    need(F(135, 16) < 9 < F(3, 2)**6, 'cycle-seventeen entrance factor')
    need(3**108 < 2**172, 'cycle-seventeen bound at j=113')
    # All transient and nonnegative heads are dominated at j=4096.
    j0 = 4096
    need(3**(2*j0+7) > 3**252*2**(3*j0+13), 'transient bound at j=4096')
    # The cycle-five maxima attain relative 1/4,1,1/2, including arbitrary
    # inverse ancestors by the potential bound p<=2e+phase.
    for j in (15, 113, 4096):
        original = F(3**(2*j+7), 2**(3*j+13))
        caps = [(0, 2*j+2, F(9, 8)**(j+1), F(1, 4)),
                (1, 2*j+1, F(3, 2)*F(9, 8)**j, F(1)),
                (2, 2*j+2, F(9, 4)*F(9, 8)**j, F(1, 2))]
        for phase, cap, maximum, ratio in caps:
            for p in range(cap+1):
                e = max(0, (p-phase+1)//2)
                need(F(3**p, 2**(p+e)) <= maximum, 'all-count cycle-five maximum')
            tail = heads[-(5, 7, 10)[phase]][0]
            need(maximum*clock(tail)/original == ratio, 'cycle-five relative maximum')
    # A large literal positive unit realizer, not a decimal dump of its digits.
    w = '110'*j0+'10'*6+'1'
    n = least_source(w)
    if n % 3 == 0:
        n += 2**len(w)
    need(n % 3 != 0 and noncontracting(w), 'large ordinary unit control')
    y = literal(n, w)
    need(y > 0, 'large control endpoint')
    return {'distinct_integer_heads': len(heads), 'on_cycle_heads': sorted(cycles),
            'transient_negative_heads': 28, 'j_threshold': j0,
            'word_length_at_threshold': len(w), 'source_binary_length': n.bit_length(),
            'endpoint_binary_length': y.bit_length(), 'negative_classifications': classifications}
