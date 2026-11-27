"""Exact positive paths and subtotal accounting; no cached result is a premise."""

from __future__ import annotations

import json
import math
from functools import reduce
from pathlib import Path

import gmpy2
from gmpy2 import mpq, mpz


def require(checker, name, condition):
    """Record an optimization-immune check, stopping unsafe dependent work."""
    if not checker.check(name, bool(condition)):
        raise ValueError(name)


def outside(value, prime=3):
    value = mpz(value)
    if value <= 0:
        raise ValueError("outside part requires a positive integer")
    return gmpy2.remove(value >> gmpy2.bit_scan1(value), prime)[0]


def valuation(value, prime):
    value = abs(mpz(value))
    if not value:
        raise ValueError("valuation of zero")
    if prime == 2:
        return int(gmpy2.bit_scan1(value))
    return int(gmpy2.remove(value, prime)[1])


def log2(value):
    """Diagnostic log only; exact comparisons below use integers or mpq."""
    value = mpz(value)
    bits = value.bit_length()
    shift = max(0, bits - 64)
    return math.log2(int(value >> shift)) + shift


def product(values):
    return reduce(lambda a, b: a * b, values, mpz(1))


class IntegerPath:
    def __init__(self, checker, source, sequence, name="path"):
        self.name = name
        self.M = mpz(source)
        self.seq = [(int(d), int(k), mpz(c)) for d, k, c in sequence]
        self.n = len(self.seq)
        require(checker, f"{name}: source", self.M > 0 and gmpy2.gcd(self.M, 6) == 1)
        self.m, self.B, self.E = [self.M], [0], [0]
        for i, (d, k, c) in enumerate(self.seq):
            require(checker, f"{name}: clocks/toll {i}",
                    d >= 2 and k >= 2 and c > 0 and gmpy2.gcd(c, 6) == 1)
            q, r = divmod(mpz(3)**d * self.m[-1] + c, mpz(1) << k)
            require(checker, f"{name}: integer edge {i}",
                    r == 0 and q > 0 and gmpy2.gcd(q, 6) == 1)
            self.m.append(q)
            self.B.append(self.B[-1] + k)
            self.E.append(self.E[-1] + d)
        self.N = self.B[-1]
        self.Etot = self.E[-1]
        self.X = self.m[-1] << self.N
        self.logX = log2(self.X)
        self.Lambda = self.N - log2(self.M) - sum(log2(c) for _, _, c in self.seq)

    def leaves(self, checker):
        xs = [mpz(3)**self.Etot * self.M]
        xs.extend((mpz(3)**(self.Etot - self.E[i + 1]) * c) << self.B[i]
                  for i, (_, _, c) in enumerate(self.seq))
        require(checker, f"{self.name}: positive affine sum", sum(xs) == self.X)
        return xs

    def floor_failures(self):
        return [i for i, (_, k, c) in enumerate(self.seq)
                if c**1000 > mpz(1) << (951 * k)]

    def check_envelope(self, checker, c):
        require(checker, f"{self.name}: integer envelope parameter", c >= 0)
        for j, bank in enumerate(self.m):
            require(checker, f"{self.name}: envelope {j}",
                    (bank << self.B[j]) <= (self.M << c) * mpz(3)**self.B[j])

    def least_integer_envelope(self):
        return max(int(((bank << self.B[j]) - 1) //
                       (self.M * mpz(3)**self.B[j])).bit_length()
                   for j, bank in enumerate(self.m))

    def block_toll(self, start, end):
        return (self.m[end] << (self.B[end] - self.B[start])) - \
            mpz(3)**(self.E[end] - self.E[start]) * self.m[start]


def load_path(checker, filename, count=None):
    raw = json.loads(Path(filename).read_text())
    seq = [(r["D"], r["K"], r["C"]) for r in raw["sequence"]]
    if count is not None:
        seq = seq[:count]
    path = IntegerPath(checker, raw["source"], seq, Path(filename).stem)
    require(checker, f"{path.name}: all pointwise floors", not path.floor_failures())
    path.check_envelope(checker, int(raw["envelope_constant"]))
    return path


def subtotal_node(checker, children, prime=3):
    """Return complete gcd-normalized data for disjoint leaf subtotals."""
    require(checker, "subtotal has at least two positive children",
            len(children) >= 2 and all(x > 0 for x in children))
    total = sum(children, mpz(0))
    g = gmpy2.gcd(*children)
    d = outside(g, prime)
    outs = [outside(x, prime) for x in children]
    height = total // g
    smooth = height // outside(height, prime)
    require(checker, "normalized subtotal has only binary excess",
            smooth & (smooth - 1) == 0)
    numerator = smooth * d**len(children)
    denominator = product(outs)
    psi = log2(numerator) - log2(denominator)
    return dict(total=total, outside=outside(total, prime), gcd=d,
                height=height, smooth=smooth, numerator=numerator,
                denominator=denominator, arity=len(children),
                psi=psi, surplus=psi - .01 * log2(height))


def gain_ratio(node):
    """2^(100 times the nonnegative selective gain), exactly."""
    return max(mpq(1), mpq(node["numerator"]**100,
                          node["denominator"]**100 * node["height"]))


def replay_tree(checker, path, nodes):
    """Exact multiplicative forms of both complete tree identities."""
    proper = product(row["outside"] for row in nodes[:-1])
    gcds = product(row["gcd"] for row in nodes)
    psi_product = product(mpq(row["numerator"], row["denominator"]) for row in nodes)
    joining = mpq(proper, product(row["gcd"]**row["arity"] for row in nodes))
    require(checker, f"{path.name}: complete Lambda identity",
            psi_product * joining == mpq(mpz(1) << path.N,
                                        path.M * product(c for _, _, c in path.seq)))
    require(checker, f"{path.name}: complete height identity",
            product(row["height"] for row in nodes) * gcds == path.X * proper)
    require(checker, f"{path.name}: binary excess",
            product(row["smooth"] for row in nodes) == mpz(1) << path.N)
