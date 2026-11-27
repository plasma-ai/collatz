"""Exact native-prefix tests for prime-content transport and joint phase selection."""

import importlib.util
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("free_pair", HERE / "pairs.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def need(value, message):
    if not value:
        raise ArithmeticError(message)


def val(a, p):
    if not a:
        raise ArithmeticError("valuation of zero")
    a = abs(a)
    e = 0
    while a % p == 0:
        e += 1
        a //= p
    return e


def core(a):
    a = abs(a)
    for p in (2, 3):
        while a and a % p == 0:
            a //= p
    return a


def segment(u, v):
    o = v["s"] - u["s"]
    need(o > 0, "positive odd count")
    cnum = v["C"] - 3**o * u["C"]
    need(cnum % 2 ** u["N"] == 0, "integral segment deposit")
    c = cnum // 2 ** u["N"]
    need(c > 0 and c % 3, "positive ternary-unit deposit")
    return o, c


def content(u, v, d):
    o, c = segment(u, v)
    dp, dm = max(d, 0), max(-d, 0)
    delta = 2**dp - 2**dm * 3**o
    b = 2**dp * u["C"] - 2**dm * v["C"]
    rho = min(u["s"], val(b, 3)) if b else u["s"]
    gamma = core(gcd(delta, c))
    a = 3 ** u["s"] * delta
    need(core(gcd(a, b)) == gamma, "prime-to-six content formula")
    need(gcd(a, b) % (3**rho * gamma) == 0, "odd content formula")
    return rho, gamma


def log_two_three(target, r):
    need(r >= 1 and target % 3, "ternary unit")
    a = 0 if target % 3 == 1 else 1
    period = 2
    modulus = 3
    for _ in range(1, r):
        modulus *= 3
        candidates = [
            a + t * period
            for t in range(3)
            if pow(2, a + t * period, modulus) == target % modulus
        ]
        need(len(candidates) == 1, "unique ternary logarithm lift")
        a = candidates[0]
        period *= 3
    need(pow(2, a, 3**r) == target % (3**r), "ternary logarithm")
    return a, period


def two_log_mod(target, g):
    need(g >= 1 and gcd(g, 6) == 1, "odd conductor")
    if g == 1:
        return 0, 1
    powers = {}
    x = 1
    d = 0
    while x not in powers:
        powers[x] = d
        x = x * 2 % g
        d += 1
    need(x == 1, "unit orbit closes at identity")
    return powers.get(target % g), d


def crt(a, m, b, k):
    h = gcd(m, k)
    if (b - a) % h:
        return None
    t = ((b - a) // h * pow(m // h, -1, k // h)) % (k // h) if k // h > 1 else 0
    period = lcm(m, k)
    return (a + m * t) % period, period


def joint(u, v, r, g):
    o, c = segment(u, v)
    need(c % g == 0, "selected conductor divides deposit")
    b, order = two_log_mod(pow(3, o, g), g)
    if b is None:
        return None, dict(b=None, order=order)
    if not r:
        return (b, order), dict(b=b, order=order)
    modulus = 3**r
    target = v["C"] * pow(u["C"], -1, modulus) % modulus
    a, period = log_two_three(target, r)
    return crt(a, period, b, order), dict(a=a, ternary_period=period, b=b, order=order)


def prefixes(n, p=3, sign=1, limit=80):
    x = n
    s = 0
    c = 0
    rr = []
    seen = set()
    for t in range(limit + 1):
        need(p**s * n + c == 2**t * x, "native prefix identity")
        if t and s:
            rr.append(dict(N=t, X=x, s=s, C=c))
        if x in seen:
            break
        seen.add(x)
        if x % 2:
            c = p * c + sign * 2**t
            s += 1
            x = (p * x + sign) // 2
        else:
            x //= 2
    return rr


def phase_tests():
    gs = (1, 5, 7, 11, 13, 17, 19, 25, 31, 37, 41, 73, 149, 307, 1535, 3725)
    count = 0
    conflicts = []
    misses = []
    witnesses = []
    for n in (27, 31, 111, 2815, 4591, 6811):
        rows = base.prefixes(n)
        quiet = [u for u in rows if u["D"] == 3 * u["depth"] and u["depth"] <= 3]
        for u, v in combinations(quiet, 2):
            if u["s"] == v["s"]:
                continue
            o, c = segment(u, v)
            neg, pos = base.bounds(u, v)
            for g in gs:
                if c % g:
                    continue
                for r in range(min(u["s"], 6) + 1):
                    cls, meta = joint(u, v, r, g)
                    found = []
                    for d in range(1 - neg, pos):
                        rho, gamma = content(u, v, d)
                        actual = rho >= r and gamma % g == 0
                        predicted = cls is not None and (d - cls[0]) % cls[1] == 0
                        need(actual == predicted, "joint conductor phase equivalence")
                        count += 1
                        if actual:
                            found.append(d)
                    if g > 1 and r and cls is None and meta["b"] is not None:
                        conflicts.append(
                            dict(
                                n=n,
                                N=[u["N"], v["N"]],
                                s=[u["s"], v["s"]],
                                r=r,
                                g=g,
                                **meta,
                            )
                        )
                    if g > 1 and r and cls is not None and not found:
                        misses.append(
                            dict(
                                n=n,
                                N=[u["N"], v["N"]],
                                s=[u["s"], v["s"]],
                                r=r,
                                g=g,
                                cls=cls,
                                interval=[1 - neg, pos - 1],
                                **meta,
                            )
                        )
    # Named large-gamma witnesses, including all residue levels through si.
    for n, ni, nj, d in ((4591, 11, 54, 42), (27, 21, 53, 24), (2815, 19, 24, 5)):
        by = {z["N"]: z for z in base.prefixes(n)}
        u, v = by[ni], by[nj]
        rho, gamma = content(u, v, d)
        witness = dict(
            n=n,
            N=[ni, nj],
            s=[u["s"], v["s"]],
            C=[u["C"], v["C"]],
            d=d,
            rho=rho,
            gamma=gamma,
            primitive=[str(t) for t in base.data(u, v, d)],
            joint=[],
        )
        for r in range(u["s"] + 1):
            cls, meta = joint(u, v, r, gamma)
            witness["joint"].append(dict(r=r, cls=cls, **meta))
        witnesses.append(witness)
    return dict(
        checks=count,
        conflict_count=len(conflicts),
        miss_count=len(misses),
        conflicts=conflicts[:12],
        misses=misses[:12],
        witnesses=witnesses,
    )


def transport_tests():
    checks = 0
    native_checks = 0
    recurrences = []
    for n in (27, 31, 111, 2815, 4591, 6811):
        rr = base.prefixes(n)
        for i, u in enumerate(rr):
            later = [v for v in rr[i + 1 :] if v["X"] % 2 and v["s"] > u["s"]]
            for v, w in zip(later, later[1:]):
                need(w["s"] == v["s"] + 1, "consecutive odd cut")
                for d in (-4, 0, 1, 4, 9, 24, 42):
                    g = content(u, v, d)[1]
                    for e in (-4, 0, 1, 4, 9, 24, 42):
                        h = content(u, w, e)[1]
                        need(
                            gcd(g, h) == 1,
                            "prime-to-six content cannot persist for one odd step",
                        )
                        checks += 1
            # General transport bound at every pair of later cuts, fixed weights.
            for v, w in combinations(later, 2):
                g = content(u, v, 5)[1]
                h = content(u, w, 5)[1]
                _, c = segment(v, w)
                need(c % gcd(g, h) == 0, "intervening deposit bounds common content")
                checks += 1
                if gcd(g, h) > 1 and len(recurrences) < 8:
                    recurrences.append(
                        dict(
                            n=n,
                            N=[u["N"], v["N"], w["N"]],
                            d=5,
                            g=g,
                            h=h,
                            common=gcd(g, h),
                            intervening_deposit=c,
                        )
                    )
    # The same local fact is algebraic and passes native controls.
    for p, sgn, n in ((3, 1, 27), (3, -1, 5), (5, 1, 5), (5, 1, 13)):
        rr = prefixes(n, p, sgn, limit=50)
        for i, u in enumerate(rr):
            later = [v for v in rr[i + 1 :] if v["X"] % 2 and v["s"] > u["s"]]
            for v, w in zip(later, later[1:]):
                if w["s"] != v["s"] + 1:
                    continue
                for d, e in ((0, 0), (3, 5), (-2, 4), (7, -1)):

                    def raw(z, k):
                        dp, dm = max(k, 0), max(-k, 0)
                        a = 2**dp * p ** u["s"] - 2**dm * p ** z["s"]
                        b = 2**dp * u["C"] - 2**dm * z["C"]
                        g = abs(gcd(a, b))
                        for q in (2, p):
                            while g and g % q == 0:
                                g //= q
                        return g

                    need(
                        gcd(raw(v, d), raw(w, e)) == 1,
                        "native one-odd-step content transport",
                    )
                    native_checks += 1
    return dict(checks=checks, native_checks=native_checks, recurrences=recurrences)


def simultaneous_advance():
    count = 0
    retune_count = 0
    witnesses = []
    improvements = []
    for n in (27, 31, 111, 2815, 4591, 6811):
        rr = base.prefixes(n)
        odd = [z for z in rr if z["X"] % 2]
        for u, v in combinations(odd, 2):
            if u["s"] == v["s"]:
                continue

            def advance(z):
                w = dict(z)
                w.update(
                    N=z["N"] + 1,
                    s=z["s"] + 1,
                    C=3 * z["C"] + 2 ** z["N"],
                    X=(3 * z["X"] + 1) // 2,
                )
                return w

            uu, vv = advance(u), advance(v)
            for d in (-3, 0, 1, 5, 12, 24, 42, v["N"] - u["N"]):
                rho, gamma = content(u, v, d)
                rrho, ggamma = content(uu, vv, d)
                k = d - (v["N"] - u["N"])
                overlap = gcd(gamma, 2 ** abs(k) - 1) if k else gamma
                need(
                    gcd(gamma, ggamma) == overlap,
                    "exact overlap under simultaneous odd advance",
                )
                if k and rho >= 1:
                    epsilon = val(2 ** abs(k) - 1, 3)
                    if epsilon < rho + 1:
                        need(
                            rrho == epsilon,
                            "ternary reset under simultaneous odd advance",
                        )
                old = base.data(u, v, d)
                new = base.data(uu, vv, d)
                if not k:
                    need(
                        old[:4] == new[:4],
                        "aligned simultaneous advance preserves primitive row and quality",
                    )
                if new[3] > old[3] and len(improvements) < 4:
                    improvements.append(
                        dict(
                            n=n,
                            N=[u["N"], v["N"]],
                            d=d,
                            oldQ=str(old[3]),
                            newQ=str(new[3]),
                            old_rho=rho,
                            new_rho=rrho,
                            old_gamma=gamma,
                            new_gamma=ggamma,
                        )
                    )
                count += 1
                for e in (-4, 0, 5, 24, 42):
                    _, gnew = content(uu, vv, e)
                    need(
                        overlap % gcd(gamma, gnew) == 0,
                        "retuning cannot recover forbidden old conductor",
                    )
                    retune_count += 1
    for n, ni, nj, d in ((4591, 11, 54, 42), (27, 21, 56, 24), (2815, 19, 24, 5)):
        rr = base.prefixes(n)
        by = {z["N"]: z for z in rr}
        u, v = by[ni], by[nj]
        need(u["X"] % 2 and v["X"] % 2, "odd named endpoint")
        uu = dict(
            u, N=ni + 1, s=u["s"] + 1, C=3 * u["C"] + 2**ni, X=(3 * u["X"] + 1) // 2
        )
        vv = dict(
            v, N=nj + 1, s=v["s"] + 1, C=3 * v["C"] + 2**nj, X=(3 * v["X"] + 1) // 2
        )
        rho, gamma = content(u, v, d)
        rrho, ggamma = content(uu, vv, d)
        witnesses.append(
            dict(
                n=n,
                N=[ni, nj],
                d=d,
                k=d - (nj - ni),
                old_rho=rho,
                new_rho=rrho,
                old_gamma=gamma,
                new_gamma=ggamma,
                old=[str(z) for z in base.data(u, v, d)],
                new=[str(z) for z in base.data(uu, vv, d)],
            )
        )
    return dict(
        checks=count,
        retune_checks=retune_count,
        witnesses=witnesses,
        improvements=improvements,
    )


def short_phase_witnesses():
    out = []
    for n, ni, nj, r, g in (
        (27, 5, 7, 3, 5),
        (27, 21, 53, 5, 1535),
        (2815, 19, 24, 8, 1),
    ):
        by = {z["N"]: z for z in base.prefixes(n)}
        u, v = by[ni], by[nj]
        neg, pos = base.bounds(u, v)
        cls, meta = joint(u, v, r, g)
        need(cls is not None, "compatible class")
        a, period = cls
        first = a + ((1 - neg - a + period - 1) // period) * period
        need(first > pos - 1, "no usable phase")
        out.append(
            dict(
                n=n,
                N=[ni, nj],
                r=r,
                g=g,
                cls=cls,
                interval=[1 - neg, pos - 1],
                nearest=[a - period, a],
                **meta,
            )
        )
    return out
