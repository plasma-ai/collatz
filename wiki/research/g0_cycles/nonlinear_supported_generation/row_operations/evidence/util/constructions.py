"""Accepted nonlinear recipes and complete finite closure checks."""
import json
import math
from fractions import Fraction

from arithmetic import ROOT, cycle_at, factor, lattice, require, smooth, step
from examples import parity_basis
from closure import closure


def degree_checks():
    cases = [(313, 47, 11, False), (137, 41, 1, True),
             (253, 17, 1, False), (253, 13, 1, True),
             (509, 5, 1, True), (5, 347, 23, False)]
    out = []
    for d, start, target, expected in cases:
        c = cycle_at(start, 3, d)
        t = cycle_at(target, 3, d)
        solve = lattice([3*(3*n+d) for n in c])
        certs = [solve(3*(3*n+d)) for n in t]
        accepted = all(f is not None for f in certs)
        require(accepted == expected, (d, start, target, certs))
        for f in certs:
            if f is not None:
                require(sum(f) == 1, (d, f))
        out.append({"d": d, "source": c, "target": t,
                    "degree_one": accepted, "coefficients": certs})
    return out


def native_constructor():
    d = 137
    c = cycle_at(41, 3, d)
    require(len(c) == 40 and min(c) == 41, c)
    require(sum(step(n, 3, d)[1] for n in c) == 72, 'offset 137 source clock')
    support = sorted({p for n in c for p in factor(n)})
    accepted = set(c)
    steps = [("quotient", 365, [173, 673, 337]),
             ("endpoint", 77, [365]),
             ("quotient", 169, [77, 337, 173]),
             ("quotient", 361, [41, 727, 119]),
             ("quotient", 1825, [727, 1273, 499]),
             ("quotient", 1, [169, 361, 1825]),
             ("endpoint", 35, [1]),
             ("endpoint", 121, [35]),
             ("endpoint", 125, [121])]
    rows = []
    for op, x, parents in steps:
        require(all(n in accepted for n in parents), (x, parents))
        correction = None
        if op == "quotient":
            n, m, k = parents
            require((3*n+d)*(3*m+d) == (3*k+d)*(3*x+d), x)
            correction = Fraction(n*m, k*x)
            rho = Fraction(3*n+d, 3*n)*Fraction(3*m+d, 3*m)/Fraction(3*k+d, 3*k)
            require(rho*correction == Fraction(3*x+d, 3*x), x)
            require(all(z % 2 and z % 3 for z in (correction.numerator, correction.denominator)), x)
            a = step(n, 3, d)[1]+step(m, 3, d)[1]-step(k, 3, d)[1]
            require(a == step(x, 3, d)[1], (x, a))
        else:
            require(step(parents[0], 3, d)[0] == x, (x, parents))
        y, a = step(x, 3, d)
        require(smooth(x, support) and smooth(y, support), (x, y))
        require(x % 3 and y % 3 and math.gcd(x, d) == 1, x)
        accepted.add(x)
        rows.append({"op": op, "input": x, "output": y, "a": a,
                     "parents": parents, "correction": str(correction) if correction else None,
                     "input_factorization": factor(x), "output_factorization": factor(y)})
    target = [1, 35, 121, 125]
    require(cycle_at(1, 3, d) == target, target)
    exponents = [step(x, 3, d)[1] for x in target]
    require(exponents == [2, 1, 2, 9], exponents)
    conductor = 2**sum(exponents)-3**len(target)
    carry = Fraction(target[0]*conductor, d)
    require(conductor == 16303 and carry == 119, (conductor, carry))
    contains = parity_basis([3*n*(3*n+d) for n in c])
    require(not contains(420) and not contains(3*121*500), "class escape")
    dual = [2, 5, 19, 31, 41, 61, 67, 73, 83, 97, 103, 107, 139,
            173, 337, 647, 727, 787, 877, 1627]
    charge = lambda n: sum(factor(n).get(p, 0) for p in dual) % 2
    require(all(charge(3*n*(3*n+d)) == 0 for n in c), "source character")
    require(charge(420) == charge(3*121*500) == 1, "target character")
    require(all(Fraction(n, d).denominator == d for n in target), "unit integrality")
    return {"d": d, "source": c, "source_clock": [40, sum(step(n, 3, d)[1] for n in c)],
            "support": support, "construction": rows, "target": target,
            "target_exponents": exponents, "conductor": conductor, "carry": int(carry),
            "quadratic_dual_primes": dual, "unit_normalized_integral": False}


def residue_characters():
    out = []
    for p, d, s, t, separated in [(313, 313, 47, 11, True),
                                  (23, 253, 17, 1, True),
                                  (23, 253, 13, 1, False)]:
        require(factor(p) == {p: 1} and d % p == 0, p)
        chi = lambda n: pow(n % p, (p-1)//2, p)
        require(chi(2) == chi(3) == 1, p)
        c, target = cycle_at(s, 3, d), cycle_at(t, 3, d)
        source_chi, target_chi = {chi(n) for n in c}, {chi(n) for n in target}
        require(len(source_chi) == len(target_chi) == 1, (p, c, target))
        require((source_chi != target_chi) == separated, (p, s, t))
        out.append({"p": p, "d": d, "source": c, "target": target,
                    "source_chi": sorted(source_chi), "target_chi": sorted(target_chi),
                    "separated": separated})
    return out


def mixed_constructor():
    d = 313
    source = cycle_at(47, 3, d)
    require(len(source) == 49 and sum(step(n, 3, d)[1] for n in source) == 92,
            'offset 313 source clock')
    require(len(source) == 49 and min(source) == 47, source)
    support = {p for n in source for p in factor(n)}
    accepted = set(source)
    steps = [("quotient", 43, [179, 433, 929]),
             ("endpoint", 221, [43]),
             ("endpoint", 61, [221]),
             ("quotient", 1525, [397, 433, 61]),
             ("quotient", 805, [433, 497, 251]),
             ("quotient", 22445, [1361, 7949, 419]),
             ("endpoint", 1057, [22445]),
             ("quotient", 6283, [805, 1057, 61]),
             ("endpoint", 9581, [6283]),
             ("product", 75625, [43, 67]),
             ("endpoint", 56797, [75625]),
             ("quotient", 173, [1525, 9581, 56797]),
             ("endpoint", 13, [173]),
             ("endpoint", 11, [13])]
    contains = parity_basis([3*n*(3*n+d) for n in source])
    rows = []
    for op, x, parents in steps:
        require(all(n in accepted for n in parents), (x, parents))
        correction = None
        if op == "quotient":
            n, m, k = parents
            require((3*n+d)*(3*m+d) == (3*k+d)*(3*x+d), x)
            correction = Fraction(n*m, k*x)
            rho = Fraction(3*n+d, 3*n)*Fraction(3*m+d, 3*m)/Fraction(3*k+d, 3*k)
            require(rho*correction == Fraction(3*x+d, 3*x), x)
            require(all(z % 2 and z % 3 for z in (correction.numerator, correction.denominator)), x)
        elif op == "product":
            n, m = parents
            require((3*n+d)*(3*m+d) == 3*x+d, x)
            correction = Fraction(3*n*m, x)
            rho = Fraction(3*n+d, 3*n)*Fraction(3*m+d, 3*m)
            require(rho*correction == Fraction(3*x+d, 3*x), x)
            require(factor(correction.numerator).get(3, 0)-factor(correction.denominator).get(3, 0) == 1, x)
            require(correction.numerator % 2 and correction.denominator % 2, x)
        else:
            require(step(parents[0], 3, d)[0] == x, (x, parents))
        y, a = step(x, 3, d)
        require(smooth(x, support) and smooth(y, support), (x, y))
        require(math.gcd(x, d) == 1 and x % 3 and y % 3, x)
        accepted.add(x)
        rows.append({"op": op, "input": x, "output": y, "a": a, "parents": parents,
                     "correction": str(correction) if correction else None,
                     "chi313": pow(x, 156, 313),
                     "original_quadratic_span": contains(3*x*(3*x+d))})
    target = [11, 173, 13]
    require(cycle_at(173, 3, d) == target and set(target) <= accepted, target)
    exponents = [step(x, 3, d)[1] for x in target]
    require(exponents == [1, 6, 5], exponents)
    require(pow(43, 156, 313) == pow(67, 156, 313) == 312, "product inputs")
    require(pow(75625, 156, 313) == 1, "product character escape")
    conductor = 2**sum(exponents)-3**len(target)
    carry = Fraction(target[0]*conductor, d)
    require(conductor == 4069 and carry == 143, (conductor, carry))
    return {"d": d, "source": source, "source_clock": [49, sum(step(n, 3, d)[1] for n in source)],
            "support": sorted(support), "construction": rows, "target": target,
            "target_exponents": exponents, "conductor": conductor, "carry": int(carry),
            "unit_normalized_integral": all(Fraction(n, d).denominator == 1 for n in target)}


def product_controls():
    out = []
    for q, d, start in [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13),
                        (5, 1, 17), (3, 47, 65), (3, 5, 347), (3, 7, 5)]:
        c = cycle_at(start, q, d)
        support = {p for n in c for p in factor(n)}
        eligible, paid = 0, []
        for i, n in enumerate(c):
            for m in c[i:]:
                top = (q*n+d)*(q*m+d)
                if (top-d) % q:
                    continue
                eligible += 1
                x = (top-d)//q
                if smooth(x, support):
                    paid.append(x)
        require(not paid, (q, d, start, paid))
        out.append({"q": q, "d": d, "source": c,
                    "eligible_products": eligible, "paid_products": paid})
    return out


def negative_product_controls():
    out = []
    expected = {1: [1], 5: [], 17: [833, 4961]}
    for start in (1, 5, 17):
        c = cycle_at(start, 3, -1)
        support = {p for n in c for p in factor(n)}
        hits = []
        for i, n in enumerate(c):
            for m in c[i:]:
                top = (1-3*n)*(1-3*m)
                require((top-1) % 3 == 0, (n, m))
                x = (top-1)//3
                if not smooth(x, support):
                    continue
                y, a = step(x, 3, 1)
                require(smooth(y, support), (x, y))
                z = step(y, 3, 1)[0]
                if start == 17:
                    require(not smooth(z, support), (x, y, z))
                hits.append({"negative_inputs": [-n, -m], "positive_input": x,
                             "output": y, "a": a, "following_state": z})
        require(sorted(h["positive_input"] for h in hits) == expected[start], (start, hits))
        out.append({"native_start": start, "hits": hits})
    return out


def finite_closure_checks():
    out = []
    for q, d, start, target, count in [
        (3, 137, 41, [1, 35, 121, 125], 237),
        (3, 313, 47, [11, 173, 13], 90),
        (3, 5, 347, [23, 37, 29], 17),
        (3, -1, 17, [5, 7], 7),
        (3, -1, 5, [1], 2),
        (5, 1, 13, [1, 3], 3),
        (5, 1, 17, [1, 3], 3),
        (3, 47, 65, [1], 4),
    ]:
        r = closure(q, d, start, target)
        require(r["status"] == "exact_fixed_point" and len(r["rows"]) == count, (d, start, r["status"]))
        pool = set(r["rows"])
        if d == 137:
            require(set(target) & pool == {1}, 'offset 137 accepted target slice')
        tops = [q*n+d for n in sorted(pool)]
        for i, top in enumerate(tops):
            for pp in tops[i:]:
                prod = top*pp
                for den in tops:
                    tt, rem = divmod(prod, den)
                    if rem or tt % 2 or (tt-d) % q:
                        continue
                    x = (tt-d)//q
                    if x > 0 and x % 2 and smooth(x, r["support"]):
                        require(x in pool, (q, d, start, x))
        out.append({"q": q, "d": d, "start": start, "count": count,
                    "target": target, "target_present": sorted(set(target)&pool)})
    # Positive 1 has only one binary operation, with result 1 again.
    require((3*1+1)**2//(3*1+1) == 4, "positive 1")
    return out


def cubic_trade_and_private_primes():
    left, right = [5, 29, 385], [7, 11, 725]
    require(math.prod(left) == math.prod(right) == 55825, (left, right))
    require(math.prod(3*n+1 for n in left) == math.prod(3*n+1 for n in right), "shifted product")
    require(step(725, 3, 1) == (17, 7), "trade row")
    require(step(7, 3, 1)[0] == step(29, 3, 1)[0] == 11, "distinct predecessors")
    path = [11]
    while path[-1] != 1:
        path.append(step(path[-1], 3, 1)[0])
    require(7 not in path and 29 not in path, path)
    private = []
    for q, d, s in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17),
                     (3, 47, 65), (3, 5, 347), (3, 137, 41), (3, 313, 47)]:
        c = cycle_at(s, q, d)
        primes = {p for n in c for p in factor(n)}
        witnesses = [(p, next(n for n in c if n % p == 0)) for p in sorted(primes)
                     if sum(n % p == 0 for n in c) == 1]
        require(witnesses, (q, d, s))
        private.append({"q": q, "d": d, "start": s, "private_prime": witnesses[0]})
    return {"trade_left": left, "trade_right": right, "path_after_11": path,
            "private_prime_witnesses": private}
