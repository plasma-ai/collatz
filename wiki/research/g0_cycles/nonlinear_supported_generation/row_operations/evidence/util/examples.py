"""Exact ordinary paths, native group and partial-factor witnesses."""
import itertools
import json
import math
import random
from fractions import Fraction

from arithmetic import ROOT, cycle_at, divisors_test, factor, lattice, quotient_test, require, step


def parity_basis(values):
    primes = sorted({p for x in values for p in factor(x)})
    basis = {}

    def mask(x):
        f = factor(x)
        if any(p not in primes for p in f):
            return None
        return sum((f.get(p, 0) % 2) << i for i, p in enumerate(primes))

    def reduce(v):
        while v:
            j = v.bit_length()-1
            if j not in basis:
                break
            v ^= basis[j]
        return v

    for x in values:
        v = reduce(mask(x))
        if v:
            basis[v.bit_length()-1] = v

    def contains(x):
        v = mask(x)
        return v is not None and reduce(v) == 0

    return contains


def elementary():
    random.seed(9104)
    nchecks = 0
    for q, d in [(3, 1), (3, -1), (5, 1), (3, 47), (3, 313)]:
        for _ in range(1000):
            n, m, k = [2*random.randrange(1, 10000)+1 for _ in range(3)]
            lhs = (q*n*m+d*k)*(q*k+d)-k*(q*n+d)*(q*m+d)
            require(lhs == q*d*(n-k)*(m-k), (q, d, n, m, k))
            nchecks += 1
    # Complete low-exponent M17 classification in a test box; the report
    # supplies the unbounded proof from the private-prime inequalities.
    c = cycle_at(17, 3, -1)
    tops = [3*x-1 for x in c]
    a = [step(x, 3, -1)[1] for x in c]
    solutions = set()
    for f0 in range(-10, 2):
        for rest in itertools.product(range(3), repeat=6):
            f = (f0,)+rest
            if sum(x*y for x, y in zip(f, a)) != 1 or 2*f0+f[2] < 0:
                continue
            t = Fraction(1)
            for top, e in zip(tops, f):
                t *= Fraction(top)**e
            require(t.denominator == 1 and t.numerator % 2 == 0, (f, t))
            solutions.add(int(t))
    require(solutions == {50, 74, 110, 122, 182, 242}, solutions)
    for start in (1, 5, 17):
        for n in cycle_at(start, 3, -1):
            top = -3*n+1
            a = (abs(top) & -abs(top)).bit_length()-1
            require(top//2**a == -step(n, 3, -1)[0], (n, top))
    return {"synchronization_identity_checks": nchecks,
            "M17_exponent_one_tops": sorted(solutions),
            "M17_only_extra_input": (242+1)//3}


def ordinary_paths():
    out = []
    for start in [7, 31, 65, 2375, 41, 2639]:
        path = [start]
        while path[-1] not in (1, 5) and len(path) < 1000:
            path.append(step(path[-1], 3, 1)[0])
        require(path[-1] in (1, 5), start)
        c = path[:-1]
        result = quotient_test(c, 3, 1, support_states=path)
        contains = parity_basis([3*x*(3*x+1) for x in c])
        escapes = []
        for row in result["rows"]:
            x = row["x"]
            i, j, k = row["indices"]
            Pi, Pj, Pk = (3*c[h]+1 for h in (i, j, k))
            require(Pi*Pj == (3*x+1)*Pk, (start, row))
            succ, exponent = step(x, 3, 1)
            ai, aj, ak = (step(c[h], 3, 1)[1] for h in (i, j, k))
            require(exponent == ai+aj-ak and x % 3 != 0, (start, row))
            correction = Fraction(c[i]*c[j], c[k]*x)
            source_ratio = Fraction(Pi, 3*c[i])*Fraction(Pj, 3*c[j])/Fraction(Pk, 3*c[k])
            require(source_ratio*correction == Fraction(3*x+1, 3*x), row)
            if not contains(3*x*(3*x+1)):
                escapes.append({"input": x, "output": succ, "a": exponent,
                                "source_rows": [c[h] for h in (i, j, k)],
                                "correction": str(correction)})
        out.append({"start": start, "source_path": path,
                    "quotient": result, "quadratic_escapes": escapes})
        if start == 2639:
            require(all(n in c for n in (593, 23, 233)), 'ordinary quotient donors')
            require((3*593+1)*(3*23+1) == (3*233+1)*(3*59+1),
                    'ordinary quotient top identity')
            require(Fraction(593*23, 233*59) == Fraction(13639, 13747),
                    'ordinary quotient ratio correction')
            require(any(r['input'] == 59 and r['output'] == 89 and r['a'] == 1
                        for r in escapes), 'ordinary supported quadratic-span escape')
    return out


def closed_witness():
    c = cycle_at(47, 3, 313)
    t = cycle_at(11, 3, 313)
    require(len(c) == 49 and t == [11, 173, 13], (c, t))
    require(all(math.gcd(x, 313) == 1 for x in c+t), "primitive")
    S = {p for x in c for p in factor(x)}
    require(all(set(factor(x)) <= S for x in t), "unpaid")
    P = [3*x+313 for x in c]
    solve = lattice(P)
    certificates = []
    for x in t:
        f = solve(3*x+313)
        require(f is not None, x)
        b = sum(step(n, 3, 313)[1]*e for n, e in zip(c, f))
        require(b == step(x, 3, 313)[1], (x, b))
        certificates.append({"input": x, "output": step(x, 3, 313)[0],
                             "a": b, "degree": sum(f),
                             "f_sparse": [[c[i], e] for i, e in enumerate(f) if e]})
    A = sum(step(x, 3, 313)[1] for x in c)
    At = sum(step(x, 3, 313)[1] for x in t)
    D = 2**At-3**len(t)
    carry = Fraction(t[0]*D, 313)
    require(D == 4069 and carry == 143, (D, carry))
    private = {p: sum(x % p == 0 for x in c) for x in c for p in factor(x)}
    unexposed = [x for x in c if not any(private[p] == 1 for p in factor(x))]
    return {"source": c, "target": t, "source_clock": [len(c), A],
            "target_clock": [len(t), At], "D": D, "carry": int(carry),
            "certificates": certificates, "unexposed_states": unexposed,
            "source_divisor_graph": divisors_test(c, 3, 313)}


def star_targets():
    out = []
    for d, s, t, count in [(121, 5, 203, 32), (181, 11, 125, 6), (331, 13, 4043, 27)]:
        src, tgt = cycle_at(s, 3, d), cycle_at(t, 3, d)
        S = {p for x in src for p in factor(x)}
        new = sorted({p for x in tgt for p in factor(x)}-S)
        require(len(new) == count, (d, new))
        out.append({"d": d, "source": src, "target": tgt, "unpaid": new})
    return out


def partial_factor_witness():
    source = cycle_at(347, 3, 5)
    target = [23, 37, 29]
    donors = [541, 1777, 1777]
    divisors = [22, 46, 58]
    for x, n, h in zip(target, donors, divisors):
        require(n in source and 3*n+5 == h*(3*x+5), (n, h, x))
    for i, x in enumerate(target):
        require(step(x, 3, 5)[0] == target[(i+1) % 3], x)
    graph = divisors_test(source, 3, 5)
    require(target in graph["proper_lower"], graph)
    require(min(source) > min(target) > 5, (source, target))
    require(all(factor(n).get(23, 0) == factor(n).get(29, 0) for n in source),
            'offset5 whole-state group cannot separate23 and29')
    return {"source": source, "target": target, "donors": donors,
            "divisors": divisors, "D": 5, "carry": 23,
            "divisor_graph": graph}


def larger_supported_control():
    source = cycle_at(55, 3, 2039)
    target = [5, 1027]
    require(len(source) == 145 and min(source) == 55, source)
    require(sum(step(n, 3, 2039)[1] for n in source) == 288, source)
    support = {p for n in source for p in factor(n)}
    require(cycle_at(5, 3, 2039) == target, target)
    require(all(set(factor(n)) <= support for n in target), target)
    require(sum(step(n, 3, 2039)[1] for n in target) == 11, target)
    require(2**11-3**2 == 2039, 'native target conductor')
    return {'d': 2039, 'source': source, 'target': target,
            'source_clock': [145, 288], 'target_clock': [2, 11],
            'effective_conductor': 1}
