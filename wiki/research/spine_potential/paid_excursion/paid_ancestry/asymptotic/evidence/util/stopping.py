"""Exact finite source-price consumers and a non-native stopping profile.

The profile fails actual native parity at original 8. It is a countermodel
to a numerical inference, never a Collatz orbit or a source-price supplier.
"""

from fractions import Fraction as F


CHECKS = 0


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise RuntimeError(message)


def floor_root(n, degree):
    lo, hi = 0, 1 << ((n.bit_length() + degree - 1) // degree)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** degree <= n:
            lo = mid
        else:
            hi = mid
    return lo


def ceil_root(n, degree):
    r = floor_root(n, degree)
    return r if r ** degree == n else r + 1


def finite_consumer(m, horizon):
    x, p, q, h = m, 1, 1, 0
    xs, ls, ranks, stack = [m], [F(1)], [0], []
    stop = None
    for t in range(1, horizon + 1):
        odd = x & 1
        if odd:
            x = (3 * x + 1) // 2
            p *= 3
            h += 1
        else:
            x //= 2
        q *= 2
        if p < q:
            stop = t
            break
        lam = F(p, q)
        while stack and stack[-1] > lam:
            stack.pop()
        stack.append(lam)
        xs.append(x)
        ls.append(lam)
        ranks.append(len(stack))
        backward, low = 0, None
        for v in reversed(ls[1:]):
            if low is None or v < low:
                low = v
                backward += 1
        need(backward == len(stack), ('primitive factor count', m, t))
    price = F(8, 5)
    C = max([F(1)] + [price ** n / (v + 1) for n, v in zip(ranks, xs)])
    gs = [F(v) / lam for v, lam in zip(xs, ls)]
    B = max(gs)
    height = B * (C * (B + 1)) ** 7
    for t, (v, lam, n, g) in enumerate(zip(xs, ls, ranks, gs)):
        need(price ** n <= C * (v + 1), ('every original prefix paid', m, t))
        need(lam <= F(3, 2) ** n, ('primitive coefficient', m, t))
        need((F(16, 15) ** n) <= C * (g + 1), ('source paid ratio', m, t))
        need(lam <= (C * (B + 1)) ** 7 and v <= height,
             ('finite height consequence', m, t))
        if t:
            inc = F(1, 3) / ls[t-1] if xs[t-1] & 1 else F(0)
            need(g == gs[t-1] + inc, ('full positive original carry', m, t))
            need(v > m, ('positive native live height', m, t))
    need(len(set(xs)) == len(xs), ('nonrepeating test prefix', m, horizon))
    optimum = max(lam / (t+1) for t, lam in enumerate(ls) if t % 4 == 0)
    return dict(m=m, horizon=horizon, live_end=len(xs)-1, sigma_seen=stop,
                optimum=str(optimum), paid_C=str(C), finite_B=str(B),
                max_native_height=max(xs))


def cycle(start, multiplier, sign, expected_period):
    x = start
    states = []
    p = q = 1
    factor = F(1)
    h = 0
    for _ in range(expected_period):
        states.append(x)
        if x & 1:
            factor *= 1 + F(sign, multiplier*x)
            p *= multiplier
            h += 1
            x = (multiplier*x+sign)//2
        else:
            x //= 2
        q *= 2
    rho = F(p, q)
    need(x == start and rho * factor == 1, ('native cycle identity', start, multiplier, sign))
    return dict(start=start, multiplier=multiplier, sign=sign, states=states,
                odd=h, period=expected_period, rho=str(rho),
                positive_cycle_contraction=rho < 1)


def truncated_native_sigma(n):
    cap = max(1, n.bit_length()-1)
    x, p, q = n, 1, 1
    for t in range(1, cap+1):
        if x & 1:
            x = (3*x+1)//2
            p *= 3
        else:
            x //= 2
        q *= 2
        if p < q:
            return t
    return cap


def artificial_sigma(n):
    base = truncated_native_sigma(n)
    root = floor_root(n, 3)
    return max(base, ceil_root(n, 10)) if root ** 3 == n else base


def profile_tests(limit=8192):
    # Exact finite first tests of ALL ordinary interval sizes through limit.
    hist = {}
    a = F(483, 500)
    samples = {}
    for X in range(2, limit+1):
        n = X-1
        s = artificial_sigma(n)
        need(1 <= s <= n, ('linear profile bound', n))
        hist[s] = hist.get(s, 0)+1
        for t in range(X.bit_length()):
            count = sum(c for ss, c in hist.items() if ss > t)
            need(F(count, X) <= 2 * a ** t, ('same finite precision tail bound', X, t))
        if X in (27, 81, 243, 729, 2187, 6561, 8192):
            samples[X] = dict(max_profile=max(hist), cubes=floor_root(X-1, 3))
    need(artificial_sigma(8) == 2 and truncated_native_sigma(8) == 1,
         'explicit failure of native parity at the positive original 8')
    # On X=2^(66r), exactly 2^(22r-1) cubes lie in [X/8,X).
    # Every one has artificial sigma >= 2^(6r), paying the ENTIRE capped
    # moment at the original; no finite enumeration at these scales occurs.
    scales = []
    for r in (1, 2, 4, 8):
        X, lower_index, upper_index = 2**(66*r), 2**(22*r-1), 2**(22*r)
        Y = 2**(6*r)
        need(lower_index**3 == X//8 and upper_index**3 == X,
             ('exact cube interval', r))
        need(lower_index**3 >= Y**10, ('every selected profile reaches cap', r))
        count = upper_index-lower_index
        mean = F(count * Y**8, X)
        need(mean == 2**(4*r-1), ('divergent capped eighth mean', r))
        scales.append(dict(r=r, X_power_of_two=66*r, cutoff_power_of_two=6*r,
                           exact_mean_lower=str(mean)))
    return dict(intervals_through=limit, samples=samples, scales=scales,
                native_failure=dict(m=8, actual_sigma=1, artificial_sigma=2))


def synchronous_discovery(limit=20000):
    # This was only a cheap counterexample screen for an unused possible
    # sharpening of H_K.  No all-length injectivity theorem is inferred.
    seen, hits, count = {}, [], 0
    for m in range(1, limit+1, 2):
        x, p, q, h = m, 1, 1, 0
        for t in range(1, 1001):
            if x & 1:
                x = (3*x+1)//2
                p *= 3
                h += 1
            else:
                x //= 2
            q *= 2
            if p < q:
                break
            key = (t, h, x)
            if key in seen and seen[key] != m:
                hits.append((seen[key], m, t, h, x))
            seen[key] = m
            count += 1
        else:
            raise RuntimeError(('discovery horizon exceeded', m))
    need(count == 49373 and not hits, 'exact scope of synchronous discovery')
    return dict(odd_originals_through=limit-1, live_prefixes=count, collisions=hits,
                scope='finite discovery only; not used in any proof')
