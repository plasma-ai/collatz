#!/usr/bin/env python3
"""Theorem P applied to the periodic separator-code words, including the
three words the N9 certificate walk (cv_periodic_cert.py) could NOT decide
(their joint t-periods 830 / 625,556 / 1,194,218,300 BITS — 166 / 131,696 /
238,843,660 blocks — exceed any walkable range).

The point: Theorem P's certificate needs only p = ord_{m'}(2) and
g = gcd(N, p) — never the joint period.  With g = 1 the coverage
certificate fires with no digit computation at all; with the windows
containing a length-4 C-run, coverage is automatic for every g <= 4.

ord is computed exactly by factoring lambda(m') and reducing (standard
order algorithm), so no multi-hundred-million-step doubling loop is needed.

Exact integer arithmetic; stdlib only; exit 0 = green.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_periodic_t import period_data, seed_digits, check, CHECKS, FAILS
import rv_periodic_t as base

C, A, B = (4, 2), (2, 1), (3, 1)


def factorize(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def carmichael(m):
    lam = 1
    for q, e in factorize(m).items():
        if q == 2:
            lq = 1 if e == 1 else (2 if e == 2 else 2 ** (e - 2))
        else:
            lq = q ** (e - 1) * (q - 1)
        lam = lam * lq // math.gcd(lam, lq)
    return lam


def ord2(m):
    """Exact multiplicative order of 2 mod m (m odd), by reduction of
    lambda(m)."""
    lam = carmichael(m)
    order = lam
    for q in factorize(lam):
        while order % q == 0 and pow(2, order // q, m) == 1:
            order //= q
    assert pow(2, order, m) == 1
    return order


def windows(blocks):
    W = []
    pos = 0
    for d, g in blocks:
        W.extend(range(pos, pos + d))
        pos += d + g
    return W, pos


def certify(blocks, name, scan_cap=3_000_000):
    P = len(blocks)
    D, N, cP = period_data(blocks)
    m0 = 3**D - (1 << N)
    if m0 <= 0:
        print(f"  [{name}] not NT — out of Theorem P scope")
        return
    g0 = math.gcd(cP, m0)
    a, m_red = cP // g0, m0 // g0
    W, NN = windows(blocks)
    assert NN == N

    # seed identification, 3 unrolled periods (as in the sweep)
    states, _ = base.unrolled_states(blocks, 3)
    for (j, d_next, Dj, Nj, cj) in states[1:]:
        n = base.n_min_plain(Dj, Nj, cj)
        xi_mod = seed_digits(a, m_red, Nj)
        check(n == (xi_mod if xi_mod else (1 << Nj)), f"{name} seed-id j={j}")

    if m_red == 1:
        print(f"  [{name}] (D,N)=({D},{N})  seed = negative integer:"
              f" t_j != 0 for all large j  -> CERTIFIED (INT)")
        return
    p = ord2(m_red)
    g = math.gcd(N, p)
    Wg = {w % g for w in W}
    joint_blocks = (N * p // g) // N * P
    print(f"  [{name}] (D,N)=({D},{N})  m'={m_red}  p=ord={p}  g=gcd(N,p)={g}"
          f"  joint t-period ~ {joint_blocks} blocks")
    if len(Wg) == g:
        print(f"      window classes cover Z/{g}  -> CERTIFIED (COVERED):"
              f" t_j != 0 infinitely often, no digit computation needed")
        return
    if p > scan_cap:
        print(f"      coverage fails and p > scan cap {scan_cap}"
              f" -> honest SKIP (undecided here)")
        return
    q0 = a // m_red
    i0 = q0.bit_length() + 4
    L = i0 + 3 * p + 8
    X = seed_digits(a, m_red, L)
    s = bin(X)[2:][::-1]
    s += "0" * (L - len(s))
    while s[i0:i0 + p] != s[i0 + p:i0 + 2 * p]:
        i0 += p
        if i0 + 2 * p + 8 > L:
            L = i0 + 3 * p + 8
            X = seed_digits(a, m_red, L)
            s = bin(X)[2:][::-1] + "0" * 8
            s += "0" * (L - len(s))
    hit = next((i for i in range(i0, i0 + p)
                if s[i] == "1" and (i % g) in Wg), None)
    if hit is not None:
        print(f"      digit certificate: 1-digit at position {hit} in a"
              f" window class -> CERTIFIED (DIGIT): t_j != 0 i.o.")
    else:
        print(f"      !!! NONE: t_j = 0 eventually — COUNTEREXAMPLE to the"
              f" N6 lead")


def main():
    print("Theorem P on periodic separator-code words (incl. N9's three"
          " undecided):")
    certify([C, A], "(CA)^inf")
    certify([C, B], "(CB)^inf")
    certify([C, A, C, B], "(CACB)^inf")
    certify([C, A, C, C, B], "(CACCB)^inf-variant")
    # all separator words of code period 3 (fresh ground, none walked before)
    for bits in ((0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
                 (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)):
        blocks = []
        for b in bits:
            blocks.append(C)
            blocks.append(B if b else A)
        certify(blocks, f"code{''.join(map(str, bits))}^inf")
    print(f"checks={base.CHECKS} fails={len(base.FAILS)}")
    if base.FAILS:
        print("FIRST FAILS:", base.FAILS[:10])
        sys.exit(1)
    print("PASS rv_sep_periodic")


if __name__ == "__main__":
    main()
