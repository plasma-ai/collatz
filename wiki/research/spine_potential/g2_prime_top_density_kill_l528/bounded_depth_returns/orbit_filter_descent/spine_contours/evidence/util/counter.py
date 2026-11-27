"""Exact finite corroboration of the bounded-counter argument and its controls."""

from fractions import Fraction as F
import random
from .common import T, require


def branch(A, C, e, q=3):
    # x+1=A(y+1)+C, with A=q^k a 2-adic unit.
    delta = (e + C.numerator) % 2
    if e == delta == 1:
        return A, q*C/2
    if e == delta == 0:
        return A, (C+1-A)/2
    if e == 1:
        return q*A, q*(C-A)/2
    return A/q, (C+1)/2


def reset_parameters(M, q=3):
    L = 0
    while 2**L < 4*(M+1):
        L += 1
    J = 0
    while F(q, 2)**J < 4*(M+1):
        J += 1
    eps = min(F(1, 4), F(M+1, q**J))
    # Uniform in every possible output word, even an illegal one.
    c_after_zeros = 1-eps-F(M+1, 2**L)
    c_after_ones = F(q, 2)**J*c_after_zeros - eps*(q**J-F(q, 2)**J)
    require(c_after_zeros >= F(1, 2), 'reset lower bound after zeros')
    require(c_after_ones > M, 'reset lower bound after ones')
    return L, J, eps, c_after_ones


def run_word(state, word, M, Amax, q=3):
    A, C = state
    for e in word:
        A, C = branch(A, C, int(e), q)
        if abs(C) > M or A > Amax:
            return None
    return A, C


def individual_killer(state, M, Amax, q=3):
    word = []
    A, C = state
    for _ in range(10000):
        if (A, C) == (1, 0) or abs(C) > M or A > Amax:
            return ''.join(word)
        e = 0 if C == 0 else 1
        word.append(str(e))
        previous = A
        A, C = branch(A, C, e, q)
        require(A >= previous, 'monotone slope in individual killer')
    raise RuntimeError('finite killer search cutoff reached')


def counter_test(M, q=3):
    L, J, eps, endpoint_bound = reset_parameters(M, q)
    W = '0'*L+'1'*J
    Amax = max(q, (q+2)*M)
    lo = 0
    while F(q)**(lo-1) > eps:
        lo -= 1
    hi = 0
    while q**(hi+1) <= Amax:
        hi += 1
    starts = []
    for k in range(lo, hi+1):
        den = q**max(0, -k)
        for c in range(-M*den, M*den+1):
            starts.append((F(q)**k, F(c, den)))
    survivors = {s for state in starts if (s := run_word(state, W, M, Amax, q)) is not None}
    survivors.discard((F(1), F(0)))
    after_reset = len(survivors)
    suffix = ''
    rounds = 0
    while survivors:
        state = min(survivors)
        word = individual_killer(state, M, Amax, q)
        require(bool(word), 'nonempty chosen killing word')
        survivors = {s for old in survivors if (s := run_word(old, word, M, Amax, q)) is not None}
        survivors.discard((F(1), F(0)))
        suffix += word
        rounds += 1
    for state in starts:
        end = run_word(state, W+suffix, M, Amax, q)
        require(end is None or end == (1, 0), 'whole finite killing word replay')
    return dict(M=M, q=q, reset=W, eps=str(eps), endpoint_bound=str(endpoint_bound),
                exponent_range=[lo, hi], starts=len(starts), reset_survivors=after_reset,
                rounds=rounds, killer=W+suffix, killer_length=len(W+suffix))


def elementary_checks():
    rng = random.Random(283)
    for _ in range(200):
        n = rng.randrange(3, 10**9)
        x, p, product, sigma = n, F(1), F(1), F(0)
        for t in range(90):
            e = x % 2
            if e:
                product *= 1+F(1, 3*x)
                sigma += F(1, 3*p)
            x = T(x)
            p *= F(3 if e else 1, 2)
            require(F(x)/p == n*product == n+sigma, 'height/product identity')
    for n in range(3, 1500, 2):
        x, y, A, C = T(n), (n-1)//2, F(3), F(0)
        for _ in range(80):
            require(x+1 == A*(y+1)+C, 'normalized half-source relation')
            e = x % 2
            require((e+C.numerator) % 2 == y % 2, 'output parity is forced')
            A, C = branch(A, C, e)
            x, y = T(x), T(y)
            require(x+1 == A*(y+1)+C, 'normalized branch update')
    for q, c in [(3, -1), (5, 1)]:
        for n in range(3, 150, 2):
            x, y, A = T(n, q, c), (n-1)//2, F(q)
            C = F((q-2)*x+c)-A*((q-2)*y+c)
            D = C/c
            for _ in range(40):
                require((q-2)*x+c == A*((q-2)*y+c)+c*D, 'native centered control')
                require((x % 2+D.numerator) % 2 == y % 2, 'native control parity')
                A, D = branch(A, D, x % 2, q)
                x, y = T(x, q, c), T(y, q, c)
    coeffs = [-1,0,-1,0,1,1,1,1,-1]
    polynomial = lambda x: sum(coef*x**i for i, coef in enumerate(coeffs))
    require(polynomial(F(243,128)) == F(804341908383071, 2**56), 'filter value')
    require(804341908383071 == 71*11328759273001, 'filter nonunit factor')
    require(polynomial(F(3125,128)) < 0, 'quinary filter sign control')
    # A signed positive cycle expands: R=0, not infinity.
    cycle = [5, 7, 10]
    require([T(x, 3, -1) for x in cycle] == [7, 10, 5], 'signed cycle')
    require(F(9, 8) > 1, 'signed cycle multiplier')
    # H2-shaped input alone cannot replace the killing-word hypothesis.
    # These are two distinct positive signed cycles, with an unbounded
    # negative counter and a bounded native centered residual.
    x,y,A,D = 5,1,F(1),F(-4)
    for t in range(90):
        require(x-1 == A*(y-1)-D, 'signed bounded-counter cycle identity')
        require(A == F(3)**(-(t//3)) and abs(D) <= 9,
                'signed counter goes to minus infinity within a bounded strip')
        require(x % 2 == [1,1,0][t % 3], 'shallow signed input tape')
        A,D = branch(A,D,x % 2)
        x,y = T(x,3,-1),T(y,3,-1)
        require(x != y, 'distinct signed cycles never merge')
    # Native quinary comparison has two distinct periodic densities.
    require([T(x, 5) for x in [13, 33, 83, 208, 104, 52, 26]] ==
            [33, 83, 208, 104, 52, 26, 13], 'quinary 7 cycle')
    require([T(x, 5) for x in [1, 3, 8, 4, 2]] == [3, 8, 4, 2, 1], 'quinary 5 cycle')
    # Bounded-depth expanding rational tape, with no 32/23 block.
    z = F(-19, 11)
    zz = z
    for e in [1, 1, 1, 0]:
        zz = (3*zz+1)/2 if e else zz/2
    require(zz == z, '1110 rational cycle')
    require(F(27, 16) > 1, '1110 formal multiplier')


def check_counters():
    expected = [(3,1,737,1,11), (3,2,1472,1,13),
                (3,4,8769,2,15), (5,2,132,1,9)]
    for q,M,count,survivors,length in expected:
        row = counter_test(M,q)
        require(row['starts'] == count, 'complete finite candidate count')
        require(row['reset_survivors'] == survivors, 'post-reset nonidentity count')
        require(row['killer_length'] == length, 'reconstructed killing word length')
    require(9**100 > 2**311, 'fixed-unit formal-tape height obstruction')
    require(T(T(T(T(5)))) == T(T(T(T(4)))) == 1,
            'finite parity surgery is an actual join')
