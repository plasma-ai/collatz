"""Exact exploratory tests; no finite result is an unbounded closure theorem."""
import itertools
import json
import math
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"


def step(n, q=3, d=1):
    t = q * n + d
    if not t:
        raise ValueError("zero branch")
    a = (abs(t) & -abs(t)).bit_length() - 1
    return t // 2**a, a


def cycle(n, q=3, d=1):
    out = []
    while n not in out:
        out.append(n)
        n = step(n, q, d)[0]
        if len(out) > 10000:
            raise ValueError("not cyclic")
    if n != out[0]:
        raise ValueError("not a periodic start")
    return out


def path(n, stop=5):
    out = [n]
    while out[-1] != stop:
        out.append(step(out[-1])[0])
    return out


def primes(n):
    n = abs(n)
    out = set()
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.add(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.add(n)
    return out


def supported(n, support):
    n = abs(n)
    if not n:
        return False
    for p in support:
        while n % p == 0:
            n //= p
    return n == 1


def data(quad):
    a, b, c, e = sorted(quad)
    aa = (b - a) * (e - c)
    bb = (c - b) * (e - a)
    g = math.gcd(aa, bb)
    return aa // g, bb // g, (aa + bb) // g


def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def local_positive(u, v, w):
    return w % 2 == 0 and ((val(u, 3) == 1) or (val(v, 3) == 1))


def stats(name, src):
    ct = Counter()
    witness = None
    for quad in itertools.combinations(sorted(set(src)), 4):
        u, v, w = data(quad)
        ct['total'] += 1
        integral = min(u, v) == 1
        local = local_positive(u, v, w)
        ct['integral'] += integral
        ct['local'] += local
        ct['both'] += local and integral
        if local and not integral and witness is None:
            witness = dict(quad=quad, uvw=[u, v, w])
    return dict(name=name, counts=dict(ct), local_nonintegral=witness)


def candidates(u, v, w, q, d, signed, negative_ratios=False):
    """All positive-ratio orientations; ordinary d=1 has no negative ratio."""
    for den, other in ((u, v), (v, u)):
        if den == abs(d):
            if other % q == 0:
                x = (1 if d > 0 else -1) * (other // q)
                if x > 0 or signed:
                    yield x
            if w % q == 0:
                x = (-1 if d > 0 else 1) * (w // q)
                if x > 0 or signed:
                    yield x
    if negative_ratios and w == abs(d):
        for den in (u, v):
            if den % q == 0:
                x = (-1 if d > 0 else 1) * (den // q)
                if x > 0 or signed:
                    yield x


def accepted(x, q, d, support):
    return (x % 2 != 0 and x % q != 0 and math.gcd(abs(x), abs(d)) == 1
            and supported(x, support) and supported(step(x, q, d)[0], support))


def graph_cycles(pool, q, d):
    done = set()
    found = []
    for x in sorted(pool):
        if x in done:
            continue
        trail = []
        positions = {}
        while x in pool and x not in done and x not in positions:
            positions[x] = len(trail)
            trail.append(x)
            x = step(x, q, d)[0]
        if x in positions:
            c = trail[positions[x]:]
            j = c.index(min(c))
            found.append(c[j:] + c[:j])
        done.update(trail)
    return sorted(found)


def closure(src, q=3, d=1, signed=True, generations=2, anchors=(), negative_ratios=False):
    support = set().union(*(primes(n) for n in src))
    support -= {2, q}
    pool = set(src)
    for a in anchors:
        if not accepted(a, q, d, support):
            raise ValueError("unpaid anchor")
        pool.add(a)
    anchor_queue = list(anchors)
    for x in anchor_queue:
        y = step(x,q,d)[0]
        if y not in pool and accepted(y,q,d,support):
            pool.add(y)
            anchor_queue.append(y)
    origins = {}
    levels = []
    status = 'generation_limit'
    for g in range(1, generations + 1):
        new = set()
        for quad in itertools.combinations(sorted(pool), 4):
            u, v, w = data(quad)
            for x in candidates(u, v, w, q, d, signed, negative_ratios):
                if x not in pool and accepted(x, q, d, support):
                    new.add(x)
                    origins.setdefault(x, dict(generation=g, quad=quad, uvw=[u, v, w]))
        todo = list(new)
        for x in todo:
            y = step(x, q, d)[0]
            if y not in pool and y not in new and accepted(y, q, d, support):
                new.add(y)
                todo.append(y)
                origins.setdefault(y, dict(generation=g, endpoint=x))
        levels.append(dict(generation=g, old=len(pool), added=len(new)))
        if not new:
            status = 'fixed'
            break
        pool.update(new)
    return dict(pool=sorted(pool), levels=levels, status=status,
                cycles=graph_cycles(pool, q, d), origins=origins)


def from_word(w):
    a = c = 0
    for b in w:
        c = 3 * c + 2**a
        a += b
    d0 = 2**a - 3**len(w)
    g = math.gcd(c, d0)
    n, d = c // g, d0 // g
    src = cycle(n, 3, d)
    if len(src) != len(w) or [step(x, 3, d)[1] for x in src] != w:
        raise AssertionError("word mismatch")
    return src, d


def main():
    results = {}
    cases = [('path27', path(27)), ('path2639', path(2639)),
             ('d137', cycle(41, 3, 137)), ('d313', cycle(47, 3, 313))]
    results['local'] = [stats(name, src) for name, src in cases]
    print('local', json.dumps(results['local']), flush=True)

    silent = [dict(q=3,d=d,min=n) for d, starts in
              [(5,(19,23,187,347)),
               (13,(131,211,227,251,259,283,287,319)),
               (29,(11,3811)),(61,(235,))] for n in starts]
    results['silent'] = []
    for old in silent:
        if old['d'] == -1:
            continue
        src = cycle(old['min'], old['q'], old['d'])
        r = closure(src, old['q'], old['d'], True, 2, (1,))
        row = dict(d=old['d'], start=old['min'], **r)
        results['silent'].append(row)
        print('silent', old['d'], old['min'], r['levels'], r['cycles'], flush=True)

    results['paired'] = []
    for name, d, src in [('d137', 137, cycle(41, 3, 137)),
                          ('d313', 313, cycle(47, 3, 313))]:
        for signed in (False, True):
            r = closure(src, 3, d, signed, 2)
            results['paired'].append(dict(name=name, signed=signed, **r))
            print('paired', name, signed, r['levels'], r['cycles'], flush=True)

    results['double_anchor'] = []
    for n in (27, 2639):
        src = path(n)
        support = set().union(*(primes(x) for x in src)) - {2, 3}
        explicit = []
        for x in src:
            y, a = step(x)
            if a not in (1, 2) or min(x, y) <= 1:
                continue
            z = (x - 1) // 2 if a == 1 else (x + 1) // 2
            u, v, w = data((-1, 1, x, y))
            if min(u, v) != 1 or max(u, v) != 3*z:
                raise AssertionError('double anchor identity')
            explicit.append(dict(x=x, y=y, a=a, z=z, successor=step(z)[0],
                                 eligible=z % 3 != 0,
                                 input_paid=supported(z, support),
                                 output_paid=supported(step(z)[0], support)))
        r = closure(src, 3, 1, True, 2, (-1, 1))
        results['double_anchor'].append(dict(start=n, explicit=explicit, **r))
        print('double_anchor', n, r['levels'], r['cycles'], flush=True)

    results['one_run'] = []
    for k in (4, 7, 12, 20):
        b = 1
        while 2**(k - 1 + b) <= 3**k:
            b += 1
        src, d = from_word([1]*(k-1)+[b])
        eligible = 0
        for quad in itertools.combinations(sorted(src), 4):
            u, v, w = data(quad)
            if not (u % 6 == 0 and math.gcd(v*w, 6) == 1):
                raise AssertionError('common split law')
            eligible += any(x % 2 and x % 3 for x in candidates(u, v, w, 3, d, True))
        if eligible:
            raise AssertionError('one-run gate')
        results['one_run'].append(dict(k=k, final_a=b, d=d, min=min(src),
                                       quartets=math.comb(k, 4), eligible=eligible))
    print('one_run', json.dumps(results['one_run']), flush=True)
    (HERE / 'results.json').write_text(json.dumps(results, indent=2)+'\n')


if __name__ == '__main__':
    main()
