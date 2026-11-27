"""Exact literal sources and their actual opposite-pair matching."""

from fractions import Fraction as F
import gmpy2 as gp


def need(condition, label):
    if not condition:
        raise ArithmeticError(label)


def source(word):
    k = e = 0
    constant = gp.mpz(0)
    for a in word:
        need(isinstance(a, int) and a >= 0, 'nonnegative integer padding')
        constant = 3**(a+4)*constant + (gp.mpz(3**(a+4)+2**(a+1)) << e)
        k += a+4
        e += a+8
    return k, e, constant


def physical(word):
    need(len(word) % 2 == 1, 'odd nonempty return word')
    k, e, constant = source(word)
    delta = (gp.mpz(1) << e) - gp.mpz(3)**k
    need(delta > 0, 'positive closure determinant')
    common = gp.gcd(constant, delta)
    value, denominator = constant//common, delta//common
    values, exponents = [], []
    for block in range(2*len(word)):
        a = word[block % len(word)]
        exponents += [1]*a + ([3, 1, 2, 1] if block % 2 == 0 else [1, 2, 1, 5])
    for exponent in exponents:
        need(value > 0 and value % 2, 'positive odd numerator')
        values.append(value)
        numerator = 3*value+denominator
        need(numerator % (1 << exponent) == 0, 'literal division')
        value = numerator >> exponent
    need(value == values[0], 'full literal closure')
    need(len(exponents) == 2*k and sum(exponents) == 2*e, 'full physical counts')
    need((constant+delta) % 258 == 0, 'canonical offset normalization')
    need(gp.gcd(denominator, 6) == 1, 'odd denominator prime to three')
    return dict(w=list(word), k=k, e=e, c=constant, d=delta,
                G=(constant+delta)//258, es=exponents, nums=values, q=denominator)


def valuation(value, prime):
    need(value != 0, 'nonzero valuation input')
    result = 0
    while value % prime == 0:
        result += 1
        value //= prime
    return result


def domain(row):
    return (valuation(row['G'], 43) == valuation(row['d'], 43)-1
            and min(row['nums']) > 5*row['q']
            and len(set(row['nums'])) == len(row['nums']))


class Table:
    def __init__(self, row):
        self.row = row
        self.ns, self.q, self.es = row['nums'], row['q'], row['es']
        self.m, self.k = len(self.es), row['k']
        self.match = []
        for block, a in enumerate(row['w']):
            maps = [(F(2), F(1))]*(a+1) + [(F(8), F(1)), (F(4), F(-1)), (F(8), F(-3))]
            if block % 2:
                maps = [(1/u, -v/u) for u, v in maps]
            self.match += maps
        need(len(self.match) == self.k, 'matching length')
        self.match += [(1/u, -v/u) for u, v in self.match]
        for i, (u, v) in enumerate(self.match):
            need(F(int(self.ns[(i+self.k) % self.m]), int(self.q)) ==
                 u*F(int(self.ns[i]), int(self.q))+v, 'actual opposite matching')
        self.prefixes()

    def prefixes(self):
        self.cp, self.sp, self.pp = [gp.mpz(0)], [0], [gp.mpz(1)]
        for exponent in self.es*2:
            self.cp.append(3*self.cp[-1]+(gp.mpz(1) << self.sp[-1]))
            self.sp.append(self.sp[-1]+exponent)
            self.pp.append(3*self.pp[-1])

    def path(self, i, j):
        length = (j-i) % self.m
        need(length > 0, 'proper nonempty path')
        total = self.sp[i+length]-self.sp[i]
        power = self.pp[length]
        constant = (self.cp[i+length]-power*self.cp[i]) >> self.sp[i]
        return power, gp.mpz(1) << total, constant

    def content(self, i, j):
        power, two, constant = self.path(i, j)
        return int(gp.gcd(constant, two-power))

    def rotate(self, shift):
        for field in ('ns', 'es', 'match'):
            value = getattr(self, field)
            setattr(self, field, value[shift:]+value[:shift])
        self.prefixes()
        return self
