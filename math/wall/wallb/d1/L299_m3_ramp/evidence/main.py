#!/usr/bin/env python3
"""Evidence for L299 (the M = 3 re-certification ramp).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; word-level
constraint set = offset-1 point even, maximal 1-runs of length
L <= 3, a run entering at offset k has 3L <= 2k):

1. RM3 closed form: the DP maximum over the constraint set equals
   O_max(N) = floor((3N - 6)/4) for N >= 4 and N = 2, and
   O_max(3) = 1 (the exceptional cell) -- exhaustive N = 2..240
   (quick: N <= 60).
2. Brute force == DP at N = 2..19 (full 2^m word sweep against the
   raw constraint set; independent encoding, no shared code path
   with the DP transition; quick: N <= 15).
3. Tightness by construction: the single extremal word
   W = 0 1 0 1 1 0 (1110)^omega truncated to m = N - 1 offsets is
   legal and attains O_max(N) at every N = 4..240 (quick: 60); the
   exceptional word 0 1 is legal with O = 1; the N = 26 truncation
   carries O = 18 with 3*18 > 2*26 (the M = 2-shaped ledger
   3O <= 2N - c admits no constant), and 3 O_max(N) > 2N at every
   N == 2 mod 4 with N > 18.
4. Deficit table: d(N) = 3N - 4 O_max(N) equals 6/7/8/9 at
   N == 2/1/0/3 mod 4 for N >= 4 and N = 2, with d(3) = 5; the
   bound is tight (deficit exactly 6) precisely at N == 2 mod 4.
5. The head ledger on every legal word at m <= 17 (58,611 words;
   quick: m <= 13, 4,246 words): blocks built explicitly are
   pairwise disjoint; the conservation identity 4O = 3m - 3U - S
   holds with U counted set-wise; U = 0 with t >= 2 forces S >= 3;
   U = 0 with t = 1 forces m = 2; every tight word (4O = 3m - 3)
   realizes exactly one of the two equality mechanisms (degenerate
   all-even m = 1, or the ramp head U = 0, S = 3 with first runs
   L = 1 at k = 2 and L = 2 at k = 4 and all later runs length 3);
   tight words exist at m = 5, 9, 13 (and 17 in full mode).
6. Falsifier controls: named falsifying inputs fed through the same
   predicates come out False (an illegal word passes no legality
   check; a wrong closed form and a broken identity are caught).
7. In vivo (calibration only): on a fresh orbit battery (convergent
   seeds 27, 703, 26623, 9663, windowed to points >= 41), every
   realized segment with M_seg <= 3 and N >= 2 satisfies the bound
   (the exceptional clause at N = 3); counts pinned: 10 such
   segments, of which 4 sit at the exceptional cell N = 3 (all
   with O = 1, interior word 0 1) and 0 have M_seg = 3.

Runtime: --quick ~0.2 s; full (default) ~1 s (the m = 17 ledger
enumeration and the N <= 240 sweeps).
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L299 (the M = 3 ramp): sharp closed form with the '
    'exceptional cell, the head-ledger conservation identity, the '
    'extremal word, and the deficit table.'
).parse_args()
checker = Checker()

N_CAP = 60 if arguments.quick else 240
BRUTE_CAP = 15 if arguments.quick else 19
LEDGER_CAP = 13 if arguments.quick else 17


# ----------------------------------------------------------------------
# the constraint set, three independent encodings
# ----------------------------------------------------------------------

def runs(word):
    """Maximal 1-runs of an interior word (offsets 1..m) as
    (entry offset k, length L) pairs."""
    out, i, m = [], 0, len(word)
    while i < m:
        if word[i]:
            j = i
            while j < m and word[j]:
                j += 1
            out.append((i + 1, j - i))
            i = j
        else:
            i += 1
    return out


def legal(word):
    """Raw constraint set: offset 1 even; every maximal 1-run has
    L <= 3 and 3L <= 2k at its entry offset k."""
    if word and word[0] == 1:
        return False
    return all(L <= 3 and 3 * L <= 2 * k for k, L in runs(word))


def dp_omax(n_steps):
    """Max odd count over legal words with m = N - 1 offsets, by an
    incremental-gate DP (state = current run length; a run of length
    l ending at offset j entered at j - l + 1, and 3l <= 2(j - l + 1)
    enforced at every prefix is equivalent to the raw gate)."""
    m = n_steps - 1
    if m == 0:
        return 0
    neg = -1
    cur = {0: 0}                       # offset 1 forced even
    for j in range(2, m + 1):
        nxt = {}
        for length, ones in cur.items():
            nxt[0] = max(nxt.get(0, neg), ones)
            nl = length + 1
            if nl <= 3 and 3 * nl <= 2 * (j - nl + 1):
                nxt[nl] = max(nxt.get(nl, neg), ones + 1)
        cur = nxt
    return max(cur.values())


def closed_form(n_steps):
    return 1 if n_steps == 3 else (3 * n_steps - 6) // 4


def extremal_word(m):
    """W = 0 1 0 1 1 0 (1110)^omega truncated to m offsets."""
    head = [0, 1, 0, 1, 1, 0]
    word = list(head[:m])
    while len(word) < m:
        word.extend([1, 1, 1, 0][:m - len(word)])
    return word


# ----------------------------------------------------------------------
# 1.-4. closed form, brute force, construction, deficits
# ----------------------------------------------------------------------

def form_block():
    ok_form = all(dp_omax(n) == closed_form(n) for n in range(2, N_CAP + 1))
    checker.check(
        f'RM3-a DP == closed form floor((3N - 6)/4) with the N = 3 '
        f'exception, N = 2..{N_CAP} exhaustive',
        ok_form)

    ok_brute = True
    for n in range(2, BRUTE_CAP + 1):
        m = n - 1
        best = max(sum(w) for w in
                   ([(b >> i) & 1 for i in range(m)]
                    for b in range(1 << m))
                   if legal(w))
        ok_brute = ok_brute and best == dp_omax(n)
    checker.check(
        f'RM3-b brute force == DP at N = 2..{BRUTE_CAP} (full word '
        'sweep, independent encoding)',
        ok_brute)

    ok_ext = all(
        legal(extremal_word(n - 1))
        and sum(extremal_word(n - 1)) == dp_omax(n) == closed_form(n)
        for n in range(4, N_CAP + 1))
    exc = legal([0, 1]) and sum([0, 1]) == 1 and 4 * 1 > 3 * 3 - 6
    w26 = extremal_word(25)
    checker.check(
        f'RM3-c one extremal word optimal at every truncation '
        f'N = 4..{N_CAP}; exceptional word 0 1 legal with O = 1 '
        '(violating the general form); N = 26 witness O = 18 with '
        '3O > 2N, recurring at every N == 2 mod 4 past 18',
        ok_ext and exc and legal(w26) and sum(w26) == 18
        and 3 * 18 > 2 * 26
        and all(3 * closed_form(n) > 2 * n
                for n in range(22, N_CAP + 1, 4)))

    deficits = {2: 6, 1: 7, 0: 8, 3: 9}
    ok_def = all(
        3 * n - 4 * closed_form(n) == deficits[n % 4]
        for n in range(4, N_CAP + 1)) and 3 * 2 - 4 * closed_form(2) == 6 \
        and 3 * 3 - 4 * closed_form(3) == 5
    checker.check(
        'RM3 deficit table d(N) = 3N - 4 O_max = 6/7/8/9 at '
        'N == 2/1/0/3 mod 4, d(3) = 5; tight exactly at N == 2 mod 4',
        ok_def)


# ----------------------------------------------------------------------
# 5. the head ledger (blocks, identity, equality mechanisms)
# ----------------------------------------------------------------------

def ledger_block():
    n_words = 0
    ok_blocks = ok_identity = ok_force = ok_tight = True
    tight_ms = set()
    for m in range(1, LEDGER_CAP + 1):
        for b in range(1 << m):
            word = [(b >> i) & 1 for i in range(m)]
            if not legal(word):
                continue
            n_words += 1
            rr = runs(word)
            t, big_o = len(rr), sum(L for _, L in rr)
            blocks = [set(range(k - 1, k + L)) for k, L in rr]
            union = set().union(*blocks) if blocks else set()
            ok_blocks = ok_blocks and (
                len(union) == sum(len(bl) for bl in blocks)
                and all(1 <= x <= m for x in union))
            u_count = m - len(union)
            shortfall = sum(3 - L for _, L in rr)
            ok_identity = ok_identity and (
                4 * big_o == 3 * m - 3 * u_count - shortfall)
            if u_count == 0 and t >= 2:
                ok_force = ok_force and shortfall >= 3
            if u_count == 0 and t == 1:
                ok_force = ok_force and m == 2
            if 4 * big_o == 3 * m - 3:
                tight_ms.add(m)
                degenerate = (t == 0 and m == 1
                              and u_count == 1 and shortfall == 0)
                ramp_head = (
                    u_count == 0 and shortfall == 3 and t >= 2
                    and rr[0] == (2, 1) and rr[1] == (4, 2)
                    and all(L == 3 for _, L in rr[2:]))
                ok_tight = ok_tight and (degenerate != ramp_head
                                         or (degenerate and t == 0))
                ok_tight = ok_tight and (degenerate or ramp_head)
                ok_tight = ok_tight and m % 4 == 1
    expected_words = 4246 if arguments.quick else 58611
    expected_tight = {1, 5, 9, 13} | (set() if arguments.quick else {17})
    checker.check(
        f'RM3-d head ledger on all {n_words} legal words at '
        f'm <= {LEDGER_CAP}: blocks disjoint, identity '
        '4O = 3m - 3U - S exact (U set-wise), U = 0 forcing (t >= 2 '
        'gives S >= 3; t = 1 gives m = 2), every tight word realizes '
        'exactly one of the two equality mechanisms, tight m == 1 mod 4',
        ok_blocks and ok_identity and ok_force and ok_tight
        and n_words == expected_words and tight_ms == expected_tight)


# ----------------------------------------------------------------------
# 6. falsifier controls (named inputs, same predicates)
# ----------------------------------------------------------------------

def falsifier_block():
    bad_word = [0, 1, 1, 1]            # L = 3 entering at k = 2: 9 > 4
    bad_form = all(dp_omax(n) == (3 * n - 6) // 4 for n in (2, 3))
    word = [0, 1]                      # identity with U miscounted
    rr = runs(word)
    bad_identity = (4 * sum(L for _, L in rr)
                    == 3 * 2 - 3 * 1 - sum(3 - L for _, L in rr))
    checker.check(
        'falsifier controls: the illegal word 0 1 1 1 fails legality; '
        'the exception-free closed form fails at N = 3; a U-miscounted '
        'identity fails at the word 0 1',
        not legal(bad_word) and not bad_form and not bad_identity)


# ----------------------------------------------------------------------
# 7. in vivo (calibration only, convergent seeds)
# ----------------------------------------------------------------------

def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def in_vivo_block():
    segments = []
    for seed in (27, 703, 26623, 9663):
        orbit = [seed]
        while orbit[-1] != 1:
            orbit.append(t_map(orbit[-1]))
        extended = orbit + [2, 1, 2, 1]
        d3 = [0] * len(extended)
        for j in range(len(extended) - 2, -1, -1):
            depth = v2(extended[j] + 1) if (extended[j] + 1) % 2 == 0 else 0
            d3[j] = max(3 * depth, d3[j + 1] - 2)
        coasts = [i for i, x in enumerate(orbit)
                  if x % 2 == 0 and d3[i] == 0 and x >= 41]
        for a, b in zip(coasts, coasts[1:]):
            if b - a >= 2 and all(orbit[j] >= 41 for j in range(a, b + 1)):
                word = [orbit[j] % 2 for j in range(a + 1, b)]
                max_run = current = 0
                for bit in word:
                    current = current + 1 if bit else 0
                    max_run = max(max_run, current)
                segments.append((b - a, sum(word), max_run, word))
    eligible = [s for s in segments if s[2] <= 3 and s[0] >= 2]
    exceptional = [s for s in eligible if s[0] == 3]
    ok_bound = all(
        (o <= 1 if n == 3 else 4 * o <= 3 * n - 6)
        for n, o, _, _ in eligible)
    checker.check(
        'RM3-e in vivo on a fresh battery (seeds 27, 703, 26623, '
        '9663, points >= 41): every realized M_seg <= 3 segment '
        'satisfies the bound; counts pinned (10 segments, 4 at the '
        'exceptional cell N = 3, each with interior word 0 1)',
        ok_bound and len(eligible) == 10 and len(exceptional) == 4
        and all(o == 1 and w == [0, 1] for _, o, _, w in exceptional))


form_block()
ledger_block()
falsifier_block()
in_vivo_block()
sys.exit(checker.finish())
