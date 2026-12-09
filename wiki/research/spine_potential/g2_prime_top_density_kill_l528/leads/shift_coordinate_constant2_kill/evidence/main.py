#!/usr/bin/env python3
"""Evidence leg for the shift-coordinate lead and the constant-2 all-odd kill.

Re-run (stdlib only, exact integers):
    python3 main.py

Checks, asserted in order (exit 0 == all green):
  U   (U0)-(U3): the shift coordinate u_N = -A_N/P_{N+1} reproduces j, the
      canonical b, the parity read (bits 2/3 = availability), and the renewal
      u' = (u >> e) - 3^{-D''}, on a fresh 300-letter word at 1536-bit
      precision, against the definitional carry recurrence.
  C1  reverse construction: 12 random elements of C(M) = 8*3^-M + 2K sustain
      240 pure-depth-2 all-odd hops each.
  C2  the traveling fixed point 8*3^-M is self-similar for 300 hops.
  C3  the capital digit formula equals honest iteration on 300 random even
      states and on the odd-b states of the test word.
  T   theorem legs: -1 = 8^(3^(v-2)) mod 3^v and coset half-interval
      exclusion for v = 2..9; tail numerators trace the <8>-coset; the
      v = 0 integer tails fail the digit window.
  F   ledger refutation datum: some depth-1 move gains kappa >= 3 (the
      gamma <= 2 ledger is dead); every depth-2 move spends exactly 1.
  G   bridge probe: 3^7 - 2^11 = 139, and -1 lies in <2^11> mod 139 and
      mod 139*3^4.
"""

from __future__ import annotations

import random

K = 1536
MASK = (1 << K) - 1


def inv3(M: int, bits: int = K) -> int:
    """Return ``3^(-M) mod 2^bits``."""
    return pow(pow(3, M, 1 << bits), -1, 1 << bits)


def canonical_b(C: int, D: int, H: int) -> int:
    """Return the canonical residue ``b in [1, 3^D]`` for ``(C, D, H)``."""
    P = 3**D
    b = (C * pow(1 << H, -1, P)) % P
    return b if b else P


def pure2(u: int, M: int, bits: int) -> tuple[int, int, int]:
    """Apply one pure depth-2 shift-coordinate renewal step."""
    return ((u >> 3) - inv3(M + 2, bits)) & ((1 << (bits - 3)) - 1), M + 2, bits - 3


def kappa_iter(u: int, M: int, bits: int, cap: int) -> int:
    """Count consecutive pure depth-2 all-odd hops by direct iteration."""
    k = 0
    while k < cap and bits >= 5:
        if (u >> 3) & 1 == 0:
            return k
        u, M, bits = pure2(u, M, bits)
        k += 1
    return k


def kappa_digits(u: int, M: int, bits: int, cap: int) -> int:
    """Count consecutive pure depth-2 all-odd hops via the capital digit formula."""
    y = (u - 8 * inv3(M, bits)) & ((1 << bits) - 1)
    if y & 1 != 0:
        raise AssertionError(f'expected even y, got odd y={y}')
    half = y >> 1
    k = 0
    while k < cap and 3 * (k + 1) <= bits - 1:
        if (half >> (3 * k)) & 7 > 3:
            return k
        k += 1
    return k


rng = random.Random(41120260730)

# --- U: the shift coordinate against the carry recurrence -------------------
w = [rng.choice((1, 2)) for _ in range(300)]
D, H, C = w[0], 1 + w[1], 1
d = w[1]
b = canonical_b(C, D, H)
u_prev: int | None = None
e_prev: int | None = None
odd_states: list[tuple[int, int]] = []
n_checks = 0
for i in range(2, len(w)):
    dn = w[i]
    e = 1 + dn
    A = 3**d * b + 1
    Pp = 3 ** (D + d)
    u = (-A * pow(Pp, -1, 1 << K)) & MASK
    if (u & 1 == 0) != (b % 2 == 1):  # U0
        raise AssertionError(f'U0 failed at hop {i}')
    j = u % (1 << e)
    if j != (-A * pow(Pp, -1, 1 << e)) % (1 << e):  # U1 (j)
        raise AssertionError(f'U1 (j) failed at hop {i}')
    D2, H2, C2 = D + d, H + 1 + dn, 3**d * C + (1 << H)
    b2 = canonical_b(C2, D2, H2)
    if b2 != (A + j * Pp) >> e:  # U1 (b)
        raise AssertionError(f'U1 (b) failed at hop {i}')
    if ((u >> e) & 1) != b2 % 2:  # U2
        raise AssertionError(f'U2 failed at hop {i}')
    if u_prev is not None and e_prev is not None:
        pred = ((u_prev >> e_prev) - inv3(D2)) & MASK
        if (pred ^ u) & ((1 << (K - e_prev)) - 1) != 0:  # U3
            raise AssertionError(f'U3 failed at hop {i}')
    if b % 2 == 1:
        odd_states.append((u, D + d))
    u_prev, e_prev = u, e
    D, H, C, d, b = D2, H2, C2, dn, b2
    n_checks += 1
print(f'U: {n_checks} hops, (U0)-(U3) all held; {len(odd_states)} odd states')

# --- C1/C2/C3 ----------------------------------------------------------------
for t in range(12):
    s = 240
    sigma = sum(rng.choice((0, 1, 2, 3)) << (3 * k) for k in range(s))
    M = 60 + t
    u0 = (8 * inv3(M) + 2 * sigma) & MASK
    if kappa_iter(u0, M, K, s) < s:
        raise AssertionError(f'C1 failed for t={t}')
print('C1: 12/12 constructed C(M) elements sustained 240 pure-2 hops')

u, M, bits = 8 * inv3(77) & MASK, 77, K
for _ in range(300):
    if (u >> 3) & 1 != 1:
        raise AssertionError('C2 parity check failed')
    u, M, bits = pure2(u, M, bits)
    if u != (8 * inv3(M, bits)) & ((1 << bits) - 1):
        raise AssertionError('C2 fixed point self-similarity failed')
print('C2: fixed point 8*3^-M self-similar for 300 hops')

for _ in range(300):
    u0 = rng.getrandbits(K - 1) << 1
    M = rng.randrange(20, 3000)
    if kappa_iter(u0, M, K, 100) != kappa_digits(u0, M, K, 100):
        raise AssertionError('C3 random kappa mismatch')
kmax = 0
for u0, M in odd_states:
    ki = kappa_iter(u0, M, K, 100)
    if ki != kappa_digits(u0, M, K, 100):
        raise AssertionError('C3 orbit kappa mismatch')
    kmax = max(kmax, ki)
print(
    f'C3: capital formula == iteration (300 random + {len(odd_states)} orbit '
    f'states; orbit kappa max {kmax})'
)

# --- T: theorem legs ---------------------------------------------------------
for v in range(2, 10):
    mod = 3**v
    if pow(8, 3 ** (v - 2), mod) != mod - 1:
        raise AssertionError(f'T: -1 power check failed at v={v}')
    g, x = [], 1
    while True:
        g.append(x)
        x = x * 8 % mod
        if x == 1:
            break
    if len(g) != 2 * 3 ** (v - 2):
        raise AssertionError(f'T: subgroup size mismatch at v={v}')
    for m in (1, 2, 4):
        coset = {m * y % mod for y in g}
        if not all(mod - z in coset for z in coset):
            raise AssertionError(f'T: coset symmetry failed at v={v}, m={m}')
        if not any(z > mod // 2 for z in coset):
            raise AssertionError(f'T: coset half-interval failed at v={v}, m={m}')
v, c0 = 5, 133  # gcd(133,3)=1: tail numerators trace the coset
mod, c = 3**v, 133
for k in range(20):
    if c != c0 * pow(8, -k, mod) % mod:
        raise AssertionError(f'T: tail numerator coset mismatch at k={k}')
    d0 = (-c * pow(mod, -1, 8)) % 8
    c = (c + d0 * mod) >> 3
neg = (-5) & ((1 << 64) - 1)  # v=0 negative-integer tails: digits all 7
if not all((neg >> (3 * k)) & 7 > 3 for k in range(3, 20)):
    raise AssertionError('T: negative-integer tail digit check failed')
print(
    'T: -1 in <8> mod 3^v, coset symmetry+exclusion (v=2..9), tail coset, '
    'negative-integer tail digits > 3'
)

# --- F: ledger refutation datum ----------------------------------------------
jump3 = spend_ok = 0
for u0, M in odd_states:
    k0 = kappa_iter(u0, M, K, 120)
    if k0 >= 120:
        continue
    if (u0 >> 2) & 1:
        u1 = ((u0 >> 2) - inv3(M + 1)) & ((1 << (K - 2)) - 1)
        if kappa_iter(u1, M + 1, K - 2, 120) - k0 >= 3:
            jump3 += 1
    if k0 >= 1:
        u2, M2, b2 = pure2(u0, M, K)
        if kappa_iter(u2, M2, b2, 120) != k0 - 1:
            raise AssertionError('F: depth-2 spend did not equal -1')
        spend_ok += 1
if jump3 < 1:
    raise AssertionError('F: expected at least one depth-1 kappa jump >= +3')
print(
    f'F: depth-2 spend exactly -1 on {spend_ok} states; depth-1 kappa jumps '
    f'>= +3 observed on {jump3} states (gamma<=2 ledger refuted)'
)

# --- G: bridge probe -----------------------------------------------------------
cond = 3**7 - 2**11
if cond != 139:
    raise AssertionError(f'unexpected conductor: {cond}')
for mod in (139, 139 * 81):
    x, t, found = pow(2, 11, mod), 1, False
    y = x
    while True:
        if y == mod - 1:
            found = True
        if y == 1:
            break
        y = y * x % mod
        t += 1
    if not found:
        raise AssertionError(mod)
print('G: -1 in <2^11> mod 139 and mod 139*3^4 (the (2,2,2,1) bridge probe)')

print('EVIDENCE PASS: all assertions held')
