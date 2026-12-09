#!/usr/bin/env python3
"""Machine evidence for L497 (m3 survival growth floor).

The claim: certified all-k LOWER bounds on the never-dip survivor
counts, N3(k) >= (19/10)^(k-512) and N5(k) >= (99/50)^(k-256) for
every k >= 1, by the breakpoint partition of the circle (the L+1
interval blocks are an exact superset of all windows occurring in
the driving word), shift monotonicity of the window column sums,
and one integer threshold inequality per rig. The all-k quantifier
is carried by the proof's partition argument; the legs here verify
every arithmetic input in full and the finite sweeps as consistency
data:

  leg A  partition structure: L+1 interval blocks, pairwise
         distinct, each with ones-count in {floor(L theta'),
         floor(L theta') + 1} (Sturmian balance);
  leg B  containment sweep: the word regenerated from the
         DEFINITION nu(j) = least a with m^a > 2^j by incremental
         big-integer powers (the block builder never builds the
         word), every length-L window with offset j <= J found in
         the block list;
  leg C  column sums two ways: forward DP from excess 0 per block,
         and an independent backward covector pass giving
         colsum_e for all e <= |w| at once; cross-check at e = 0,
         shift monotonicity colsum_e <= colsum_{e+1} on e < |w|,
         exact saturation colsum_{|w|} = 2^L, and strictness
         colsum_{|w|-1} < 2^L (vacuous-pass guard);
  leg D  threshold: B * den^L > num^L for B = min colsum_0 --
         full mode certifies the claim's 19/10 (m = 3, L = 512)
         and 99/50 (m = 5, L = 256); quick mode certifies 9/5 and
         97/50 at L = 64 (same mechanism, weaker corollary);
  leg E  chaining consistency: N_m(k) rebuilt locally by the L47
         excess recursion, anchored to a brute-force enumeration
         of the survival condition at k <= 14 (and, for m = 3, to
         a hard-coded known prefix), checked nondecreasing, and
         the n = 1 chaining instance N_m(1 + L) >= B checked
         against the certified B;
  leg F  mutation falsifiability: (F1) a threshold just above the
         certified one FAILS (full: 191/100 at m = 3 -- the
         certified 19/10 cannot be nudged up; quick: 15/8);
         (F2) B < 2^L (the floor sits strictly below saturation:
         the DP kills mass, the certificate is not a tautology).

Usage:
    python3 main.py           # full mode: L = 512/256, J = 10000
    python3 main.py --quick   # quick mode: L = 64, J = 1000

Exit 0 = all legs green. Deterministic; exact integer arithmetic
only, no floats (all circle comparisons are 2^a vs m^n). Measured
runtime: --quick ~0.10 s, full ~7.0 s (Python 3.13).
"""

import sys
from functools import cmp_to_key

from tools import Checker, evidence_parser

# Known prefix of the never-dip survivor counts N3(1..14), the
# published-table anchor for the local rebuild (leg E).
N3_KNOWN_PREFIX = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367, 734)

# Per-rig parameters: m, L, certified threshold, mutated threshold
# (must fail), containment sweep bound J.
RIGS_FULL = [
    (3, 512, (19, 10), (191, 100), 10000),
    (5, 256, (99, 50), (199, 100), 10000),
]
RIGS_QUICK = [
    (3, 64, (9, 5), (15, 8), 1000),
    (5, 64, (97, 50), (39, 20), 1000),
]


def floor_theta(m, d, cache):
    """floor(d * theta'), theta' = log_m 2, exact for any integer d.

    For d > 0 the largest f >= 0 with m^f <= 2^d; for d < 0 use
    -floor(-d theta') - 1 (theta' irrational, so never an integer)."""
    if d == 0:
        return 0
    if d < 0:
        return -floor_theta(m, -d, cache) - 1
    if d in cache:
        return cache[d]
    target = 1 << d
    f, p = 0, 1
    while p * m <= target:
        p *= m
        f += 1
    cache[d] = f
    return f


def cmp_points(m, d, e, cache):
    """Sign of {d theta'} - {e theta'}, exact.

    {d t} - {e t} = (d - e) t - (f(d) - f(e)); the sign is that of
    2^(d-e) vs m^n, n = f(d) - f(e), cleared of negative exponents.
    Equality of distinct indices is impossible (parity)."""
    if d == e:
        return 0
    a = d - e
    n = floor_theta(m, d, cache) - floor_theta(m, e, cache)
    lhs = (1 << a) if a >= 0 else 1
    rhs = m ** n if n >= 0 else 1
    if a < 0:
        rhs <<= -a
    if n < 0:
        lhs *= m ** (-n)
    if lhs == rhs:
        raise AssertionError(f'unexpected equality at m={m}, d={d}, e={e}')
    return -1 if lhs < rhs else 1


def interval_blocks(m, L):
    """The L+1 interval blocks of the length-L window partition.

    Breakpoints are the circle points with indices -i, i = 0..L,
    sorted by exact comparison. The block on the cell just right of
    the breakpoint with index -c has letters w_i = 1 iff the index
    y = i - 1 - c satisfies y = -1 or {y theta'} > {-theta'}."""
    cache = {}
    idx = sorted(range(-L, 1),
                 key=cmp_to_key(lambda x, y: cmp_points(m, x, y, cache)))
    blocks = []
    for c_neg in idx:
        w = tuple(
            1 if (i - 1 + c_neg == -1
                  or cmp_points(m, i - 1 + c_neg, -1, cache) > 0) else 0
            for i in range(1, L + 1))
        blocks.append(w)
    return blocks


def colsum_from_zero(block):
    """Survivors from excess 0 over the block: exact forward DP.

    Letter 0 (M_0, e -> {e, e+1}): new[e] = g[e] + g[e-1]; letter 1
    (M_1, e -> {e-1, e}): new[e] = g[e] + g[e+1], the down-child of
    excess 0 dies."""
    g = [1]
    for ch in block:
        if ch == 0:
            g = [g[0]] + [g[e] + g[e - 1] for e in range(1, len(g))] \
                + [g[-1]]
        else:
            g = [g[e] + g[e + 1] for e in range(len(g) - 1)] + [g[-1]]
    return sum(g)


def colsums_backward(block):
    """colsum_e for e = 0..|w| by the backward covector pass.

    u[e] = surviving extensions from excess e over the remaining
    letters; process letters in REVERSE from the all-ones covector:
    letter 0 gives u'[e] = u[e] + u[e+1], letter 1 gives
    u'[e] = u[e] + u[e-1] (u[-1] = 0: death). The array 0..L is
    exact for e <= |w|: such paths go up at most L - |w| times."""
    L = len(block)
    u = [1] * (L + 1)
    for ch in reversed(block):
        if ch == 0:
            u = [u[e] + (u[e + 1] if e + 1 <= L else 0)
                 for e in range(L + 1)]
        else:
            u = [u[e] + (u[e - 1] if e >= 1 else 0)
                 for e in range(L + 1)]
    return u[:sum(block) + 1]


def word_prefix(m, length):
    """s_1 .. s_length from the definition: s_j = nu(j) - nu(j-1),
    nu(j) = least a >= 0 with m^a > 2^j, by incremental powers."""
    letters = []
    a, pow_m, pow2 = 0, 1, 1
    for _ in range(1, length + 1):
        pow2 *= 2
        stepped = 0
        while pow_m <= pow2:
            a += 1
            pow_m *= m
            stepped = 1
        letters.append(stepped)
    return letters


def survivor_counts(m, kmax):
    """N_m(k) for k = 1..kmax by the excess recursion (L47): g[e] =
    number of level-j survivor words at excess e, advanced by M_0 on
    non-jump levels and M_1 (excess 0 sheds) on jump levels."""
    word = word_prefix(m, kmax)
    g = [1]
    counts = [1]
    for j in range(1, kmax):
        if word[j] == 0:
            g = [(g[e] if e < len(g) else 0)
                 + (g[e - 1] if e >= 1 else 0)
                 for e in range(len(g) + 1)]
        else:
            g = [(g[e + 1] if e + 1 < len(g) else 0) + g[e]
                 for e in range(len(g))]
        counts.append(sum(g))
    return counts


def survivors_brute(m, kmax):
    """N_m(k) for k = 1..kmax by direct enumeration of the survival
    condition: words v in {0,1}^k with m^{a_i} > 2^i for all i <= k,
    a_i the ones-count of the prefix."""
    counts = []
    live = [(0, 1, 1)]                       # (ones, m^ones, 2^i)
    for _ in range(1, kmax + 1):
        advanced = []
        for ones, pm, p2 in live:
            p2 *= 2
            if pm > p2:                      # extend by 0
                advanced.append((ones, pm, p2))
            if pm * m > p2:                  # extend by 1
                advanced.append((ones + 1, pm * m, p2))
        live = advanced
        counts.append(len(live))
    return counts


def main():
    arguments = evidence_parser(
        'Verify L497: all-k lower bounds N3(k) >= (19/10)^(k-512), '
        'N5(k) >= (99/50)^(k-256), by partition + column-sum floor.'
    ).parse_args()
    checker = Checker()
    rigs = RIGS_QUICK if arguments.quick else RIGS_FULL

    for m, L, (num, den), (mnum, mden), sweep_j in rigs:
        tag = 'm=%d L=%d' % (m, L)

        # legs A + C -- blocks, column sums two ways, monotonicity
        blocks = interval_blocks(m, L)
        checker.check('A: %s block count == L + 1' % tag,
                      len(blocks) == L + 1)
        checker.check('A: %s blocks pairwise distinct' % tag,
                      len(set(blocks)) == L + 1)
        f_L = floor_theta(m, L, {})
        checker.check(
            'A: %s ones-counts balanced in {%d, %d}' % (tag, f_L, f_L + 1),
            all(sum(w) in (f_L, f_L + 1) for w in blocks))

        sums = [colsum_from_zero(w) for w in blocks]
        mono_ok, sat_ok, strict_ok, cross_ok = True, True, True, True
        for w, s in zip(blocks, sums):
            u = colsums_backward(w)
            ones = sum(w)
            cross_ok &= u[0] == s
            mono_ok &= all(u[e] <= u[e + 1] for e in range(ones))
            sat_ok &= u[ones] == 2 ** L
            strict_ok &= u[ones - 1] < 2 ** L
        checker.check('C: %s backward covector matches forward DP '
                      'at e = 0' % tag, cross_ok)
        checker.check('C: %s shift monotonicity on e <= |w|' % tag,
                      mono_ok)
        checker.check('C: %s saturation colsum_{|w|} == 2^L' % tag,
                      sat_ok)
        checker.check('C: %s strictness at |w| - 1 (vacuous-pass '
                      'guard)' % tag, strict_ok)

        # leg B -- containment sweep from the word's definition
        word = word_prefix(m, sweep_j + L)
        block_set = set(blocks)
        checker.check(
            'B: %s every window j <= %d is an interval block'
            % (tag, sweep_j),
            all(tuple(word[j:j + L]) in block_set
                for j in range(1, sweep_j + 1)))

        # leg D -- the certified threshold
        B = min(sums)
        checker.check('D: %s B * %d^%d > %d^%d' % (tag, den, L, num, L),
                      B * den ** L > num ** L)

        # leg E -- chaining consistency against the local rebuild
        counts = survivor_counts(m, L + 1)
        brute = survivors_brute(m, 14)
        checker.check('E: %s rebuilt N_m matches brute force k <= 14'
                      % tag, counts[:14] == brute)
        if m == 3:
            checker.check('E: %s rebuilt N3 matches the known prefix'
                          % tag,
                          tuple(counts[:len(N3_KNOWN_PREFIX)])
                          == N3_KNOWN_PREFIX)
        checker.check('E: %s N_m nondecreasing through 1 + L' % tag,
                      all(counts[i] <= counts[i + 1]
                          for i in range(len(counts) - 1)))
        checker.check('E: %s chaining instance N_m(1 + L) >= B' % tag,
                      counts[L] >= B)

        # leg F -- mutation falsifiability
        checker.check(
            'F1: %s mutated threshold %d/%d FAILS' % (tag, mnum, mden),
            not (B * mden ** L > mnum ** L))
        checker.check('F2: %s B < 2^L (floor below saturation)' % tag,
                      B < 2 ** L)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
