#!/usr/bin/env python3
"""Reviewer's independent recomputation of the L13504 certificate.

Definitions (from the proof page, section 3 and 4). A phase is u in [1, 2).
Its record of length m: f_i = floor(log2(u 3^i)), advances a_i = f_(i+1) - f_i,
cap c_i = 2 if 4 u 3^i < R 2^(f_i) else 1. A word is b_0..b_(m-1) in {0,1,2}
with b_i <= c_i and b_(i+1) <= b_i + a_i - 1. Toll t = 4, 2, 1 for b = 0, 1, 2.
Chart C = sum 3^(m-1-i) 2^(A_i) t_i. E_3 counts ordered quadruples of words
with C_1 + C_2 = C_3 + C_4 modulo 3^m, E_0 those with equality of integers.

Route (differs from the frozen program, which runs a backward recursion from
the last site, starting at carry 0, over pairs or ordered labels with Python
integers):

* cells: cut points built from bit lengths, record evaluated at the cell's
  midpoint, and checked equal at the left end and at a second interior point;
* count: FORWARD recursion from site 0 to site m-1. The reviewer's own
  derivation: a quadruple satisfies the congruence iff there are integers
  H_0..H_m with H_m = 0 and 3 H_i + Delta_i = 2^(a_i) H_(i+1), and then
  H_i = -G_i / 3^(m-i) with G_i = sum_(l>=i) 3^(m-1-l) 2^(A_l - A_i) Delta_l,
  so |H_i| <= 2 sum_(l>=i) 2^(A_l-A_i) / 3^(l-i) =: Bd_i (computed exactly).
  The recursion starts from every H_0 in [-Bd_0, Bd_0] (E_3) or from H_0 = 0
  only (E_0), keeps a step only when 2^(a_i) divides 3 H_i + Delta_i, drops
  carries outside [-Bd_i, Bd_i], and counts the states with H_m = 0;
* arithmetic: numpy int64 residues modulo several primes below 2^61,
  combined by CRT; a float64 run of the same recursion (sums of nonnegative
  terms only, relative error far below 1e-9) bounds the value, and the primes
  are chosen with product above 4 times that bound, so the CRT value is exact.

Modes:
  small        forward recursion vs direct enumeration of words, m = 1..10
  cert R       every cell at m = 120 for width R (5 or 8)
  one R i      the cell of index i at m = 120 (left end, (E_0, E_3))

Usage: nice -n 19 <repository>/.venv/bin/python -I certificate_forward.py MODE
"""

from __future__ import annotations

import sys
from fractions import Fraction
from itertools import product

import numpy as np

TOLLS = (4, 2, 1)
LABEL_TUPLES = list(product(range(3), repeat=4))
DELTAS = np.array(
    [TOLLS[p] + TOLLS[q] - TOLLS[r] - TOLLS[s] for p, q, r, s in LABEL_TUPLES]
)
MAX_LABEL = np.array([max(t) for t in LABEL_TUPLES])
GROUPS = {int(d): np.flatnonzero(DELTAS == d) for d in sorted(set(DELTAS.tolist()))}


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 3.3e24."""
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    if n < 2:
        return False
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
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


PRIMES = []
_n = (1 << 61) - 1
while len(PRIMES) < 12:
    if is_prime(_n):
        PRIMES.append(_n)
    _n -= 2


def cut_points(m: int, width: int) -> list[Fraction]:
    """Return the sorted cut points u in [1, 2) of length m."""
    points = set()
    for i in range(m + 1):
        p3 = 3**i
        # 2^(-i alpha) reduced into [1, 2) is 2^ceil(log2 3^i) / 3^i
        points.add(Fraction(1 << (p3 - 1).bit_length(), p3))
        if width == 5:
            # (5/4) 2^(-i alpha) reduced into [1, 2)
            den = 4 * p3
            p = 0
            while (5 << p) < den:
                p += 1
            points.add(Fraction(5 << p, den))
    return sorted(points)


def record_at(u: Fraction, m: int, width: int) -> tuple[tuple, tuple]:
    """Return (advances, caps) of the phase u at length m, by integer bit lengths."""
    num, den = u.numerator, u.denominator
    floors = [((num * 3**i) // den).bit_length() - 1 for i in range(m + 1)]
    advances = tuple(floors[i + 1] - floors[i] for i in range(m))
    caps = tuple(
        2 if 4 * num * 3**i < (width * den) << floors[i] else 1 for i in range(m)
    )
    return advances, caps


def cell_records(m: int, width: int) -> tuple[list, bool]:
    """Return [(left end, advances, caps)] per cell and a constancy flag."""
    cuts = cut_points(m, width)
    out, constant = [], True
    for j, left in enumerate(cuts):
        right = cuts[j + 1] if j + 1 < len(cuts) else Fraction(2)
        mid = record_at((left + right) / 2, m, width)
        constant &= mid == record_at(left, m, width)
        constant &= mid == record_at(left + (right - left) / 7, m, width)
        out.append((left, *mid))
    return out, constant


def carry_bounds(advances: tuple) -> list[int]:
    """Return Bd_0..Bd_m, the exact bound on |H_i| for a valid quadruple."""
    m = len(advances)
    partial = [0]
    for a in advances:
        partial.append(partial[-1] + a)
    bounds = []
    for i in range(m):
        num = 2 * sum(
            (1 << (partial[l] - partial[i])) * 3 ** (m - 1 - l) for l in range(i, m)
        )
        bounds.append(num // 3 ** (m - 1 - i))
    bounds.append(0)
    return bounds


def label_step(arr: np.ndarray, axis: int, advance: int, cap_next: int, mods):
    """Move one word's label from site i to site i+1 along the given axis."""
    s0, s1, s2 = (np.take(arr, b, axis=axis) for b in range(3))

    def red(x):
        return x if mods is None else x % mods[(...,) + (None,) * (x.ndim - 1)]

    if advance == 1:  # b' <= b
        n2 = s2
        n1 = red(s1 + s2)
        n0 = red(n1 + s0)
    else:  # advance 2: b' <= b + 1
        n2 = red(s1 + s2)
        n0 = red(n2 + s0)
        n1 = n0
    if cap_next == 1:
        n2 = np.zeros_like(n2)
    return np.stack([n0, n1, n2], axis=axis)


def forward_count(advances, caps, bounds, mods, all_starts: bool):
    """Return per-slot totals of the forward carry recursion."""
    m = len(advances)
    dtype = np.float64 if mods is None else np.int64
    slots = 1 if mods is None else len(mods)
    b0 = bounds[0]
    state = np.zeros((slots, 2 * b0 + 1, 81), dtype)
    allowed = MAX_LABEL <= caps[0]
    if all_starts:
        state[:, :, allowed] = 1
    else:
        state[:, b0, allowed] = 1
    for i in range(m):
        a, bi, bn = advances[i], bounds[i], bounds[i + 1]
        moved = np.zeros((slots, 2 * bn + 1, 81), dtype)
        hs = np.arange(-bi, bi + 1, dtype=np.int64)
        for delta, labs in GROUPS.items():
            num = 3 * hs + delta
            ok = (num % (1 << a)) == 0
            src = hs[ok]
            dst = num[ok] >> a
            keep = np.abs(dst) <= bn
            src, dst = src[keep], dst[keep]
            if src.size:
                moved[:, (dst + bn)[:, None], labs[None, :]] = state[
                    :, (src + bi)[:, None], labs[None, :]
                ]
        if i == m - 1:
            final = moved[:, bn, :]  # H_m = 0
            if mods is None:
                return [float(final.sum())]
            return [sum(int(x) for x in final[s]) % int(mods[s]) for s in range(slots)]
        arr = moved.reshape(slots, 2 * bn + 1, 3, 3, 3, 3)
        for axis in range(2, 6):
            arr = label_step(arr, axis, a, caps[i + 1], mods)
        state = arr.reshape(slots, 2 * bn + 1, 81)
    raise AssertionError


def crt(residues: list[int], moduli: list[int]) -> int:
    """Return the CRT value in [0, product)."""
    value, prod = 0, 1
    for r, p in zip(residues, moduli, strict=True):
        t = ((r - value) * pow(prod, -1, p)) % p
        value += prod * t
        prod *= p
    return value


def exact_moments(advances, caps, want_e0: bool = True) -> tuple[int | None, int]:
    """Return (E_0, E_3) exactly, by float bound + CRT over primes."""
    bounds = carry_bounds(advances)
    approx = forward_count(advances, caps, bounds, None, True)[0]
    moduli, prod = [], 1
    for p in PRIMES:
        if prod > 4 * approx + 4:
            break
        moduli.append(p)
        prod *= p
    assert prod > 4 * approx + 4
    mods = np.array(moduli, dtype=np.int64)
    e3 = crt(forward_count(advances, caps, bounds, mods, True), moduli)
    assert abs(e3 - approx) <= 1e-9 * approx + 1, (e3, approx)
    e0 = None
    if want_e0:
        # E_0 <= E_3 < prod, so the CRT value is exact
        e0 = crt(forward_count(advances, caps, bounds, mods, False), moduli)
    return e0, e3


def words(advances, caps) -> list[tuple]:
    """Enumerate the words of a record directly."""
    m = len(advances)
    out = [(b,) for b in range(caps[0] + 1)]
    for i in range(1, m):
        out = [
            w + (b,)
            for w in out
            for b in range(min(caps[i], w[-1] + advances[i - 1] - 1) + 1)
        ]
    return out


def enumerated_moments(advances, caps) -> tuple[int, int]:
    """Return (E_0, E_3) by enumerating words and their pair sums."""
    m = len(advances)
    partial = [0]
    for a in advances:
        partial.append(partial[-1] + a)
    charts = [
        sum(3 ** (m - 1 - i) * (TOLLS[w[i]] << partial[i]) for i in range(m))
        for w in words(advances, caps)
    ]
    c = np.array(charts, dtype=np.int64)
    sums = (c[:, None] + c[None, :]).ravel()
    _, counts = np.unique(sums, return_counts=True)
    e0 = sum(int(x) ** 2 for x in counts)
    _, counts = np.unique(sums % 3**m, return_counts=True)
    e3 = sum(int(x) ** 2 for x in counts)
    return e0, e3


def mode_small() -> None:
    """Compare the forward recursion with enumeration for m = 1..10."""
    records = 0
    agree = True
    for m in range(1, 11):
        for width in (5, 8):
            cells, constant = cell_records(m, width)
            assert constant
            expected = 2 * (m + 1) if width == 5 else m + 1
            assert len(cells) == expected
            for _, adv, cap in cells:
                fwd = exact_moments(adv, cap)
                enu = enumerated_moments(adv, cap)
                if fwd != enu:
                    agree = False
                    print('MISMATCH', m, width, adv, cap, fwd, enu)
                records += 1
    print(f'small: forward recursion = enumeration on {records} records, m = 1..10:',
          agree)


def mode_cert(width: int) -> None:
    """Compute E_3 (and E_0) on every cell at m = 120."""
    m = 120
    bits = {5: 285, 8: 354}[width]
    cells, constant = cell_records(m, width)
    print(f'R = {width}: {len(cells)} cells at m = {m}; record constant on '
          f'left end, midpoint and a second interior point: {constant}')
    print(f'R = {width}: every advance in (1, 2):',
          all(set(adv) <= {1, 2} for _, adv, _ in cells))
    print(f'R = {width}: every cap 2:', all(set(cap) == {2} for _, _, cap in cells))
    print(f'R = {width}: distinct records among cells:',
          len({(adv, cap) for _, adv, cap in cells}))
    results = []
    for index, (left, adv, cap) in enumerate(cells):
        e0, e3 = exact_moments(adv, cap)
        nwords = len_words(adv, cap)
        assert nwords**2 <= e0 <= e3, index
        assert nwords**4 <= 3**m * e3, index
        results.append((e3, index, left, e0, nwords))
    e3max, imax, left, e0_at, w_at = max(results)
    e0max = max(r[3] for r in results)
    print(f'R = {width}: E_3 < 2^{bits} on every cell:',
          all(r[0] < 1 << bits for r in results))
    print(f'R = {width}: largest E_3 = {e3max}')
    print(f'R = {width}: at cell index {imax}, left end u = {left}')
    print(f'R = {width}: largest E_3 / 2^{bits} = {e3max / 2**bits:.6f}'
          f' (exact ratio > 0.947: {100 * e3max > 947 * 2**bits // 10})')
    print(f'R = {width}: largest E_3 >= 2^{bits - 1}:', e3max >= 1 << (bits - 1))
    print(f'R = {width}: log2 of largest E_3 / 120 = '
          f'{np.log2(float(e3max)) / 120:.6f}  (g_R = {bits / 120})')
    print(f'R = {width}: largest E_0 has {e0max.bit_length()} bits;'
          f' E_0 on extremal cell = {e0_at} (< E_3: {e0_at < e3max})')
    print(f'R = {width}: words on extremal cell = {w_at}; '
          f'largest word count = {max(r[4] for r in results)}')
    smallest = min(results)
    print(f'R = {width}: smallest E_3 = 2^{np.log2(float(smallest[0])):.3f}'
          f' at cell {smallest[1]}')


def len_words(advances, caps) -> int:
    """Count words by a transfer recursion over labels (Python integers)."""
    ways = [1 if b <= caps[0] else 0 for b in range(3)]
    for i in range(1, len(advances)):
        a = advances[i - 1]
        ways = [
            sum(ways[b] for b in range(3) if nb <= b + a - 1) if nb <= caps[i] else 0
            for nb in range(3)
        ]
    return sum(ways)


def main() -> int:
    """Dispatch on the mode."""
    if sys.argv[1] == 'small':
        mode_small()
    elif sys.argv[1] == 'cert':
        mode_cert(int(sys.argv[2]))
    elif sys.argv[1] == 'one':
        m = 120
        width = int(sys.argv[2])
        index = int(sys.argv[3])
        cells, _ = cell_records(m, width)
        left, adv, cap = cells[index]
        print(left, exact_moments(adv, cap))
    return 0


if __name__ == '__main__':
    sys.exit(main())
