#!/usr/bin/env python3
"""Member-side brute force for (3,-1) pieces: for every positive n < 2^16
and level j <= 12, n 'dips off-ray at j' iff T^j(n) < n while its class
mod 2^j is not drift-dipped (2^j < 3^{a_j}).  Collect distinct
(j, n mod 2^j) pairs -- these are exactly the piece entries with a
dipping member (any nonempty piece has its least member c < 2^12).
Also: is every such n ray-covered at some level i <= 12 (class
drift-dipped and n >= floor(rho_i/d_i) + 1)?  And does any such n lie
in a class never-dipped through j?"""
m, b, K = 3, -1, 12
pairs = {}
uncovered = 0
in_alive = 0
for n in range(1, 1 << 16):
    v = n
    a = 0
    dip_levels = []
    off_ray = []
    covered = False
    first = 0
    for j in range(1, K + 1):
        if v & 1:
            a += 1
            v = (m * v + b) >> 1
        else:
            v >>= 1
        d = (1 << j) - 3 ** a
        if d > 0 and first == 0:
            first = j
        if v < n:
            if d < 0:
                off_ray.append(j)
                if first == 0:
                    in_alive += 1
            else:
                covered = True  # drift-dipped at j and n dips there
    for j in off_ray:
        key = (j, n % (1 << j))
        pairs[key] = min(pairs.get(key, n), n)
    if off_ray and not covered:
        uncovered += 1
print('distinct (level, class) pairs with an off-ray dipping member:',
      len(pairs))
print('off-ray dipping members in a class never-dipped through j:',
      in_alive)
print('off-ray dippers not ray-covered at any level <= 12:', uncovered)
per = {}
for (j, c) in pairs:
    per[j] = per.get(j, 0) + 1
print('pairs per level:', dict(sorted(per.items())))
print('pairs with least dipping member:', sorted(pairs.items())[:48])
