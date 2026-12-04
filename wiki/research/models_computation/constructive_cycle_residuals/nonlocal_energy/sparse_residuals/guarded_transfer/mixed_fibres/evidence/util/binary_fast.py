"""Exact dual-channel visits using integer run masks and batched inverses."""

from common import HERE, ROOT, WORD, require

import json
import os
from pathlib import Path
import random
import sys
import time
from binary_channel import brute, visits as reference_visits
from fast_channel import batch_invert
from chan import gmpy2, mpz


def equal_run_starts(z, J, L):
    """Bit i is set exactly when bits i,...,i+L-1 of z are all equal."""
    require('binary_fast: 1 <= L <= J', 1 <= L <= J)
    if L == 1:
        return (mpz(1) << J) - 1
    eq = ~(z ^ z >> 1) & (mpz(1) << J - 1) - 1
    length = 1
    runs = eq
    for bit in bin(L - 1)[3:]:
        runs &= runs >> length
        length *= 2
        if bit == '1':
            runs &= eq >> length
            length += 1
    require('binary_fast: length == L - 1', length == L - 1)
    return runs & (mpz(1) << J - L + 1) - 1


def visits(D, H, J, inverse=None, first_only=False):
    D = mpz(D)
    M = 3 * abs(mpz(H))
    if M < 2 * D:
        if first_only:
            return [0]
        return brute(int(D), int(H), J)
    if M >= (D << J) + D:
        return []
    modulus = mpz(1) << J
    if inverse is None:
        inverse = gmpy2.invert(M, modulus)
    z = -D * inverse & modulus - 1
    L = max(0, M.bit_length() - D.bit_length() - 3)
    while M >= D << L + 3:
        L += 1
    while L and M < D << L + 2:
        L -= 1
    if not L:
        candidates = range(1, J + 1)
    else:
        if L > J:
            return []
        runs = equal_run_starts(z, J, L)

        def depths():
            pos = gmpy2.bit_scan1(runs)
            while pos is not None:
                yield (pos + L)
                pos = gmpy2.bit_scan1(runs, pos + 1)

        candidates = depths()
    out = []
    for j in candidates:
        P = mpz(1) << j
        t = z & P - 1
        if 2 * t >= P:
            t -= P
        if abs(D + M * t) < P * D:
            out.append(j)
            if first_only:
                return out
    return out


def test():
    print('pid', os.getpid(), flush=True)
    rng = random.Random(9665001)
    bit_tests = direct = 0
    for J in (1, 2, 3, 7, 16, 31, 100):
        for _ in range(40):
            z = mpz(rng.getrandbits(J))
            for L in {1, J, rng.randrange(1, J + 1)}:
                runs = equal_run_starts(z, J, L)
                expected = mpz(0)
                mask = (mpz(1) << L) - 1
                for i in range(J - L + 1):
                    sub = z >> i & mask
                    if sub in (0, mask):
                        expected |= mpz(1) << i
                require('binary_fast: runs == expected', runs == expected)
                bit_tests += 1
    for J in (1, 2, 3, 17, 31, 100, 306):
        for _ in range(200):
            D = 6 * rng.randrange(1, 1000) + rng.choice((1, 5))
            H = 6 * rng.randrange(1, 100000) + rng.choice((1, 5))
            got = visits(D, H, J)
            wanted = brute(D, H, J)
            require('binary_fast: got == wanted', got == wanted)
            require(
                'binary_fast: visits(D, H, J, first_only=True) == wanted[:1]',
                visits(D, H, J, first_only=True) == wanted[:1],
            )
            direct += 1
    J = 301994
    D = (mpz(1) << 301994) - mpz(3) ** 190537
    Hs = [mpz(rng.getrandbits(301990 + q % 50)) * 6 + 1 for q in range(100)]
    M = [3 * H for H in Hs]
    P = mpz(1) << J
    now = time.time()
    inv = [gmpy2.invert(m, P) for m in M]
    t_single = time.time() - now
    now = time.time()
    batched = batch_invert(M, P)
    t_batch = time.time() - now
    require('binary_fast: inv == batched', inv == batched)
    now = time.time()
    new = [visits(D, H, J, inverse=I) for H, I in zip(Hs, inv)]
    t_new = time.time() - now
    now = time.time()
    old = [reference_visits(D, H, J) for H in Hs]
    t_reference = time.time() - now
    require('binary_fast: new == old', new == old)
    result = dict(
        bit_tests=bit_tests,
        direct=direct,
        large_cases=len(Hs),
        single_inverse_seconds=t_single,
        batch_inverse_seconds=t_batch,
        mask_scan_seconds=t_new,
        reference_total_seconds=t_reference,
    )
    (HERE / 'binary_fast_validation.json').write_text(json.dumps(result, indent=1))
    print(result, flush=True)


if __name__ == '__main__':
    test()
