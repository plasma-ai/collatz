"""Literal source fixtures and an explicitly retained counting dependency."""

from fractions import Fraction as F
from pathlib import Path
import importlib
import importlib.util
import sys

from sympy import factorint


def require(ok, message='Exact obligation failed'):
    if not ok:
        raise ValueError(message)


def odd(x):
    require(isinstance(x, int) and x > 0, 'positive integer odd-part input')
    e = 0
    while x % 2 == 0:
        x //= 2
        e += 1
    return e, x


def rows_of(states, m, c):
    return [(n, *odd(m * n + c)) for n in states]


def ratio(n, m, c):
    require(c in (-1, 1), 'unit-offset ratio')
    lo, hi = sorted((m * n, m * n + c))
    require(hi - lo == 1 and lo > 0, 'positive literal unit pair')
    return F(hi, lo), lo


def eligible(t, m, c):
    require(c in (-1, 1), 'unit-offset eligibility')
    u = t if c == 1 else t + 1
    if u % m:
        return None
    n = u // m
    if n < 1 or n % 2 == 0 or n % m == 0:
        return None
    e, y = odd(m * n + c)
    return (n, e, y) if e > 0 else None


def valuation(v, p):
    v = F(v)
    a, b = v.numerator, v.denominator
    require(a > 0, 'positive valuation input')
    out = 0
    while a % p == 0:
        out += 1
        a //= p
    while b % p == 0:
        out -= 1
        b //= p
    return out


def support(rs):
    return sorted(
        set().union(
            *(
                set(factorint(F(r).numerator)) | set(factorint(F(r).denominator))
                for r in rs
            )
        )
    )


def evaluate(rs, h):
    require(len(rs) == len(h), 'weight length')
    out = F(1)
    for r, e in zip(rs, h):
        out *= r**e
    return out


def residue(r, p):
    r = F(r)
    require(r.denominator % p != 0, 'invertible denominator')
    return r.numerator * pow(r.denominator, -1, p) % p


CONTROLS = {
    'T1': (3, 1, [1]),
    'M5': (3, -1, [5, 7]),
    'M17': (3, -1, [17, 25, 37, 55, 41, 61, 91]),
    'F13': (5, 1, [13, 33, 83]),
    'F17': (5, 1, [17, 43, 27]),
    'F1': (5, 1, [1, 3]),
    'BAL65': (3, 1, [65, 7, 11, 17, 7, 11, 17, 13]),
}


def enumerate_support(S):
    """Use L7856 without changing its implementation or package namespace."""
    alias = 'retained_unit_support_count'
    if alias not in sys.modules:
        path = (
            Path(__file__).resolve().parents[3]
            / 'L7856_integer_neighbor_count/evidence/util'
        )
        spec = importlib.util.spec_from_file_location(
            alias, path / '__init__.py', submodule_search_locations=[str(path)]
        )
        require(spec is not None and spec.loader is not None, 'retained count module')
        module = importlib.util.module_from_spec(spec)
        sys.modules[alias] = module
        spec.loader.exec_module(module)
    return importlib.import_module(alias + '.pell_count').enumerate_support(S)
