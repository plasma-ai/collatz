"""Exact forward (two-division) channel orbit and author first tests."""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
import random
import re
import sys
import time
from chan import channels, gmpy2, mpz, stream
from screen_fast import compose


def brute(D, H, J, p=3):
    M = p * abs(H)
    h = D % M
    h = h - M if 2 * h > M else h
    out = []
    inverse = pow(2, -1, M)
    for j in range(J + 1):
        if 0 < abs(h) < D:
            out.append(j)
        h = h * inverse % M
        if 2 * h > M:
            h -= M
    return out


def complete_orbit(D, H, base, p):
    M = p * abs(H)
    h = D % M
    h = h - M if 2 * h > M else h
    out = []
    seen = set()
    inverse = pow(base, -1, M)
    while h not in seen:
        seen.add(h)
        out.append(h)
        h = h * inverse % M
        if 2 * h > M:
            h -= M
    require('binary_channel: h == out[0]', h == out[0])
    return out


def visits(D, H, J, first_only=False):
    D = mpz(D)
    M = 3 * abs(mpz(H))
    if M < 2 * D:
        if first_only:
            return [0]
        return brute(int(D), int(H), J)
    if M >= ((mpz(1) << J) + 1) * D:
        return []
    modulus = mpz(1) << J
    z = -D * gmpy2.invert(M, modulus) % modulus
    L = max(0, M.bit_length() - D.bit_length() - 3)
    while M >= D << L + 3:
        L += 1
    while L and M < D << L + 2:
        L -= 1
    bitstring = gmpy2.digits(z, 2).zfill(J)
    if L == 0:
        ranges = [range(1, J + 1)]
    else:
        ranges = []
        for match in re.finditer('0{%d,}|1{%d,}' % (L, L), bitstring):
            ranges.append(range(J - match.end() + L, J - match.start() + 1))
    out = []
    for indices in ranges:
        for j in indices:
            modulus_j = mpz(1) << j
            t = z & modulus_j - 1
            if 2 * t >= modulus_j:
                t -= modulus_j
            if abs(D + M * t) < modulus_j * D:
                out.append(j)
                if first_only:
                    return out
    return sorted(out)


def test():
    rng = random.Random(9664002)
    checked = 0
    for J in (1, 2, 3, 17, 31, 100, 306):
        for _ in range(160):
            D = 6 * rng.randrange(1, 1000) + 1
            H = 6 * rng.randrange(1, 100000) + 1
            got = visits(D, H, J)
            expected = brute(D, H, J)
            require('binary_channel: got == expected', got == expected)
            checked += 1
    rows = []
    for N in (151, 871):
        D = mpz(5)
        rec = dict(N=N, D=5, channels=[])
        for eps, H, b, s in channels(mpz(N), D):
            for base, p in ((3, 2), (2, 3)):
                orbit = complete_orbit(5, int(H), base, p)
                rec['channels'].append(
                    dict(
                        eps=eps,
                        H=int(H),
                        base=base,
                        min_abs=min(map(abs, orbit)),
                        period=len(orbit),
                        orbit=orbit,
                    )
                )
                if N == 871:
                    require(
                        'binary_channel: min(map(abs, orbit)) == 5',
                        min(map(abs, orbit)) == 5,
                    )
        rows.append(rec)
    require(
        "binary_channel: rows[0]['channels'][3]['min_abs'] == 1",
        rows[0]['channels'][3]['min_abs'] == 1,
    )
    for H in (73, 433):
        for base in (2, 3):
            subgroup = []
            v = 1
            while v not in subgroup:
                subgroup.append(v)
                v = v * base % H
            require(
                'binary_channel: v == 1 and 5 not in subgroup and (H - 5 not in subgroup)',
                v == 1 and 5 not in subgroup and (H - 5 not in subgroup),
            )
    (HERE / 'binary_validation.json').write_text(
        json.dumps(dict(direct=checked, points=rows), indent=1)
    )
    print(
        'validated_binary',
        checked,
        'points',
        [(r['N'], [(x['base'], x['min_abs']) for x in r['channels']]) for r in rows],
        flush=True,
    )
