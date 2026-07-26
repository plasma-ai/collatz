#!/usr/bin/env python3
"""Machine evidence for L47 (survival Sturmian cocycle).

The claim identifies the never-dip survival census of the shortcut
cousin family T_{m,b} as a two-matrix integer cocycle driven by the
Sturmian word of nu_m(j) = least a with m^a > 2^j. All legs use exact
integer arithmetic only; no floats, no randomness.

  leg A  nu certificate: for m in {3, 5} and every level j <= K, the
         two-sided integer test 2^j < m^{nu(j)} and m^{nu(j)-1} <= 2^j
         (membership + minimality); s_j in {0, 1}; s_j = 1 iff a power
         of m lies in (2^{j-1}, 2^j), and that power is unique;
  leg B  the cocycle: iterate g_{j+1} = M_{s_{j+1}} g_j from
         g_1 = (1,) with every statement-(iv) identity asserted per
         level -- sum identity N(j+1) = 2N(j) - [s=1] g_j(0), top
         entry 1, support width j - nu(j) + 1;
  leg C  independent second DP: A_j(a) = # length-j surviving words
         with a ones, recursion A_{j+1}(a) = [a >= nu(j+1)] *
         (A_j(a) + A_j(a-1)) -- carries (level, ones-count), no excess
         coordinate; requires N and the full vector to match the
         cocycle at every level (g_j(e) = A_j(nu(j) + e));
  leg D  semantic class sweep: for each rig (m, b) in {3, 5} x
         {+1, -1}, every residue class s mod 2^KSEM, iterating the
         ACTUAL map T_{m,b} on the representative s + 2^KSEM and
         testing m^{a_j} > 2^j directly; the per-level never-dip
         class counts must equal N_m(j) * 2^(KSEM-j) for every
         j <= KSEM (a class mod 2^KSEM survives through level j iff
         its length-j prefix word does) -- all four rigs, so
         b-independence of the count is realized semantically, and
         the encoding bridge is exercised against the map itself;
  leg E  mutation falsifiability: (E1) swapping M_0 <-> M_1 at one
         jump level must break reproduction against leg C; (E2) an
         index-shifted nu (nu'(j) = nu(j-1), the off-by-one in j)
         must change the counts. Both mutations are required to be
         DETECTED (zero surviving mutants). The tempting third
         mutation -- ">= in place of >" in the nu test -- is
         provably a no-op (m^a = 2^j is impossible), and leg A
         asserts that equivalence as a positive check.

Usage:
    python3 main.py           # full mode:  K = 40, KSEM = 18
    python3 main.py --quick   # quick mode: K = 40, KSEM = 12

Exit 0 = all legs green. Measured runtime: --quick ~0.1 s, full
~0.8 s (Python 3.13; the sweep dominates -- most classes dip early,
so the per-class loop exits fast).
"""

import sys

from tools import Checker, evidence_parser, t_step

MULTIPLIERS = (3, 5)
RIGS = ((3, 1), (3, -1), (5, 1), (5, -1))


def nu_table(m, k):
    """nu_m(1..k) by direct power loop: least a with m^a > 2^j."""
    nu = [None]  # 1-indexed
    a, mpow = 0, 1
    for j in range(1, k + 1):
        while mpow <= (1 << j):
            a += 1
            mpow *= m
        nu.append(a)
    return nu


def cocycle(nu, k):
    """Excess vectors g_1..g_k as tuples; g_1 = (1,)."""
    vectors = [None, (1,)]
    for j in range(1, k):
        g = vectors[j]
        s = nu[j + 1] - nu[j]
        if s == 0:  # g'(e) = g(e) + g(e-1)
            new = tuple((g[e] if e < len(g) else 0)
                        + (g[e - 1] if 0 <= e - 1 < len(g) else 0)
                        for e in range(len(g) + 1))
        else:  # g'(e) = g(e+1) + g(e)
            new = tuple((g[e + 1] if e + 1 < len(g) else 0)
                        + (g[e] if e < len(g) else 0)
                        for e in range(len(g)))
        vectors.append(tuple(new))
    return vectors


def ones_count_dp(nu, k):
    """Independent DP: A_j maps ones-count a -> surviving word count."""
    tables = [None, {1: 1} if nu[1] <= 1 else {}]
    for j in range(1, k):
        prev, new = tables[j], {}
        for a, cnt in prev.items():
            for x in (0, 1):
                if a + x >= nu[j + 1]:
                    new[a + x] = new.get(a + x, 0) + cnt
        tables.append(new)
    return tables


def semantic_counts(m, b, k):
    """Never-dip counts at levels 1..k from the actual map T_{m,b}."""
    counts = [0] * (k + 1)
    for s in range(1 << k):
        n = s + (1 << k)  # positive representative of the class
        mpow = 1
        for j in range(1, k + 1):
            if n % 2 == 1:
                mpow *= m
            n = t_step(n, m=m, b=b)
            if mpow <= (1 << j):
                break
            counts[j] += 1
    return counts


arguments = evidence_parser(
    'Verify L47: the never-dip survival census of T_{m,b} is the '
    'two-matrix Sturmian-driven cocycle, with encoding bridge and '
    'per-level identities.').parse_args()
K = 40
KSEM = 12 if arguments.quick else 18
checker = Checker()

for m in MULTIPLIERS:
    nu = nu_table(m, K)

    # leg A: nu certificate and driving-word dichotomy
    ok_cert = all(
        (1 << j) < m ** nu[j] and (nu[j] == 0 or m ** (nu[j] - 1) <= (1 << j))
        for j in range(1, K + 1))
    checker.check(f'A: m={m}: two-sided nu certificate at every j <= {K}',
                  ok_cert and nu[1] == 1)
    steps = [nu[j] - nu[j - 1] for j in range(2, K + 1)]
    powers_in = [sum(1 for a in range(1, 2 * K)
                     if (1 << (j - 1)) < m ** a < (1 << j))
                 for j in range(2, K + 1)]
    checker.check(f'A: m={m}: s_j in {{0,1}}; s_j = 1 iff a unique power '
                  f'of m lies in (2^(j-1), 2^j)',
                  all(s in (0, 1) for s in steps)
                  and all((s == 1) == (p == 1) and p <= 1
                          for s, p in zip(steps, powers_in)))
    ge_nu = [0]
    a, mpow = 0, 1
    for j in range(1, K + 1):
        while mpow < (1 << j):  # least a with m^a >= 2^j
            a += 1
            mpow *= m
        ge_nu.append(a)
    checker.check(f'A: m={m}: boundary never collides (>= and > give '
                  f'the same nu at every j <= {K})', ge_nu[1:] == nu[1:])

    # leg B: cocycle with per-level (iv) identities
    g = cocycle(nu, K)
    counts = [None] + [sum(v) for v in g[1:]]
    ok_sum = all(
        counts[j + 1] == 2 * counts[j]
        - ((nu[j + 1] - nu[j]) and (g[j][0] if g[j] else 0))
        for j in range(1, K))
    checker.check(f'B: m={m}: sum identity N(j+1) = 2N(j) - [s=1] g_j(0)',
                  ok_sum)
    checker.check(f'B: m={m}: top entry 1 and support width j - nu(j) + 1',
                  all(g[j][-1] == 1 and len(g[j]) == j - nu[j] + 1
                      and all(v >= 0 for v in g[j])
                      for j in range(1, K + 1)))

    # leg C: independent (level, ones-count) DP matches the cocycle
    dp = ones_count_dp(nu, K)
    ok_vec = all(
        {nu[j] + e: v for e, v in enumerate(g[j]) if v} ==
        {a: c for a, c in dp[j].items() if c}
        for j in range(1, K + 1))
    checker.check(f'C: m={m}: ones-count DP == cocycle (full vector, '
                  f'every j <= {K})', ok_vec)

    # leg E2: index-shifted nu mutation must change the counts
    bad_nu = [None, 0] + list(nu[1:-1])  # nu'(j) = nu(j-1), nu'(1) = 0
    bad_counts = [None] + [sum(v) for v in cocycle(bad_nu, K)[1:]]
    checker.check(f'E2: m={m}: index-shifted nu mutation is detected',
                  bad_counts[1:] != counts[1:])

    # leg E1: swapped matrix at the first jump level must be detected
    jump = next(j for j in range(2, K + 1) if nu[j] - nu[j - 1] == 1)
    swapped = [None, (1,)]
    for j in range(1, K):
        s = nu[j + 1] - nu[j]
        if j + 1 == jump:
            s = 1 - s
        gj = swapped[j]
        if s == 0:
            new = tuple((gj[e] if e < len(gj) else 0)
                        + (gj[e - 1] if 0 <= e - 1 < len(gj) else 0)
                        for e in range(len(gj) + 1))
        else:
            new = tuple((gj[e + 1] if e + 1 < len(gj) else 0)
                        + (gj[e] if e < len(gj) else 0)
                        for e in range(len(gj)))
        swapped.append(new)
    checker.check(f'E1: m={m}: swapped matrix at level {jump} is detected',
                  [sum(v) for v in swapped[1:]] != counts[1:])

# leg D: semantic sweep of all classes, four rigs, against the maps
expected = {m: [None] + [sum(v) for v in cocycle(nu_table(m, KSEM),
                                                 KSEM)[1:]]
            for m in MULTIPLIERS}
for m, b in RIGS:
    got = semantic_counts(m, b, KSEM)
    checker.check(f'D: rig ({m},{b:+d}): raw-map never-dip class counts '
                  f'equal N_{m}(j) * 2^({KSEM}-j) at every j <= {KSEM}',
                  got[1:] == [expected[m][j] << (KSEM - j)
                              for j in range(1, KSEM + 1)])

sys.exit(checker.finish())
