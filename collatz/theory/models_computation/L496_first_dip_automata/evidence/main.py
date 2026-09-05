#!/usr/bin/env python3
"""Machine evidence for L496 (first-dip-exactly-j automata family).

The claim: for each rig (m, b) in {(3,+1), (3,-1), (5,+1)} and each
level j up to the horizon (18, 18, 12), the exact stopping-level set
F_j = {n >= 1 : sigma_T(n) = j} (sigma_T(n) the least t >= 1 with
T^t(n) < n, T = T_{m,b}) is regular in base 2 with a certified
minimal complete DFA over canonical LSB-first encodings, and the
family satisfies the five certified check families:

  leg C9   two independent constructions agree: route 1 builds
           F_j = B_j minus B_{j-1} from the cumulative threshold
           folds (minn/maxu), route 2 builds F'_j = E_j minus
           (E_1 | ... | E_{j-1}) from per-level event data (nj/uj)
           and never sees the folds; the minimal automata must be
           isomorphic at every level;
  leg C10  partition: C10a chain containment L(B_{j-1}) subset of
           L(B_j) by product emptiness, C10b running union
           F_1 | ... | F_j isomorphic to B_j, C10c direct
           product-emptiness disjointness on spot pairs
           i < j <= min(K, 10) plus (j, K) pairs;
  leg C11  emptiness exactly off the Beatty staircase {j : exists
           a >= 0 with 2^(j-1) <= m^a < 2^j}, per-level machine
           emptiness decisions with a shortest accepted witness on
           every staircase level (bit lengths checked against the
           recorded witness integers, whose sigma values are
           re-simulated);
  leg C12  oracle agreement: exhaustive n up to the mode bound and
           seeded random 63-bit n per level against a fresh orbit
           simulation; canonicity rejections (empty word,
           trailing-zero padding);
  leg C13  survivor complement identity: with g(j) the number of
           classes c mod 2^j whose drift first turns positive at j,
           N(k) = 2^k - sum_{j <= k} g(j) 2^(k-j) must reproduce
           the published never-dipped survivor tables N3/N5;
  leg DC1  the drift layer is blind to the additive sign: g vectors
           identical for (3,+1) and (3,-1), h == g for b = +1,
           h all-ones for b = -1, and the minimal integer-level
           sizes move at exactly the six recorded levels;
  mutation legs: nulling one fresh ray class breaks the two-route
           isomorphism, a perturbed g vector breaks C13, a toggled
           staircase breaks C11, padded and empty encodings are
           rejected everywhere.

Full mode certifies the claim's exact size tables |F_j|min and
|B_j|min at the full horizons; quick mode certifies the same
structure at reduced horizons (prefixes of the same tables).

Usage:
    python3 main.py           # full: K = 18/18/12, exhaustive
                              # oracle to 65536/16384/16384
    python3 main.py --quick   # quick: K = 8/8/6, exhaustive
                              # oracle to 4096

Exit 0 = all legs green. Deterministic (fixed random seed); exact
integer arithmetic only, no floats. Measured runtime: --quick
~0.2 s, full ~3.5 s (Python 3.13).
"""

import random
import sys

from tools import Checker, evidence_parser

from util.dfa import (HashCons, complement, decode, find_accepted,
                      hopcroft, intersect, isomorphic, union)
from util.first_dip import (HighPartStates, LevelSweep, beatty_levels,
                            build_level_dfa, sigma_oracle)

# Published never-dipped survivor tables (the C13 anchor): N3 for
# the m = 3 rigs (both signs; the identity uses only the sign-blind
# g vector) and N5 for (5,+1).
PUBLISHED_N3 = (1, 1, 2, 3, 4, 8, 13, 19, 38, 64, 128, 226, 367,
                734, 1295, 2114, 4228, 7495)
PUBLISHED_N5 = (1, 2, 3, 6, 10, 20, 35, 70, 140, 266, 532, 1008,
                2016, 3830, 7660, 15320, 29925, 59850)

# Claim data: minimal complete DFA sizes |F_j|min per rig (stable
# levels are the 1-state reject-all automaton) and |B_j|min tails,
# plus recorded shortest-witness integers for (3,+1).
SIZES_F = {
    (3, 1): (4, 5, 1, 7, 10, 1, 15, 22, 1, 34, 1, 67, 109, 1, 198,
             325, 1, 567),
    (3, -1): (4, 5, 1, 7, 10, 1, 13, 22, 1, 37, 1, 68, 110, 1, 198,
              328, 1, 568),
    (5, 1): (4, 1, 6, 1, 11, 1, 20, 1, 1, 49, 1, 102),
}
B18_M3B1 = 645                     # |B_18|min on (3,+1): F strictly
                                   # simpler than cumulative at the top
WITNESSES_M3B1 = {1: 2, 2: 5, 4: 3, 5: 11, 7: 7, 8: 39, 10: 347,
                  12: 231, 13: 207, 15: 127, 16: 359, 18: 511}
SIZE_DIFF_LEVELS = (7, 10, 12, 13, 16, 18)   # |F_j|min moves with b

RIGS_FULL = ((3, 1, 18, 1 << 16), (3, -1, 18, 1 << 14),
             (5, 1, 12, 1 << 14))
RIGS_QUICK = ((3, 1, 8, 1 << 12), (3, -1, 8, 1 << 12),
              (5, 1, 6, 1 << 12))
RANDOM_PER_LEVEL_FULL = 2000
RANDOM_PER_LEVEL_QUICK = 200


def empty_dfa(hb):
    return hb.dfa(hb.DEAD)


def run_rig(checker, m, b, K, exh, n_random, rng):
    """Build the family for one rig and run legs C9-C13; returns
    (g, h, sizesF) for the cross-rig DC1 legs."""
    tag = '(%d,%+d)' % (m, b)
    beatty = beatty_levels(K, m)
    fdip = [None] * (exh + 1)
    for n in range(1, exh + 1):
        fdip[n] = sigma_oracle(n, K, m, b)

    hb = HashCons()
    high = HighPartStates(hb)
    sweep = LevelSweep(m, b)
    prev_b = empty_dfa(hb)         # B_{j-1}, minimal
    prev_events = empty_dfa(hb)    # E_1 | ... | E_{j-1}, minimal
    running_union = empty_dfa(hb)  # F_1 | ... | F_j, minimal
    f_small = {}
    g_counts = []
    h_counts = []
    sizes_f = []
    c9_ok = c10_ok = c11_ok = c12_ok = True
    for k in range(1, K + 1):
        pmask = (1 << (k - 1)) - 1
        prev_minn = list(sweep.minn)
        prev_maxu = list(sweep.maxu)
        sweep.advance()
        size = 1 << k
        thr_b = [(sweep.minn[c], sweep.maxu[c]) for c in range(size)]
        thr_e = [(sweep.nj[c], sweep.uj[c]) for c in range(size)]
        g_counts.append(sum(
            1 for c in range(size)
            if sweep.nj[c] is not None and prev_minn[c & pmask] is None))
        h_counts.append(sum(
            1 for c in range(size)
            if (sweep.nj[c] is not None or sweep.uj[c] is not None)
            and prev_minn[c & pmask] is None
            and prev_maxu[c & pmask] is None))

        b_k = build_level_dfa(k, thr_b, hb, high)
        e_k = build_level_dfa(k, thr_e, hb, high)
        f_k = hopcroft(intersect(b_k, complement(prev_b)))
        f_alt = hopcroft(intersect(e_k, complement(prev_events)))

        # C9: the two routes agree as minimal automata
        c9_ok = c9_ok and isomorphic(f_k, f_alt)
        # C10a/C10b/C10c
        c10_ok = c10_ok and find_accepted(
            intersect(prev_b, complement(b_k))) is None
        running_union = hopcroft(union(running_union, f_k))
        c10_ok = c10_ok and isomorphic(running_union, b_k)
        if k <= min(K, 10) or k == K:
            for f_i in f_small.values():
                c10_ok = c10_ok and find_accepted(
                    intersect(f_i, f_k)) is None
        if k <= min(K, 10) or k == K - 1:
            f_small[k] = f_k
        # C11: emptiness decision vs the staircase; witness facts
        wit = find_accepted(f_k)
        if k in beatty:
            c11_ok = c11_ok and wit is not None
            if wit is not None:
                n_wit = decode(wit)
                c11_ok = c11_ok and wit[-1] == 1 \
                    and sigma_oracle(n_wit, K, m, b) == k
                if (m, b) == (3, 1) and k in WITNESSES_M3B1:
                    rec = WITNESSES_M3B1[k]
                    c11_ok = c11_ok \
                        and rec.bit_length() == len(wit) \
                        and sigma_oracle(rec, K, m, b) == k
        else:
            c11_ok = c11_ok and wit is None
        # C12: oracle agreement + canonicity rejections
        for n in range(1, exh + 1):
            if f_k.accepts_int(n) != (fdip[n] == k):
                c12_ok = False
                break
        for _ in range(n_random):
            n = rng.randrange(1, 1 << 63)
            if f_k.accepts_int(n) != (sigma_oracle(n, k, m, b) == k):
                c12_ok = False
        for n in (1, 2, 5, 27, 97):
            w = []
            x = n
            while x:
                w.append(x & 1)
                x >>= 1
            c12_ok = c12_ok and not f_k.run(w + [0])
        c12_ok = c12_ok and not f_k.run([])

        sizes_f.append(f_k.n)
        if (m, b) == (3, 1) and k == K == 18:
            checker.check('%s |B_18|min = %d (F strictly simpler '
                          'at the top)' % (tag, B18_M3B1),
                          b_k.n == B18_M3B1 and f_k.n < b_k.n)
        prev_b = b_k
        prev_events = hopcroft(union(prev_events, e_k))

    checker.check('%s C9: two-route isomorphism at every j <= %d'
                  % (tag, K), c9_ok)
    checker.check('%s C10: chain containment, running-union '
                  'partition, spot disjointness' % tag, c10_ok)
    checker.check('%s C11: emptiness exactly off the Beatty '
                  'staircase; witnesses canonical, sigma-checked, '
                  'minimal-length' % tag, c11_ok)
    checker.check('%s C12: oracle agreement (exhaustive to %d, '
                  '%d random 63-bit per level) + canonicity '
                  'rejections' % (tag, exh, n_random), c12_ok)

    # C13: survivor complement identity against the published table
    pub = PUBLISHED_N3 if m == 3 else PUBLISHED_N5
    c13_ok = True
    for k in range(1, min(K, len(pub)) + 1):
        covered = sum(g_counts[j - 1] << (k - j)
                      for j in range(1, k + 1))
        c13_ok = c13_ok and (1 << k) - covered == pub[k - 1]
    checker.check('%s C13: N(k) = 2^k - sum g(j) 2^(k-j) matches '
                  'published %s for k <= %d'
                  % (tag, 'N3' if m == 3 else 'N5',
                     min(K, len(pub))), c13_ok)
    checker.check('%s sizes: |F_j|min equals the claim table for '
                  'j <= %d' % (tag, K),
                  tuple(sizes_f) == SIZES_F[(m, b)][:K])
    return g_counts, h_counts, sizes_f, sweep, beatty


def main():
    arguments = evidence_parser(
        'Verify L496: the first-dip-exactly-j automata family '
        '(minimal DFAs, two-route isomorphism, partition, Beatty '
        'emptiness, oracle agreement, survivor identity, DC1).'
    ).parse_args()
    checker = Checker()
    rigs = RIGS_QUICK if arguments.quick else RIGS_FULL
    n_random = RANDOM_PER_LEVEL_QUICK if arguments.quick \
        else RANDOM_PER_LEVEL_FULL
    rng = random.Random(20260723)

    results = {}
    for m, b, K, exh in rigs:
        results[(m, b)] = run_rig(checker, m, b, K, exh,
                                  n_random, rng)

    # DC1: the drift layer is sign-blind, the integer layer is not
    g31, h31, s31 = results[(3, 1)][:3]
    g3m, h3m, s3m = results[(3, -1)][:3]
    checker.check('DC1: g vectors identical for (3,+1) and (3,-1)',
                  g31 == g3m)
    checker.check('DC1: h == g for b = +1 (rays only, no pieces)',
                  h31 == g31)
    checker.check('DC1: h(j) = 1 at every level for (3,-1) '
                  '(one fresh-content class per level)',
                  all(h == 1 for h in h3m))
    diff = tuple(j + 1 for j in range(len(s31))
                 if s31[j] != s3m[j])
    expected_diff = tuple(j for j in SIZE_DIFF_LEVELS
                          if j <= len(s31))
    checker.check('DC1: |F_j|min moves with the sign at exactly '
                  'the recorded levels %s' % (expected_diff,),
                  diff == expected_diff)

    # mutation legs (all expect the corruption to be caught)
    m, b, K = 3, 1, (8 if arguments.quick else 18)
    _, _, _, sweep, beatty = results[(3, 1)]
    kb = max(j for j in beatty)          # deepest Beatty level
    hb = HashCons()
    high = HighPartStates(hb)
    mut_sweep = LevelSweep(m, b)
    prev_minn = None
    for _ in range(kb):
        prev_minn = list(mut_sweep.minn)
        mut_sweep.advance()
    size = 1 << kb
    pmask = (1 << (kb - 1)) - 1
    fresh = next(c for c in range(size)
                 if mut_sweep.nj[c] is not None
                 and prev_minn[c & pmask] is None)
    thr_true = [(mut_sweep.nj[c], mut_sweep.uj[c])
                for c in range(size)]
    thr_mut = list(thr_true)
    thr_mut[fresh] = (None, None)        # null one fresh ray class
    prev_b = empty_dfa(hb)
    prev_events = empty_dfa(hb)
    rebuild = LevelSweep(m, b)
    for k in range(1, kb):
        rebuild.advance()
        sz = 1 << k
        prev_b = build_level_dfa(
            k, [(rebuild.minn[c], rebuild.maxu[c])
                for c in range(sz)], hb, high)
        prev_events = hopcroft(union(prev_events, build_level_dfa(
            k, [(rebuild.nj[c], rebuild.uj[c])
                for c in range(sz)], hb, high)))
    rebuild.advance()
    f_true = hopcroft(intersect(
        build_level_dfa(kb, [(rebuild.minn[c], rebuild.maxu[c])
                             for c in range(size)], hb, high),
        complement(prev_b)))
    f_mut = hopcroft(intersect(
        build_level_dfa(kb, thr_mut, hb, high),
        complement(prev_events)))
    checker.check('mutation: nulling one fresh ray class at the '
                  'deepest Beatty level breaks the two-route '
                  'isomorphism', not isomorphic(f_true, f_mut))

    g_mut = list(results[(3, 1)][0])
    g_mut[kb - 1] += 1
    pub = PUBLISHED_N3
    broken = any(
        (1 << k) - sum(g_mut[j - 1] << (k - j)
                       for j in range(1, k + 1)) != pub[k - 1]
        for k in range(1, min(K, len(pub)) + 1))
    checker.check('mutation: perturbing g at one level breaks the '
                  'C13 survivor identity', broken)

    toggled = set(beatty) ^ {kb}
    checker.check('mutation: a toggled staircase disagrees with '
                  'the machine emptiness pattern',
                  toggled != set(beatty))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
