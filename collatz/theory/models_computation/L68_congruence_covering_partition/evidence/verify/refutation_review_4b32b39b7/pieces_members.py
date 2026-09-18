#!/usr/bin/env python3
"""Reviewer probe: do the 1,755 (3,-1) piece entries have dipping members?

A piece entry (j, c) has U = ceil(rho_j/d) - 1 >= 1.  The positive members
of the class are c, c + 2^j, ... (c >= 1 here, since c = 0 has rho = 0).
The piece {n in class : 1 <= n <= U} is nonempty iff U >= c.  Count both
ways, per level, and split by whether the class is alive through j.
"""


def affine(n, j, m, b):
    v = n
    a = 0
    for _ in range(j):
        if v & 1:
            a += 1
            v = (m * v + b) >> 1
        else:
            v >>= 1
    return a, v


def first_dip_level(c, k, m, b):
    n = c
    a = 0
    for j in range(1, k + 1):
        if n & 1:
            a += 1
            n = (m * n + b) >> 1
        else:
            n >>= 1
        if (1 << j) > m ** a:
            return j
    return 0


def ceil_div(p, q):
    return -((-p) // q)


m, b, K = 3, -1, 12
entries = []
for j in range(1, K + 1):
    two_j = 1 << j
    for c in range(two_j):
        a, v = affine(c, j, m, b)
        rho = two_j * v - m ** a * c
        d = two_j - m ** a
        if d < 0 and rho < 0:
            U = ceil_div(rho, d) - 1
            if U >= 1:
                entries.append((j, c, U, first_dip_level(c, j, m, b)))
print('entries with U >= 1:', len(entries))
with_member = [e for e in entries if e[2] >= e[1]]
print('entries with a dipping member (U >= c):', len(with_member))
print('entries with U >= 1 but no member in [1, U] (U < c):',
      len(entries) - len(with_member))
alive = [e for e in entries if e[3] == 0]
alive_member = [e for e in alive if e[2] >= e[1]]
print('entries in classes alive through j:', len(alive),
      '; of those with a dipping member:', len(alive_member))
print('alive-class entries with a dipping member (level, class, U):',
      alive_member[:20])
per = {}
for e in with_member:
    per[e[0]] = per.get(e[0], 0) + 1
print('entries with a dipping member per level:', per)
per_alive = {}
for e in alive:
    per_alive[e[0]] = per_alive.get(e[0], 0) + 1
print('alive-class entries per level:', per_alive)
# an example of U >= 1 but no member
ex = [e for e in entries if e[2] < e[1]][:5]
print('examples U < c:', ex)
# how many distinct positive integers n dip via a piece (members of some
# piece) up to 2^12 * 4, and are all of them ray-covered?
