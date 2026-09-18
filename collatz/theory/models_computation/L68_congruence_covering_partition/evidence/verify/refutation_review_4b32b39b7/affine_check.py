#!/usr/bin/env python3
"""Reviewer check of proof section 1: affine identity on all of Z and the
rho recurrence, against direct orbits (exact ints, seeded PRNG)."""
import random
random.seed(20260918)


def T(n, m, b):
    return (m * n + b) // 2 if n & 1 else n // 2


def orbit_data(n, j, m, b):
    v, a, par = n, 0, []
    for _ in range(j):
        par.append(v & 1)
        if v & 1:
            a += 1
        v = T(v, m, b)
    return v, a, par


bad_affine = bad_par = bad_rec = 0
trials = 0
for _ in range(20000):
    m, b = random.choice([(3, 1), (3, -1), (5, 1), (7, -1), (9, 3)])
    j = random.randint(1, 20)
    c = random.randint(-(1 << 24), 1 << 24)
    t = random.randint(-50, 50)
    v, a, par = orbit_data(c, j, m, b)
    v2, a2, par2 = orbit_data(c + t * (1 << j), j, m, b)
    trials += 1
    if par != par2 or a != a2:
        bad_par += 1
    if v2 != v + t * m ** a:
        bad_affine += 1
    # rho recurrence vs definition rho_j = 2^j T^j(c) - m^a c
    rho, aa, vv = 0, 0, c
    for i in range(j):
        if vv & 1:
            rho = m * rho + b * (1 << i)
            aa += 1
        vv = T(vv, m, b)
    if rho != (1 << j) * v - m ** a * c:
        bad_rec += 1
print('trials', trials, 'parity/a mismatches', bad_par,
      'affine identity mismatches', bad_affine,
      'rho recurrence mismatches', bad_rec)
# the witness (3, 5 mod 8) under (3,-1): U = 4 but no member in [1, 4]
for n in (5, 13, 21, 29):
    v, a, par = orbit_data(n, 3, 3, -1)
    print(f'(3,-1) n={n}: parities {par}, a_3={a}, T^3(n)={v}, dips: {v < n}')
v, a, _ = orbit_data(5, 3, 3, -1)
rho = 8 * v - 3 ** a * 5
print('class 5 mod 8: rho_3 =', rho, 'd =', 8 - 3 ** a,
      'U = ceil(rho/d) - 1 =', -((-rho) // (8 - 3 ** a)) - 1)
# class 2 mod 8 lies in the level-1 first-dip family and member 2 dips at 1
print('T(2) under (3,-1) =', T(2, 3, -1), '< 2:', T(2, 3, -1) < 2,
      '; class 0 mod 2: a_1 = 0, 2 > 3^0: drift-dipped at level 1')
