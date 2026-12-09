#!/usr/bin/env python3
"""Evidence gate for the periodic-conductor order import (Tier 0).

Standard library, exact integers only.  Exit 0 = green.

Legs:
  (1) the display repair: for every primitive supercritical pattern of
      period 2..12 with M_pi > 1, the power form's right side exceeds the
      conductor -- 2^(Delta*S) > M_pi^L in exact integers -- hence
      ord_{M_pi}(2^S) > 2^Delta * M_pi^(Delta/S) is unsatisfiable
      (right side > M_pi > phi(M_pi) >= ord_{M_pi}(2^S)).
  (2) the 14-row calibration table re-certified from scratch: pattern
      geometry (Delta, S, F, C_pi, G, M_pi, h) recomputed; each row's
      hardcoded factorization verified by multiply-back and deterministic
      Miller-Rabin primality; ord_M(2^S) certified by power-check plus
      prime-divisor minimality; index = phi(M)/ord; the coarse minimum
      min_k 2^(k*Delta)*ceil(M/2^(k*S)) recomputed with its flag
      (T iff coarse < ord); the all-r phase-cover flag recomputed
      (r <= 1 + v3(S) suffices: ord_{M*3^r}(2) stabilizes there).
  (3) the closed form min_k 2^(k*Delta)*ceil(M/2^(k*S)) =
      2^Delta * ceil(M/2^S) on every row.
  (4) the 46075 calibration datum: coarse = 2048 > ord = 720 > 719 =
      |V_1|, and |V_2| = 10 -- each count computed two ways (direct word
      enumeration and the m-dual
      #{m >= 1 : floor(m*2^(k*S)/q) is an allowed word}), agreeing.
"""

from __future__ import annotations

import sys
from math import gcd

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)  # deterministic < 3.3e24
MAX_L = 12  # display-repair census scope


# ---------------------------------------------------------------- primitives
def is_prime(n: int) -> bool:
    """Return whether ``n`` is prime using deterministic Miller-Rabin bases."""
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factorint(n: int) -> dict[int, int]:
    """Return the prime factorization of ``n`` by trial division."""
    f: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def mult_order(a: int, n: int, phi_factors: dict[int, int]) -> int:
    """Return the multiplicative order of ``a`` modulo ``n``."""
    a %= n
    if gcd(a, n) != 1:
        raise AssertionError(f'gcd({a}, {n}) != 1')
    order = 1
    for p, e in phi_factors.items():
        order *= p**e
    for p in phi_factors:
        while order % p == 0 and pow(a, order // p, n) == 1:
            order //= p
    return order


def lcm(a: int, b: int) -> int:
    """Return the least common multiple of ``a`` and ``b``."""
    return a * b // gcd(a, b)


def v3(n: int) -> int:
    """Return the 3-adic valuation of ``n``."""
    v = 0
    while n % 3 == 0:
        v += 1
        n //= 3
    return v


def affine_numerator(pattern: tuple[int, ...]) -> int:
    """Return the affine numerator ``C_pi`` of ``pattern``."""
    c, s = 0, 0
    for d in pattern:
        s += 1 + d
        c = 3**d * c + 2**s
    return c


def least_period(pattern: tuple[int, ...]) -> int:
    """Return the least period of ``pattern``."""
    L = len(pattern)
    for p in range(1, L + 1):
        if L % p == 0 and all(pattern[i] == pattern[i % p] for i in range(L)):
            return p
    return L


def geometry(
    pattern: tuple[int, ...],
) -> tuple[int, int, int, int, int, int, int, int]:
    """Return ``(L, delta, S, 2^S, F, C, G, M)`` for ``pattern``."""
    L, delta = len(pattern), sum(pattern)
    S = L + delta
    F = 3**delta - (1 << S)
    C = affine_numerator(pattern)
    G = gcd(C, abs(F))
    return L, delta, S, 1 << S, F, C, G, abs(F) // G


def coarse_min(M: int, delta: int, S: int) -> int:
    """Return ``min_k 2^(k*delta) * ceil(M / 2^(k*S))`` in exact integers."""
    best: int | None = None
    k = 1
    while True:  # past ceil = 1 the value only grows
        val = (1 << (k * delta)) * (-(-M // (1 << (k * S))))
        if best is None or val < best:
            best = val
        if (1 << (k * S)) >= M:
            return best
        k += 1


def forced_positions(pattern: tuple[int, ...]) -> list[int]:
    """Return the forced zero-bit positions ``f_i = s_{i+1} - 1``."""
    forced: list[int] = []
    s = 0
    for d in pattern:
        s += 1 + d
        forced.append(s - 1)  # f_i = s_{i+1} - 1
    return forced


def phase_all_r(pattern: tuple[int, ...], M: int, ord2: int) -> bool:
    """Return the all-r phase-cover flag; r <= 1 + v3(S) decides every r."""
    del M
    S = len(pattern) + sum(pattern)
    forced = forced_positions(pattern)
    for r in range(0, 2 + v3(S)):
        o = ord2 if r == 0 else lcm(ord2, 2 * 3 ** (r - 1))
        g = gcd(S, o)
        if {f % g for f in forced} != set(range(g)):
            return False
    return True


# ------------------------------------------------------------------ leg (1)
def leg_display_repair() -> tuple[int, int]:
    """Verify the power-form display repair across periods 2..MAX_L."""
    checked = degenerate = 0
    for L in range(2, MAX_L + 1):
        for mask in range(1 << L):
            pat = tuple(1 + ((mask >> (L - 1 - i)) & 1) for i in range(L))
            delta = sum(pat)
            if 3**delta <= (1 << (L + delta)):
                continue  # not supercritical
            if least_period(pat) != L:
                continue  # not primitive
            M = geometry(pat)[7]
            if M == 1:
                degenerate += 1
                continue
            S = L + delta
            if (1 << (delta * S)) <= M**L:
                raise AssertionError((pat, 'power form satisfiable'))
            checked += 1
    return checked, degenerate


# ------------------------------------------------------- legs (2) & (3): rows
Row = tuple[int, str, int, int, dict[int, int], int, int, int, bool, bool]

# (M, pattern, h, G, {p: e}, ord_M(2^S), index, coarse, coarse<ord?, phase-all-r)
ROWS: list[Row] = [
    (7153, '1122222', 1, 1, {23: 1, 311: 1}, 1705, 4, 4096, False, True),
    (46075, '122222', 1, 1, {5: 2, 19: 1, 97: 1}, 720, 48, 2048, False, True),
    (
        84095,
        '11222222',
        2,
        7,
        {5: 1, 11: 2, 139: 1},
        690,
        88,
        16384,
        False,
        False,
    ),
    (
        588665,
        '12122222',
        2,
        1,
        {5: 1, 7: 1, 11: 2, 139: 1},
        690,
        528,
        16384,
        False,
        False,
    ),
    (
        57646027,
        '11122222222122',
        2,
        131,
        {23: 1, 311: 1, 8059: 1},
        2289815,
        24,
        16777216,
        False,
        True,
    ),
    (
        88519643,
        '11122222222',
        1,
        1,
        {193: 1, 458651: 1},
        146768,
        600,
        524288,
        False,
        False,
    ),
    (
        328331719,
        '11122122222222',
        2,
        23,
        {131: 1, 311: 1, 8059: 1},
        2706145,
        120,
        16777216,
        False,
        True,
    ),
    (
        2840238085,
        '122212222222',
        2,
        5,
        {5: 1, 19: 1, 97: 1, 308219: 1},
        11095848,
        192,
        4194304,
        True,
        True,
    ),
    (
        14201190425,
        '112222222222',
        2,
        1,
        {5: 2, 19: 1, 97: 1, 308219: 1},
        55479240,
        192,
        4194304,
        True,
        True,
    ),
    (
        52910671703,
        '112222222222212',
        3,
        61,
        {3037: 1, 3299: 1, 5281: 1},
        16687880,
        3168,
        134217728,
        False,
        False,
    ),
    (
        342842572777,
        '111122222222222',
        1,
        1,
        {313249: 1, 1094473: 1},
        274712472,
        1248,
        67108864,
        True,
        True,
    ),
    (
        572410702499,
        '1222222222222',
        1,
        1,
        {37: 1, 47: 1, 167: 1, 1971023: 1},
        1782322578,
        304,
        100663296,
        True,
        False,
    ),
    (
        3227550973883,
        '111222222222222',
        3,
        1,
        {61: 1, 3037: 1, 3299: 1, 5281: 1},
        16687880,
        190080,
        134217728,
        False,
        False,
    ),
    (
        51038191320467,
        '122222222222222',
        1,
        1,
        {13: 1, 71: 1, 55295981929: 1},
        21992720085,
        2112,
        1610612736,
        True,
        False,
    ),
]


def check_row(row: Row) -> None:
    """Re-certify geometry, factorization, order, coarse minimum, and phase flag."""
    M, pat_s, h, G, factors, ordB, index, coarse, fires, phase = row
    pattern = tuple(int(c) for c in pat_s)
    L, delta, S, _B, F, _C, Gc, Mc = geometry(pattern)
    if not (F > 0 and least_period(pattern) == L):
        raise AssertionError((M, 'pattern geometry'))
    if not (Gc == G and Mc == M and gcd(delta, S) == h):
        raise AssertionError((M, 'G/M/h mismatch'))
    # factorization: multiply back + deterministic Miller-Rabin
    n = 1
    for p, e in factors.items():
        if not is_prime(p):
            raise AssertionError((M, p, 'factor not prime'))
        n *= p**e
    if n != M:
        raise AssertionError((M, 'factorization does not multiply back'))
    # order certificate: power check + prime-divisor minimality
    b = pow(2, S, M)
    if pow(b, ordB, M) != 1:
        raise AssertionError((M, 'order power check'))
    for p in factorint(ordB):
        if pow(b, ordB // p, M) == 1:
            raise AssertionError((M, p, 'order not minimal'))
    # index = phi(M)/ord from the verified factorization
    phi = 1
    for p, e in factors.items():
        phi *= (p - 1) * p ** (e - 1)
    if not (phi % ordB == 0 and phi // ordB == index):
        raise AssertionError((M, 'index mismatch'))
    # coarse minimum + flag (leg 2), and the k = 1 closed form (leg 3)
    cm = coarse_min(M, delta, S)
    if cm != coarse:
        raise AssertionError((M, 'coarse minimum mismatch'))
    if cm != (1 << delta) * (-(-M // (1 << S))):
        raise AssertionError((M, 'closed form broken'))
    if (cm < ordB) != fires:
        raise AssertionError((M, 'criterion flag mismatch'))
    # all-r phase-cover flag
    phi_factors: dict[int, int] = {}
    for p, e in factors.items():
        for pp, ee in factorint(p - 1).items():
            phi_factors[pp] = phi_factors.get(pp, 0) + ee
        if e > 1:
            phi_factors[p] = phi_factors.get(p, 0) + e - 1
    ord2 = mult_order(2, M, phi_factors)
    if phase_all_r(pattern, M, ord2) != phase:
        raise AssertionError((M, 'phase flag mismatch'))


# ------------------------------------------------------------------ leg (4)
def leg_datum() -> None:
    """Verify the 46075 calibration datum by direct enumeration and m-dual."""
    pattern = (1, 2, 2, 2, 2, 2)
    _L, delta, S, B, _F, _C, _G, M = geometry(pattern)
    if (M, delta, S) != (46075, 11, 17):
        raise AssertionError(f'unexpected datum geometry {(M, delta, S)}')
    mask = sum(1 << f for f in forced_positions(pattern))
    words = [w for w in range(B) if w & mask == 0]
    if len(words) != 1 << delta:
        raise AssertionError('window size')
    # k = 1: direct word enumeration vs the m-dual
    v1_direct = sum(1 for a in words if 0 < (-M * a) % B < M)
    v1_dual = sum(1 for m in range(1, M) if (m * B // M) & mask == 0)
    if not (v1_direct == v1_dual == 719):
        raise AssertionError((v1_direct, v1_dual))
    # k = 2: direct two-word enumeration vs the m-dual
    B2, mask2 = B * B, mask | (mask << S)
    v2_direct = 0
    for a0 in words:
        base = (-M * a0) % B2
        for a1 in words:
            n = (base - ((M * a1) << S)) % B2
            if 0 < n < M:
                v2_direct += 1
    v2_dual = sum(1 for m in range(1, M) if (m * B2 // M) & mask2 == 0)
    if not (v2_direct == v2_dual == 10):
        raise AssertionError((v2_direct, v2_dual))
    # the datum's shape: coarse fails, the exact one-digit count succeeds
    ordB = next(r[5] for r in ROWS if r[0] == M)
    if not (coarse_min(M, delta, S) == 2048 > ordB == 720 > v1_direct):
        raise AssertionError('46075 datum ordering failed')


def main() -> int:
    """Run all four periodic-conductor order import evidence legs."""
    checked, degenerate = leg_display_repair()
    if (checked, degenerate) != (689, 0):
        raise AssertionError((checked, degenerate))
    print(
        f'PASS leg 1 (display repair): 2^(Delta*S) > M_pi^L at all '
        f'{checked} primitive supercritical patterns of periods 2..12 '
        f'with M_pi > 1 -- the power-form right side exceeds '
        f'M_pi > phi(M_pi) >= ord everywhere'
    )
    for row in ROWS:
        check_row(row)
    print(
        f'PASS leg 2 (calibration table): {len(ROWS)} rows -- '
        f'factorizations (multiply-back + Miller-Rabin), orders '
        f'(power check + prime-divisor minimality), indices, coarse '
        f'minima + flags, all-r phase flags all certified'
    )
    print(
        'PASS leg 3 (closed form): min_k 2^(k*Delta)*ceil(M/2^(k*S)) = '
        '2^Delta*ceil(M/2^S) on every row'
    )
    leg_datum()
    print(
        'PASS leg 4 (46075 datum): coarse 2048 > ord 720 > |V_1| = 719, '
        '|V_2| = 10; direct enumeration == m-dual at k = 1 and k = 2'
    )
    print('periodic-conductor order import evidence: ALL LEGS GREEN')
    return 0


if __name__ == '__main__':
    sys.exit(main())
