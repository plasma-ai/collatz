#!/usr/bin/env python3
"""Weakest-joint probe for the seed_support_end_to_end_map route.

Exact integer/Fraction arithmetic only. Scope: finite identity and prefix
checks only; NO L528 conclusion. What it checks:

  [A] The Thue-Morse-coded confinement-family word (d_j = 2+eps_j, unit gaps):
      A1. cylinder digits via the I.2 seed-bit recursion, cross-checked at
          small horizon by shared-nothing brute-force least-residue search;
      A2. the I.1 deposit ledger nu = -1 - sum 2^{p_j} 3^{-D_{j+1}} reproduced
          mod 2^T by independent modular inverses (new code on a code family
          the lead's committed drivers did not run: the TM code);
      A3. word certificates: all depths in {2,3}, NT certificate
          3^{D_j} 8^j >= 2^{N_j} 9^j (also the ledger convergence bound),
          all pd times depth <= 3, max pd gap <= 3 (L528 shape at V = 3);
      A4. reach-boundary instantiation: TM is cube-free so zero-windows have
          r <= 2, hence THEOREM E's excess E'(j,r) = 3r - rho_j is bounded
          above by 6 - rho_j -> -infinity: the TM code is OUTSIDE Z'
          (measured max E' over the prefix reported);
      A5. digit-stream statistics at the horizon: #1-digits, largest 0-run
          (falsifier direction for the non-stabilization principle: a 0-run
          comparable to the horizon would be a red flag);
      A6. factor complexity p_W(n) of the coded word on a long prefix
          (evidence for the linear-complexity x exponential-height
          positioning against the band map's g4 face).

  [B] The g2-complement witness: the periodic-schedule SHAPE (4,2),(3,1)
      repeated -- depths {3,4}, gaps {1,2}: outside the unit-gap depth-{2,3}
      family AND outside THEOREM D's unit-gap scope, yet a corner word in the
      L528 shape at V = 4 (NT certificate exact, pd inventory computed), with
      the general-gap Mersenne ledger
      nu = -1 - sum (2^{g_j}-1) 2^{p_j} 3^{-D_{j+1}} verified mod 2^T.
      (Its CODE here is periodic -- so THIS witness is already L260-dead;
      it witnesses only that the complement GROUND of the census is
      non-empty at the word level, exactly as the map's g2 states.)

Exit 0 = all checks pass.
"""

from __future__ import annotations

import sys
from collections.abc import Iterable
from fractions import Fraction

# ---------- word builders ----------


def thue_morse(n: int) -> list[int]:
    """Return the first n bits of the Thue-Morse sequence."""
    return [bin(j).count('1') & 1 for j in range(n)]


def build_word_from_blocks(
    blocks: Iterable[tuple[int, int]], min_letters: int
) -> tuple[list[int], list[tuple[int, int, int, int, int]]]:
    """Build parity word and block metadata from (d, g) pairs."""
    w: list[int] = []
    meta: list[tuple[int, int, int, int, int]] = []
    # meta: (d_j, g_j, N_j, D_j, p_j) with exclusive sums
    N = D = 0
    for d, g in blocks:
        meta.append((d, g, N, D, N + d))  # p_j = N_j + d_j (first even step)
        w.extend([1] * d + [0] * g)
        N += d + g
        D += d
        if len(w) >= min_letters:
            break
    return w, meta


# ---------- cylinder digits (I.2 recursion) ----------


def seed_digits(w: list[int], T: int) -> tuple[list[int], int]:
    """Return (digits b_0..b_{T-1}, R_T) for the parity word w (len >= T)."""
    R, y, odd_count = 0, 0, 0
    digits: list[int] = []
    pow3 = [1]
    for _ in range(T + 1):
        pow3.append(pow3[-1] * 3)
    for t in range(T):
        wt = w[t]
        b = (y + wt) & 1
        digits.append(b)
        odd_next = odd_count + wt
        y = (pow3[1] ** wt * y + wt + pow3[odd_next] * b) // 2
        R += b << t
        odd_count = odd_next
    return digits, R


def brute_force_least_residue(w: list[int], t: int) -> int | None:
    """Shared-nothing search for x in [1, 2^t] whose T-orbit parity is w[0..t-1]."""
    for x in range(1, (1 << t) + 1):
        v, ok = x, True
        for k in range(t):
            if (v & 1) != w[k]:
                ok = False
                break
            v = (3 * v + 1) // 2 if (v & 1) else v // 2
        if ok:
            return x
    return None


# ---------- pd machinery ----------


def run_lengths(w: list[int]) -> list[int]:
    """Return d_k = length of the run of ones starting at k (0 at a zero)."""
    n = len(w)
    d = [0] * n
    k = n - 1
    while k >= 0:
        if w[k] == 1:
            d[k] = 1 + (d[k + 1] if k + 1 < n else 0)
        k -= 1
    return d


def pd_times(w: list[int], dmax: int, assess_to: int) -> tuple[list[int], list[int]]:
    """Compute exact pd times inside the horizon from the tail supremum bound.

    k is pd iff a_k >= a_j for all j >= k, decided exactly whenever
    a_k >= 3*dmax - 2*len(w).
    """
    n = len(w)
    d = run_lengths(w)
    a = [3 * d[k] - 2 * k for k in range(n)]
    suf = [-(10**18)] * (n + 1)
    for k in range(n - 1, -1, -1):
        suf[k] = max(a[k], suf[k + 1])
    tail_sup = 3 * dmax - 2 * n  # a_j <= 3*dmax - 2j for j >= n
    out: list[int] = []
    for k in range(assess_to):
        if a[k] < tail_sup:
            raise AssertionError('pd undecidable in horizon')
        if a[k] >= suf[k + 1]:
            out.append(k)
    return out, d


# ---------- checks ----------


def check(cond: bool, msg: str, failures: list[str]) -> None:
    """Record a failed check message and print it."""
    if not cond:
        failures.append(msg)
        print('FAIL:', msg)


def main() -> int:
    """Run all Thue-Morse confinement and complement-witness checks."""
    failures: list[str] = []

    # ===== [A] Thue-Morse-coded confinement word =====
    J = 400  # blocks
    eps = thue_morse(J)
    blocks = [(2 + e, 1) for e in eps]
    w, meta = build_word_from_blocks(blocks, 10**9)  # all J blocks
    L = len(w)  # total letters
    T = 1200  # digit horizon (tape positions)
    if L <= T + 100:
        raise AssertionError(f'word length {L} must exceed T + 100 ({T + 100})')

    # A1: digits + brute-force cross-check at t = 18
    digits, R_T = seed_digits(w, T)
    x18 = brute_force_least_residue(w, 18)
    R18 = sum(digits[t] << t for t in range(18))
    if R18 == 0:
        R18 = 1 << 18  # least positive member convention
    check(x18 == R18, f'brute-force least residue {x18} != R_18 {R18}', failures)

    # A2: I.1 deposit ledger mod 2^T by independent modular inverses
    M = 1 << T
    A = 1
    for d, _g, _N, D, p in meta:
        if p >= T:
            break
        Dj1 = D + d  # D_{j+1} = D_j + d_j
        A = (A + (pow(3, Dj1, M).__pow__(-1, M) << p)) % M
    check((R_T + A) % M == 0, 'I.1 ledger mismatch mod 2^T on TM code', failures)

    # A3: certificates
    dmax = max(b[0] for b in meta)
    check(dmax <= 3 and min(b[0] for b in meta) >= 2, 'depths out of {2,3}', failures)
    ok_nt = all(
        3 ** (D + d) * 8 ** (j + 1) >= 2 ** (N + d + g) * 9 ** (j + 1)
        for j, (d, g, N, D, _p) in enumerate(meta[:200])
    )
    check(ok_nt, 'NT certificate 3^D 8^j >= 2^N 9^j failed', failures)
    pd, dvec = pd_times(w, 3, L - 60)
    check(max(dvec[k] for k in pd) <= 3, 'a pd time of depth > 3', failures)
    gaps = [pd[i + 1] - pd[i] for i in range(len(pd) - 1)]
    check(max(gaps) <= 3, f'pd gap {max(gaps)} > 3', failures)

    # A4: reach boundary. zero-windows of the CODE eps: maximal runs of 0s.
    zruns, r = [], 0
    for e in eps:
        if e == 0:
            r += 1
        else:
            if r:
                zruns.append(r)
            r = 0
    if r:
        zruns.append(r)
    check(max(zruns) <= 2, 'TM code has a zero-run > 2 (not cube-free?)', failures)
    # E'(j,r) = 3r - rho_j <= 3r - (7/12)D_j + j ; exact rational upper bound
    best = Fraction(-(10**9))
    jj = 0
    for j, (_d, _g, _N, D, _p) in enumerate(meta):
        # window starting at block j of length r: needs eps_j..eps_{j+r-1} = 0
        rr = 0
        while j + rr < J and eps[j + rr] == 0:
            rr += 1
        if rr:
            # rho_j >= (7/12) D_j - j  (from 3^12 > 2^19)
            ub = Fraction(3 * rr) - (Fraction(7, 12) * D - j)
            if ub > best:
                best, jj = ub, j
    print(
        f"TM reach boundary: max over prefix of E'(j,r) upper bound = "
        f'{best} (= {float(best):.3f}) at block {jj}; window lengths <= 2'
    )
    check(best < 12, "E' unexpectedly large on TM code", failures)

    # A5: digit statistics
    ones = sum(digits)
    zrun = mx = 0
    for b in digits:
        zrun = zrun + 1 if b == 0 else 0
        mx = max(mx, zrun)
    print(f'TM seed digits to T={T}: ones={ones}, largest zero-run={mx}')
    check(mx < T // 4, 'suspicious near-stabilization window on TM seed', failures)

    # A6: factor complexity of the coded word (prefix of length 8000)
    P = w[:8000]
    comp = []
    for n in (1, 2, 4, 8, 12, 16, 20, 24):
        seen = set()
        for i in range(len(P) - n):
            seen.add(tuple(P[i : i + n]))
        comp.append((n, len(seen)))
    print(
        'TM-coded factor complexity p_W(n):',
        ', '.join(f'p({n})={c}' for n, c in comp),
    )
    check(all(c <= 12 * n for n, c in comp), 'complexity not visibly linear', failures)
    # rho growth: exact rational lower bound at the last block
    d, _g, _N, D, _p = meta[-1]
    rho_lb = Fraction(7, 12) * (D + d) - J
    print(
        f'TM rho_J lower bound at J={J}: {float(rho_lb):.1f} bits '
        f'(linear in J => exponential anchor height)'
    )

    # ===== [B] complement witness: blocks (4,2),(3,1) repeated =====
    JB = 240
    blocksB = [((4, 2) if j % 2 == 0 else (3, 1)) for j in range(JB)]
    wB, metaB = build_word_from_blocks(blocksB, 10**9)
    TB = 800
    _digitsB, R_TB = seed_digits(wB, TB)
    # NT certificate per period: 3^7 = 2187 > 1024 = 2^10 exact
    check(3**7 > 2**10, 'witness NT period certificate', failures)
    # pd inventory at V = 4
    pdB, dvecB = pd_times(wB, 4, len(wB) - 80)
    depthsB = sorted({dvecB[k] for k in pdB})
    check(
        len(pdB) > 100 and max(depthsB) <= 4,
        'witness not in L528 shape at V=4',
        failures,
    )
    print(
        f'witness pd times: {len(pdB)} in horizon, depths {depthsB}, '
        f'max gap {max(pdB[i + 1] - pdB[i] for i in range(len(pdB) - 1))}'
    )
    # general-gap Mersenne ledger: nu = -1 - sum (2^g - 1) 2^{p_j} 3^{-D_{j+1}}
    MB = 1 << TB
    AB = 1
    for d, g, _N, D, p in metaB:
        if p >= TB:
            break
        Dj1 = D + d
        AB = (AB + ((2**g - 1) * pow(3, Dj1, MB).__pow__(-1, MB) << p)) % MB
    check((R_TB + AB) % MB == 0, 'general-gap Mersenne ledger mismatch', failures)
    # confirm it is OUTSIDE the confinement family and THEOREM D's scope
    check(any(g >= 2 for (_d, g, *_) in metaB), 'witness gaps not >= 2', failures)
    check(any(d == 4 for (d, *_) in metaB), 'witness depths not > 3', failures)

    if failures:
        print(f'\n{len(failures)} CHECK(S) FAILED')
        return 1
    print('\nALL CHECKS PASS (finite identity/prefix checks only; no L528 conclusion)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
