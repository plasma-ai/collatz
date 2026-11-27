"""Exact least-ancestor, full-depth and checkpoint checks. All finite orbit cutoffs fail closed. Infinite conclusions are proved in the owning claim pages."""
from fractions import Fraction

def step(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2

def depth(x):
    return (x + 1 & -(x + 1)).bit_length() - 1

def closed_orbit(n, q=3, c=1):
    xs, seen = ([], {})
    x = n
    for _ in range(100000):
        if x in seen:
            return (xs, seen[x])
        seen[x] = len(xs)
        xs.append(x)
        x = step(x, q, c)
    raise RuntimeError(('unclosed orbit', q, c, n))

def pd_envelopes(xs, cycle):
    out = [0] * len(xs)
    cyc = xs[cycle:]
    for i in range(len(cyc)):
        out[cycle + i] = max((3 * depth(cyc[(i + k) % len(cyc)]) - 2 * k for k in range(len(cyc))))
    for i in range(cycle - 1, -1, -1):
        out[i] = max(3 * depth(xs[i]), out[i + 1] - 2)
    return out

def root_to_target(target, ceiling, q=3, c=1):
    bank = set()
    for n in range(1, ceiling + 1):
        xs, cyc = closed_orbit(n, q, c)
        if target in xs:
            t = xs.index(target)
            if not all((x >= n for x in xs[:t + 1])):
                raise AssertionError('all((x >= n for x in xs[:t + 1]))')
            if not not bank.intersection(xs[:t + 1]):
                raise AssertionError('not bank.intersection(xs[:t + 1])')
            ds = pd_envelopes(xs, cyc)
            return dict(q=q, c=c, n=n, target=target, t=t, prefix=xs[:t + 1], odd_count=sum((x & 1 for x in xs[:t])), gain=str(Fraction(target, n)), depth=depth(target), D=ds[t], full_pd=ds[t] == 3 * depth(target), complete_smaller_union_size=len(bank), first_smaller_join=next((i for i, y in enumerate(xs) if y in bank), None), first_descent=next((i for i, y in enumerate(xs) if y < n), None))
        bank.update(xs)
    raise AssertionError('explicit ancestor not reached')

def odd_run_family(q, c, a, exponent):
    r = 2 ** exponent
    num = 2 ** a * ((q - 2) * r + c)
    if not num % q ** a == 0:
        raise AssertionError('num % q ** a == 0')
    num = num // q ** a - c
    if not num % (q - 2) == 0:
        raise AssertionError('num % (q - 2) == 0')
    n = num // (q - 2)
    if not 0 < n < r:
        raise AssertionError('0 < n < r')
    x = n
    guards = []
    for _ in range(a):
        if not x & 1:
            raise AssertionError('x & 1')
        y = step(x, q, c)
        if not (2 * y - c) % q == 0:
            raise AssertionError('(2 * y - c) % q == 0')
        guards.append(dict(before=x, after=y))
        x = y
    if not x == r:
        raise AssertionError('x == r')
    return dict(q=q, c=c, a=a, exponent=exponent, r=r, ancestor=n, gain=str(Fraction(r, n)), guards=guards)

def root_checks():
    families = []
    for a in range(2, 8):
        plus = odd_run_family(3, 1, a, 3 ** (a - 1))
        if not Fraction(plus['r'], plus['ancestor']) > Fraction(3, 2) ** a:
            raise AssertionError("Fraction(plus['r'], plus['ancestor']) > Fraction(3, 2) ** a")
        families.append(plus)
        minus = odd_run_family(3, -1, a, 2 * 3 ** (a - 1))
        families.append(minus)
    L = 3
    period = 4
    for a in range(1, 5):
        if a > 1:
            L = next((L + period * j for j in range(5) if (3 * 2 ** (L + period * j) + 1) % 5 ** a == 0))
            period *= 5
        families.append(odd_run_family(5, 1, a, L))
    roots = [root_to_target(2 ** 3 ** (a - 1), 2 ** a * (2 ** 3 ** (a - 1) + 1) // 3 ** a - 1) for a in (1, 2, 3)]
    roots += [root_to_target(2 ** (2 * 3 ** (a - 1)), 2 ** a * (2 ** (2 * 3 ** (a - 1)) - 1) // 3 ** a + 1, 3, -1) for a in (1, 2)]
    roots += [root_to_target(8, 3, 5, 1)]
    return dict(families=families, complete_small_roots=roots)

def audit_lemmas():
    xs, _ = closed_orbit(1)
    zs, _ = closed_orbit(3)
    if not set(xs).intersection(zs):
        raise AssertionError('set(xs).intersection(zs)')
    if not not [w for w in range(3, 5) if w % 3 == 2]:
        raise AssertionError('not [w for w in range(3, 5) if w % 3 == 2]')
    cases = 0
    for n in range(1, 513):
        x, A, carry, positions = (n, 0, 0, [])
        for t in range(1, 41):
            bit = x & 1
            if bit:
                carry = 3 * carry + 2 ** (t - 1)
                positions.append(t - 1)
            A += bit
            x = step(x)
            if not 2 ** t * x == 3 ** A * n + carry:
                raise AssertionError('2 ** t * x == 3 ** A * n + carry')
            if not 2 ** A * (x + 1) <= 3 ** A * (n + 1):
                raise AssertionError('2 ** A * (x + 1) <= 3 ** A * (n + 1)')
            for a in range(1, min(A, 8) + 1):
                mod = 3 ** a
                residues = sum((3 ** j * pow(2, -(t - positions[-1 - j]), mod) for j in range(a))) % mod
                if not residues == x % mod:
                    raise AssertionError('residues == x % mod')
            cases += 1
    return dict(checked_source_clocks=cases, window_counterexample=dict(n=3, smaller=1, window='[3,5)', candidate_residue=2, candidates=[]))

def clean_pd_count(N=100000):
    D = {}
    best = {0: None, 1: None, 2: None}
    for n in range(1, N + 1):
        if n in D:
            continue
        xs, seen = ([], {})
        x = n
        for _ in range(100000):
            if x in D or x in seen:
                break
            seen[x] = len(xs)
            xs.append(x)
            x = step(x)
        else:
            raise RuntimeError(('unclosed census path', n))
        if x in seen:
            ds = pd_envelopes(xs, seen[x])
        else:
            ds = [0] * len(xs)
            tail = D[x]
            for i in range(len(xs) - 1, -1, -1):
                tail = max(3 * depth(xs[i]), tail - 2)
                ds[i] = tail
        before_descent = next((t for t, y in enumerate(xs) if y < n), len(xs))
        for V in best:
            pts = [dict(t=t, x=y, depth=depth(y), D=ds[t]) for t, y in enumerate(xs[:before_descent]) if t >= n.bit_length() and depth(y) <= V and (ds[t] == 3 * depth(y))]
            if best[V] is None or len(pts) > best[V]['count']:
                best[V] = dict(n=n, V=V, count=len(pts), points=pts, first_join_clock=len(xs), first_join_value=x)
        D.update(zip(xs, ds))
    return dict(N=N, closed_union_size=len(D), best=best)

def recurrence_fixtures():
    out = []
    for n, target, V in [(77671, 236692, 2), (94959, 120436, 0)]:
        root = root_to_target(target, n)
        if not root['n'] == n:
            raise AssertionError("root['n'] == n")
        xs, cyc = closed_orbit(n)
        ds = pd_envelopes(xs, cyc)
        t = root['t']
        if not min(xs[:t + 1]) == n:
            raise AssertionError('min(xs[:t + 1]) == n')
        points = [i for i in range(n.bit_length(), t + 1) if depth(xs[i]) <= V and ds[i] == 3 * depth(xs[i])]
        digits, power = (0, 1)
        while power <= n:
            digits += 1
            power *= 3
        budget = (V + 1) * digits
        if not len(points) >= budget:
            raise AssertionError('len(points) >= budget')
        out.append(dict(root=root, V=V, ternary_digits=digits, proposed_budget=budget, clean_full_pd_count=len(points), pd_clocks=points, source_exhaustion_clock=n.bit_length()))
    return out

def native_minimum_controls():
    out = []
    for q, c, n in [(3, -1, 5), (3, -1, 17), (5, 1, 5)]:
        source, cyc = closed_orbit(n, q, c)
        smaller = set()
        for m in range(1, n):
            xs, _ = closed_orbit(m, q, c)
            smaller.update(xs)
        if not not smaller.intersection(source):
            raise AssertionError('not smaller.intersection(source)')
        guards = []
        for r in source:
            candidates = [2 * r]
            if (2 * r - c) % q == 0:
                candidates.append((2 * r - c) // q)
            for y in candidates:
                if not (y > 0 and step(y, q, c) == r):
                    raise AssertionError('y > 0 and step(y, q, c) == r')
                if not y >= n:
                    raise AssertionError('y >= n')
            guards.append(dict(r=r, predecessors=candidates))
        out.append(dict(q=q, c=c, n=n, orbit=source, cycle_start=cyc, complete_smaller_union_size=len(smaller), guards=guards))
    return out
