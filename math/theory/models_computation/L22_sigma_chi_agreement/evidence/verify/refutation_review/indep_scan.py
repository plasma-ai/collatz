#!/usr/bin/env python3
"""Reviewer's own sigma/chi scan for L22 (no shared-package import).

For every 1 < n <= NMAX computes sigma(n) and chi(n) by a single
orbit walk with own arithmetic, and reports:
  * violations of the CLAIM: n with chi(n) <= 30 and sigma(n) != chi(n);
  * the count of n in range with chi(n) > 30 (outside the claim), and,
    informationally, whether sigma = chi holds for them too;
  * the maximum chi in range and any n hitting the step cap.
Also confirms sigma(1) is undefined and chi(1) = 2 (the excluded point).
"""

import sys
import time

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1 << 22
CAP = 5000


def sigma_chi(n):
    x = n
    coef = 1
    k = 0
    s = None
    c = None
    while (s is None or c is None) and k < CAP:
        k += 1
        if x & 1:
            coef *= 3
            x = (3 * x + 1) >> 1
        else:
            x >>= 1
        if s is None and x < n:
            s = k
        if c is None and coef < (1 << k):
            c = k
    return s, c


def main():
    t0 = time.time()
    s1, c1 = sigma_chi(1)
    print(f'n = 1: sigma = {s1} (None = undefined within cap {CAP}), chi = {c1}')
    claim_violations = []
    beyond = 0
    beyond_disagree = []
    capped = []
    max_chi = 0
    arg_max = None
    for n in range(2, NMAX + 1):
        s, c = sigma_chi(n)
        if c is None or s is None:
            capped.append(n)
            continue
        if c > max_chi:
            max_chi, arg_max = c, n
        if c <= 30:
            if s != c:
                claim_violations.append((n, s, c))
        else:
            beyond += 1
            if s != c:
                beyond_disagree.append((n, s, c))
    print(f'scanned 1 < n <= {NMAX} in {time.time() - t0:.1f}s')
    print(f'claim violations (chi <= 30, sigma != chi): {len(claim_violations)} '
          f'{claim_violations[:10]}')
    print(f'n with chi > 30 in range (outside claim): {beyond}; '
          f'of those with sigma != chi: {len(beyond_disagree)} '
          f'{beyond_disagree[:5]}')
    print(f'max chi in range: {max_chi} at n = {arg_max}')
    print(f'cap hits: {len(capped)} {capped[:5]}')
    ok = not claim_violations and not capped and s1 is None and c1 == 2
    print('INDEPENDENT SCAN', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
