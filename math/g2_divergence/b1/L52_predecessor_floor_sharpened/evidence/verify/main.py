#!/usr/bin/env python3
"""Second-route check for L52 (27/64 predecessor floor): TRUE-SUP
two-sided weight enclosures for the SL certificate margins.

The primary harness certifies hypothesis (b) with one-sided LOWER
bounds w(s) <= lambda^{-t(s)}: sound for feasibility at 27/64, but
one-sided for the two frontier MUST-FAIL controls (273/640, 28/64) --
a frontier failure could in principle be an artifact of weight slack.
This route closes that gap with rigorous TWO-SIDED enclosures
lo(s) <= lambda^{-t(s)} <= hi(s) and checks each verdict against the
ADVERSE side of the enclosure:

  C1. theta = 27/64: all 6 class margins positive with lo-weights
      (feasibility survives the least favorable weights).
  C2. theta = 273/640: some class margin negative with hi-weights
      (the +3/640 frontier failure is genuine at sup weights).
  C3. theta = 28/64: all 6 class margins negative with hi-weights
      (the +1/64 frontier failure is genuine at sup weights).
  C4. Enclosure adequacy: the total enclosure-induced margin
      uncertainty per class is < 1e-4, two orders below the smallest
      decisive margin magnitude (~2.5e-3), so C1-C3 cannot flip
      inside the enclosure widths.
  C5. Teeth (negative controls): raising the normalized class value
      c_7 by 40 percent must drive a 27/64 margin negative even at
      hi-weights; the map-derived term tables must match the pinned
      certificate tables exactly (a mismatch means the class system
      itself regressed).

Independence: no import from the primary evidence/main.py. The
(s, gamma) term tables are re-derived here from the mod-9 window rule
of the raw map; the integer nth-root routine is local and every root
r is certified post hoc by r^k <= n < (r+1)^k before use.

Exact arithmetic: all enclosures are Fractions built from certified
integer roots -- lo = r/2^prec with r^q <= X*2^(q*prec) and
hi = (r+1)/2^prec with (r+1)^q > X*2^(q*prec) (X the exact rational
under the root), so lo <= X^(1/q) <= hi holds unconditionally and
each width is exactly 2^-prec. Precision: 2^-192 for untruncated
weights 3^(p/q) 2^(-ps/q); for the truncated weight 2^(-p/(16q))
(only s = 1) the root order is 16q, so precision drops to 2^-96 for
16q <= 4096 and 2^-24 beyond (exact powers at that root order and
width dominate the runtime) -- C4 proves even the coarsest width
immaterial. Floats appear only in printed diagnostics, never in a
comparison.

Runtime: ~1.5 s default, ~0.5 s --quick (quick halves the
untruncated precision to 2^-96; every check and control is
identical, C4 still holds with margin to spare). Exit 0 iff every
check passes.
"""

import argparse
import sys
from fractions import Fraction

F9 = (1, 2, 4, 5, 7, 8)
DELTA_NUM, DELTA_DEN = 1, 16

# Pinned L52 certificate data (statement of record on the claim page).
CLASS_VECTOR = {
    1: Fraction(94042664, 52399949),
    2: Fraction(86978903, 39502253),
    4: Fraction(134294724, 79196015),
    5: Fraction(128843837, 96175980),
    7: Fraction(1),
    8: Fraction(189169462, 94560881),
}
PINNED_TABLES = {
    1: [(2, 1), (4, 2), (8, 1), (10, 2)],
    2: [(1, 1), (3, 2), (7, 1), (9, 2)],
    4: [(2, 2), (6, 1), (8, 2), (12, 1)],
    5: [(3, 1), (5, 2), (9, 1), (11, 2)],
    7: [(4, 1), (6, 2), (10, 1), (12, 2)],
    8: [(1, 2), (5, 1), (7, 2), (11, 1)],
}


def derive_tables():
    """(s, gamma) term tables from the mod-9 window rule of the raw
    map: k0 the least s >= 1 with 2^s m = 1 mod 3, branch nodes at
    s_i = k0 + 2i for i < 6, gamma from 2^{s_i} m mod 9 via
    {1: 0, 4: 1, 7: 2}, fertile terms (gamma != 0) kept."""
    gamma_rule = {1: 0, 4: 1, 7: 2}
    out = {}
    for m in F9:
        k0 = 2 if m % 3 == 1 else 1
        terms = []
        for i in range(6):
            s = k0 + 2 * i
            gamma = gamma_rule[(pow(2, s, 9) * m) % 9]
            if gamma:
                terms.append((s, gamma))
        out[m] = terms
    return out


def inth_root(n, k):
    """floor(n^(1/k)) for integers n >= 0, k >= 1, by binary search
    with exact power comparisons (Newton converges only linearly at
    the wide root orders used here), certified post hoc: the returned
    r satisfies r^k <= n < (r+1)^k."""
    if n == 0:
        return 0
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)  # hi^k > n
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    assert lo ** k <= n < (lo + 1) ** k, 'root certification failed'
    return lo


def root_enclosure(num, den, k, prec):
    """(lo, hi) Fractions with lo <= (num/den)^(1/k) <= hi and
    hi - lo = 2^-prec, from one certified integer root."""
    r = inth_root(num * 2 ** (k * prec) // den, k)
    return Fraction(r, 2 ** prec), Fraction(r + 1, 2 ** prec)


def truncated(s):
    """Exact branch rule at delta = 1/16: truncate shift s iff
    3^16 >= 2^{16s - 1} (holds for s = 1 only in range)."""
    return 3 ** DELTA_DEN >= 2 ** (DELTA_DEN * s - DELTA_NUM)


def weight_enclosure(s, p, q, prec):
    """Two-sided enclosure of the true weight lambda^{-t(s)} at
    lambda = 2^(p/q): untruncated s: (3^p / 2^{ps})^(1/q);
    truncated s: (1 / 2^p)^(1/(16q))."""
    if truncated(s):
        big_q = q * DELTA_DEN
        return root_enclosure(1, 2 ** p, big_q,
                              24 if big_q > 4096 else 96)
    return root_enclosure(3 ** p, 2 ** (p * s), q, prec)


def margins(tables, vector, weights):
    """rhs_m - c_m for hypothesis (b) at each class, exact."""
    cmin = {g: min(vector[m] for m in F9 if m % 3 == g)
            for g in (1, 2)}
    return {m: sum(cmin[g] * weights[s] for s, g in terms) - vector[m]
            for m, terms in tables.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true',
                        help='halve untruncated enclosure precision')
    prec = 96 if parser.parse_args().quick else 192

    tables = derive_tables()
    assert tables == PINNED_TABLES, \
        'C5 FAIL: map-derived tables differ from pinned certificate'
    shifts = sorted({s for t in tables.values() for s, _ in t})
    cmin = {g: min(CLASS_VECTOR[m] for m in F9 if m % 3 == g)
            for g in (1, 2)}

    for p, q, label, check in (
            (27, 64, 'claimed 27/64', 'C1'),
            (273, 640, 'frontier 273/640', 'C2'),
            (28, 64, 'frontier 28/64', 'C3')):
        enc = {s: weight_enclosure(s, p, q, prec) for s in shifts}
        m_lo = margins(tables, CLASS_VECTOR,
                       {s: enc[s][0] for s in shifts})
        m_hi = margins(tables, CLASS_VECTOR,
                       {s: enc[s][1] for s in shifts})
        # C4: enclosure-induced uncertainty per class, exact
        unc = max(sum(cmin[g] * (enc[s][1] - enc[s][0])
                      for s, g in terms)
                  for terms in tables.values())
        assert unc < Fraction(1, 10 ** 4), \
            f'C4 FAIL: enclosure uncertainty {float(unc):.2e}'
        print(f'  theta={label}: margins(hi-w) '
              + ', '.join(f'm={m}:{float(m_hi[m]):+.3e}' for m in F9)
              + f'; max enclosure uncertainty {float(unc):.1e}')
        if check == 'C1':
            assert all(m_lo[m] > 0 for m in F9), \
                'C1 FAIL: 27/64 infeasible at inf weights'
        elif check == 'C2':
            assert any(m_hi[m] < 0 for m in F9), \
                'C2 FAIL: 273/640 feasible at sup weights'
        else:
            assert all(m_hi[m] < 0 for m in F9), \
                'C3 FAIL: 28/64 has a feasible class at sup weights'
        print(f'  {check} PASS ({label})')

    # C5 teeth: corrupted class vector must break 27/64 at hi-weights
    enc = {s: weight_enclosure(s, 27, 64, prec) for s in shifts}
    bad = dict(CLASS_VECTOR)
    bad[7] = Fraction(7, 5)
    m_bad = margins(tables, bad, {s: enc[s][1] for s in shifts})
    assert any(v < 0 for v in m_bad.values()), \
        'C5 FAIL: corrupted class vector still feasible (no teeth)'
    print('  C5 PASS (tables map-derived and pinned-identical; '
          'corrupted c_7 breaks a margin)')
    print('L52 second route: TRUE-SUP enclosure checks all PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
