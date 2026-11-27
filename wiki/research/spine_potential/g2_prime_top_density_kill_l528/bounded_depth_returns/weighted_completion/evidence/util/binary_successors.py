"""Exact CRT successor minima, streaming the past; no probabilistic premise."""

from util.common import need
from bisect import bisect_left
from fractions import Fraction

P, Q, D = (243, 128, 115)


def check(y, n, future):
    letters = []
    for _ in range(n):
        base, unit, off = (Q, P, -D) if future else (P, Q, D)
        s = y % base
        need(s in (0, 1), 's in (0, 1)')
        letters.append(s)
        y, rem = divmod(unit * y + off * s, base)
        need(rem == 0, 'rem == 0')
    return (y, letters)


def minimum(n, targets):
    a, b = (P**n, Q**n)
    abig = D * a
    inv, ainv = (pow(abig, -1, b), pow(a, -1, D))
    future = [0]
    for i in range(n):
        c = D * Q**i * pow(P, -i - 1, b) * inv % b
        old_len = len(future)
        future.extend(((future[j] + c) % b for j in range(old_len)))
    future.sort()
    coeff = [-D * P**i * pow(Q, -i - 1, a) % a for i in range(n)]
    best = {t: None for t in targets}
    left, gray = (0, 0)
    for ix in range(1 << n):
        if ix:
            bit = (ix & -ix).bit_length() - 1
            gray ^= 1 << bit
            left = (left + (coeff[bit] if gray & 1 << bit else -coeff[bit])) % a
        for t in targets:
            loc = left + a * ((t - left) * ainv % D)
            cut = loc * inv % b
            j = bisect_left(future, cut)
            if j == len(future):
                j = 0
            candidate = loc + abig * ((future[j] - cut) % b)
            if candidate <= 1:
                j = (j + 1) % len(future)
                candidate = loc + abig * ((future[j] - cut) % b)
            if best[t] is None or candidate < best[t]:
                best[t] = candidate
    ans = []
    for t in targets:
        mu = best[t]
        source, past = check(mu, n, False)
        _, future_word = check(mu, n, True)
        center, replay = check(source, n, True)
        need(
            center == mu and replay == list(reversed(past)),
            'center == mu and replay == list(reversed(past))',
        )
        need(mu % D == source % D == t, 'mu % D == source % D == t')
        need(check(source, 2 * n, True)[0] >= 0, 'check(source, 2 * n, True)[0] >= 0')
        normalized = Fraction(mu * Q**n, P**n)
        need(source - 1 < normalized <= source, 'source - 1 < normalized <= source')
        ans.append(
            dict(
                n=n,
                target=t,
                mu=mu,
                source=source,
                past=''.join(map(str, reversed(past))),
                future=''.join(map(str, future_word)),
            )
        )
    return ans
