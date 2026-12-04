"""Exact batch channel checker; no floating-point filters.

If M>2D and h_j=(D+M*t_j)/3**j is in the band, |t_j| <
(3**j+1)*D/M. Balanced t_j is nonzero. If its last L ternary
digits are not all zero, |t_j| >= (3**(j-L)+1)/2.
It follows that M>=4*3**L*D makes those L zeros necessary
(including the j<L no-visit case). We choose L from bit lengths,
then check this bound exactly. A zero-run scan is only a necessary
filter; all surviving candidates receive exact full-numerator checks.
"""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
import random
import re
import sys
import time
from chan import brute_visits, exact_visits, gmpy2, mpz


def batch_invert(vals, modulus):
    prefix = [mpz(1)]
    for v in vals:
        prefix.append(prefix[-1] * v % modulus)
    acc = gmpy2.invert(prefix[-1], modulus)
    out = [None] * len(vals)
    for i in range(len(vals) - 1, -1, -1):
        out[i] = acc * prefix[i] % modulus
        acc = acc * vals[i] % modulus
    return out


def fast_visits(D, H, J, P3=None, inv=None, first_only=False):
    D = mpz(D)
    M = 2 * abs(mpz(H))
    if M <= 2 * D:
        out = brute_visits(int(D), int(H), J)
        return out[:1] if first_only else out
    if P3 is None:
        P3 = mpz(3) ** J
    if M >= (P3 + 1) * D:
        return []
    if inv is None:
        inv = gmpy2.invert(M, P3)
    z = -D * inv % P3
    base3 = gmpy2.digits((z + (P3 - 1) // 2) % P3, 3)
    L = max(0, (M.bit_length() - D.bit_length() - 3) * 6309 // 10000)
    q = mpz(3) ** L
    while M >= 12 * q * D:
        L += 1
        q *= 3
    while L > 0 and M < 4 * q * D:
        L -= 1
        q //= 3
    out = []
    if L == 0:
        ranges = [range(1, J + 1)]
    else:
        ranges = []
        n = len(base3)
        for match in re.finditer('1{%d,}' % L, base3):
            ranges.append(range(n - match.end() + L, n - match.start() + 1))
    for indices in ranges:
        for j in indices:
            power = mpz(3) ** j
            t = z % power
            if 2 * t > power:
                t -= power
            if abs(D + M * t) < power * D:
                out.append(j)
                if first_only:
                    return out
    return sorted(out)


def test():
    print('pid', os.getpid(), flush=True)
    rng = random.Random(9664001)
    n = 0
    for J in (1, 2, 3, 10, 31, 100, 306):
        for _ in range(160):
            D = rng.randrange(1, 1000) * 6 + 1
            H = rng.randrange(1, 100000) * 6 + 1
            expected = brute_visits(D, H, J)
            actual = fast_visits(D, H, J)
            require('fast_channel: actual == expected', actual == expected)
            n += 1
    print('direct_checked', n, flush=True)
    for J in (7, 97, 971, 15601):
        P3 = mpz(3) ** J
        vals = [mpz(rng.getrandbits(J + 20)) * 6 + 2 for _ in range(30)]
        got = batch_invert(vals, P3)
        require(
            'fast_channel: all((x * y % P3 == 1 for x, y in zip(vals, got)))',
            all((x * y % P3 == 1 for x, y in zip(vals, got))),
        )
    J = 190537
    P3 = mpz(3) ** J
    D = (mpz(1) << 301994) - P3
    vals = [(mpz(rng.getrandbits(302000)) * 6 + 1) * 2 for _ in range(100)]
    t = time.time()
    old = [gmpy2.invert(M, P3) for M in vals]
    t_old = time.time() - t
    t = time.time()
    new = batch_invert(vals, P3)
    t_new = time.time() - t
    require('fast_channel: old == new', old == new)
    t = time.time()
    aa = [fast_visits(D, M // 2, J, P3, inv=v) for M, v in zip(vals, new)]
    t_scan = time.time() - t
    t = time.time()
    bb = [exact_visits(D, M // 2, J, P3) for M in vals]
    t_reference = time.time() - t
    require('fast_channel: aa == bb', aa == bb)
    rec = dict(
        direct_checked=n,
        batch_checks=120,
        large_checked=100,
        inversion_seconds=t_old,
        batch_seconds=t_new,
        scan_seconds=t_scan,
        reference_seconds=t_reference,
    )
    (HERE / 'fast_validation.json').write_text(json.dumps(rec, indent=1))
    print(rec, flush=True)
