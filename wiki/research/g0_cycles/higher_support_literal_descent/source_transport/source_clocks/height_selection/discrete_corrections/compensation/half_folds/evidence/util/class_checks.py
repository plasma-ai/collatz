"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


import math


from pathlib import Path


from word_core import Cw, comps, canon, prim, orbit, phases, clock_search, aligned_span


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = extended_gcd(b, a % b)
    return g, y, x - (a // b) * y


def path(e):
    k, a = len(e), sum(e)
    s = 0
    ns = []
    for i, v in enumerate(e):
        ns.append(k * s + a * (k - 1 - i))
        s += v
    lo = min(ns)
    return sorted(n - lo for n in ns), lo


def divide(numer, denom):
    if max(numer) < max(denom):
        return None
    work = [0] * (max(numer) + 1)
    for i in numer:
        work[i] += 1
    q = [0] * (max(numer) - max(denom) + 1)
    for i in range(max(numer), max(denom) - 1, -1):
        c = work[i]
        if c:
            q[i - max(denom)] = c
            for j in denom:
                work[i - max(denom) + j] -= c
    return q if not any(work) else None


def check_multiple():
    stats = {"words": 0, "pairs": 0, "negative_D": 0, "m5": 0}
    examples = []
    for m in (3, 5):
        for k in range(2, 8):
            for a in range(k, 2 * k + 2):
                if math.gcd(k, a) != 1:
                    continue
                D = 2 ** a - m ** k
                d = abs(D)
                if d == 1:
                    continue
                _, u, v = extended_gcd(k, a)
                tau = pow(2, u, d) * pow(m, v, d) % d
                check(pow(tau, k, d) == 2 % d, "tau^K")
                check(pow(tau, a, d) == m % d, "tau^A")
                phi = sum(pow(tau, j, d) for j in range(k)) % d
                check(math.gcd(phi, d) == 1, "Phi unit")
                reps = {}
                for w in comps(a, k):
                    e = canon(list(w))
                    if e in reps:
                        continue
                    p, lo = path(e)
                    check(divide(p, list(range(k))) is not None, "Phi divides P")
                    check((pow(tau, lo, d) * sum(pow(tau, n, d) for n in p) - Cw(e, m)) % d == 0,
                          "evaluation identity")
                    forcing = d // math.gcd(d, Cw(e, m))
                    reps[e] = p, forcing, sum(2 ** j for j in p)
                    stats["words"] += 1
                    stats["negative_D"] += D < 0
                    stats["m5"] += m == 5
                for e, (p, ge, pe2) in reps.items():
                    for f, (q, gf, pf2) in reps.items():
                        if e == f or pf2 % pe2:
                            continue
                        mult = divide(q, p)
                        if mult is None:
                            continue
                        check(ge % gf == 0, "multiple-forcing implication")
                        stats["pairs"] += 1
                        if m == 5 and len(examples) < 3:
                            examples.append(dict(m=m, e=e, f=f, ge=ge, gf=gf, D=D))
    return dict(stats=stats, examples=examples)


def check_clock():
    cases = [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17),
             (3, 59, 181), (3, 59, 217), (3, 281, 19), (3, 1, 1)]
    results = []
    for m, b, x0 in cases:
        x, e = orbit(m, b, x0)
        k, a = len(e), sum(e)
        D = 2 ** a - m ** k
        d = abs(D) // math.gcd(abs(D), abs(b))
        counts = []
        for hcap in range(3):
            want = set()
            for f in comps(a, k):
                if Cw(f, m) % d or aligned_span(e, f) > hcap:
                    continue
                want.add(f)
            got = clock_search(m, b, e, x, hcap)
            check(got == want, "clock/class equality")
            counts.append(len(want))
        results.append(dict(m=m, b=b, x0=x0, e=e, counts=counts))
    return results


def divisors(n):
    small, large = [], []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
    return small + large[::-1]


def minimum_bound(k, a, b, m=3):
    """Largest integer z with (m+b/z)^k >= 2^a, using only integers."""
    def feasible(z):
        return (m * z + b) ** k >= (1 << a) * z ** k
    lo, hi = 0, 1
    while feasible(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if feasible(mid):
            lo = mid
        else:
            hi = mid
    return lo


def cycle_search(k, a, b, max_repeats=4, max_min=100000):
    B = minimum_bound(k, a, b)
    if B > max_min:
        return None
    found = {}
    for z in range(1, B + 1, 2):
        x, A = z, 0
        es, xs = [], []
        for j in range(1, max_repeats * k + 1):
            xs.append(x)
            num = 3 * x + b
            e = (num & -num).bit_length() - 1
            x = num >> e
            es.append(e)
            A += e
            if x < z:
                break  # z cannot be the minimum of the proposed cycle.
            if x == z:
                if j % k == 0 and A * k == a * j:
                    n = j // k
                    if math.gcd(b, (2 ** (n*a) - 3 ** (n*k)) // (2 ** a - 3 ** k)) == 1:
                        found.setdefault(n, []).append(dict(root=z, word=es, phases=xs,
                                                           native=math.gcd(b, z) == 1))
                break
    return B, found


def check_folds():
    results = []
    failures = []
    skipped = []
    for k in range(2, 13):
        for a in range(k + 1, 2 * k):
            if math.gcd(k, a) != 1 or (1 << a) <= 3 ** k:
                continue
            D0 = (1 << a) - 3 ** k
            # Full native forcing D0 trivially admits every reduced-class word.
            for b in divisors(D0)[:-1]:
                search = cycle_search(k, a, b)
                if search is None:
                    skipped.append((k, a, b))
                    continue
                B, found = search
                row = dict(k=k, a=a, b=b, D0=D0, B=B,
                           counts={n: len(v) for n, v in found.items()})
                results.append(row)
                if any(n > 1 for n in found) and not found.get(1):
                    failure = dict(**row, witnesses=found)
                    failures.append(failure)
                    print("FOLD FAILURE", json.dumps(failure), flush=True)
        print("fold base", k, "tested", len(results), "failures", len(failures), flush=True)
    return dict(results=results, failures=failures, skipped=skipped)
