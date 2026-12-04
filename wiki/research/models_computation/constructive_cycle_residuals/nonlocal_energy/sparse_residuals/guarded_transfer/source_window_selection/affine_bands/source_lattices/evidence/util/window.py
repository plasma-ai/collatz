"""Exact author tests of WDT, its literal costs, and nonuniform transport.

All arithmetic affecting a predicate is integral or Fraction arithmetic.
This file deliberately contains no module-level execution on import.
"""

from fractions import Fraction as Q


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def source(w, p=3, c=1):
    k, a = len(w), sum(w)
    d = (1 << a) - p**k
    e, r = 0, 0
    for j in range(k):
        r += p ** (k - 1 - j) * (1 << e)
        e += w[j]
    r *= c
    if d < 0:
        d, r = -d, -r
    need(d > 0, 'nonzero denominator')
    nums, r0 = [], r
    for e in w:
        nums.append(r)
        z = p * r + c * d
        need(z % (1 << e) == 0, 'source row integral numerator')
        r = z >> e
    need(r == r0, 'source closure')
    return d, nums


def dot(v, nums):
    return sum(a * b for a, b in zip(v, nums))


def literal(w, d, nums, r, f, cc):
    """Compile (x_r-cc)/2^f, including the actual unit vector."""
    k = len(w)
    ell, e, cp = 0, 0, 0
    while e < f:
        cp = 3 * cp + (1 << e)
        e += w[(r + ell) % k]
        ell += 1
    mod = 1 << f
    s = pow(3**ell, -1, mod)
    if s > mod // 2:
        s -= mod
    t = (1 - s * 3**ell) // mod
    need((cp + 3**ell * cc) % mod == 0, 'integral B')
    b = (cp + 3**ell * cc) // mod
    const = -s * b - t * cc
    need(const == -(s * cp + cc) // mod, 'constant cancellation')
    h = min(range(k), key=lambda i: w[i])
    v = [0] * k
    v[(r + ell) % k] += s * (1 << (e - f))
    v[r] += t
    v[h] -= 3 * const
    v[(h + 1) % k] += (1 << w[h]) * const
    unit_cost = 3 + (1 << w[h])
    bound = abs(s) * (1 << (e - f)) + abs(t) + unit_cost * abs(const)
    phi = Q(nums[r] - cc * d, mod * d)
    need(dot(v, nums) == phi * d, 'literal complete-source identity')
    need(0 < phi < 1, 'literal strict band')
    need(sum(map(abs, v)) <= bound, 'literal cost')
    need(len([z for z in v if z]) <= 4, 'literal support')
    # An even coefficient sum already suffices; an odd one uses U-v.
    if sum(v) & 1:
        v = [-z for z in v]
        v[h] -= 3
        v[(h + 1) % k] += 1 << w[h]
        bound += unit_cost
    need(sum(v) % 2 == 0, 'even literal parity')
    need(0 < dot(v, nums) < d, 'even literal strict band')
    need(sum(map(abs, v)) <= bound, 'converted cost')
    return dict(
        v=v,
        mass=sum(map(abs, v)),
        bound=bound,
        support=sum(z != 0 for z in v),
        value=str(Q(dot(v, nums), d)),
        L=ell,
        E=e,
        unit_cost=unit_cost,
    )


def windows(w, interval, p=3, c=1, compile_all=False):
    """Test arbitrary enclosing intervals. The new theorem assumes D>0.

    For native controls with negative signed conductor, use a deliberately
    stronger depth also covering the expanded closing interval.
    """
    d, nums = source(w, p, c)
    k, a = len(w), sum(w)
    ratio = Q(1 << a, p**k)
    factor = p * max(ratio, 1 / ratio)
    lo, hi = interval
    initial = (lo, hi)
    need(lo > 0 and lo <= Q(nums[0], d) <= hi, 'enclosing positive interval')
    decoded, fires, certificates, depths = [], [], [], []
    for j, e in enumerate(w):
        need(lo <= Q(nums[j], d) <= hi, 'transport contains source')
        f = e + 1
        while (1 << f) <= factor * (hi - lo):
            f += 1
        depths.append(f)
        mod = 1 << f
        cls = nums[j] * pow(d, -1, mod) % mod
        kmin = -((-(lo - cls)) // mod)
        kmax = (hi - cls) // mod
        need(kmax - kmin < 1, 'at most one decoder value')
        if kmin > kmax:
            decoded.append(None)
            fires.append(j)
            if compile_all:
                need(p == 3 and c == 1, '3x+1 literal compiler')
                cc = cls + (kmin - 1) * mod
                need(0 < lo - cc <= hi - cc < mod, 'strict endpoint interval')
                certificates.append(literal(w, d, nums, j, f, cc))
        else:
            decoded.append(cls + kmin * mod)
        lo, hi = (p * lo + c) / (1 << e), (p * hi + c) / (1 << e)
    for j in range(k):
        if decoded[j] is not None and decoded[(j + 1) % k] is not None:
            need(
                p * decoded[j] + c == (1 << w[j]) * decoded[(j + 1) % k],
                'adjacent consistency including closing edge',
            )
    need(bool(fires) == (nums[0] % d != 0), 'WDT equivalence')
    if ratio > 1:
        need(initial[0] <= lo <= hi <= initial[1], 'closing contraction')
    else:
        need(lo <= initial[0] <= initial[1] <= hi, 'closing expansion')
    return dict(fires=fires, decoded=decoded, depths=depths, certificates=certificates)


def compositions(a, k):
    if k == 1:
        yield (a,)
    else:
        for e in range(1, a - k + 2):
            for rest in compositions(a - e, k - 1):
                yield (e,) + rest


def small_words():
    for k in range(1, 8):
        for a in range(k, 13):
            if 1 << a > 3**k:
                yield from compositions(a, k)


def wdt_tests():
    count, compiled = 0, 0
    for w in small_words():
        d, nums = source(w)
        x = Q(nums[0], d)
        # Nondegenerate enclosures exercise the consistency proof; a singleton
        # J would test only pointwise integrality and miss that proof entirely.
        for width in [Q(1, 7), Q(3, 1), Q(37, 2)]:
            lo = max(x / 2, x - width / 3)
            hi = x + 2 * width / 3
            r = windows(w, (lo, hi), compile_all=True)
            count += 1
            compiled += len(r['certificates'])
    controls = []
    for p, c, w in [
        (3, -1, [1, 2]),
        (3, -1, [1, 1, 1, 2, 1, 1, 4]),
        (5, 1, [1, 1, 5]),
        (5, 1, [1, 3, 3]),
        (3, 1, [2]),
    ]:
        for repeats in [1, 2, 4]:
            u = w * repeats
            d, nums = source(u, p, c)
            x = Q(nums[0], d)
            r = windows(u, (max(Q(1, 2), x - 7), x + 13), p, c)
            need(not r['fires'], 'native soundness')
            controls.append(
                dict(p=p, c=c, repeats=repeats, decoded=[int(z) for z in r['decoded']])
            )
    examples = []
    for w in [[4], [2, 3], [1, 2, 2], [1, 1, 3], [2] * 5]:
        d, nums = source(w)
        x = Q(nums[0], d)
        r = windows(w, (x, x), compile_all=True)
        examples.append(dict(word=w, source=[str(Q(z, d)) for z in nums], **r))
    return dict(
        enclosures=count, compiled=compiled, controls=controls, examples=examples
    )
