#!/usr/bin/env python3
"""Evidence for L20 (D_k exactly regular).

What this checks
----------------
1. Prefix algebra (_proof.md Step 0): the affine identity
   T^j(n) = (3^a n + rho)/2^j over the parity word, and the Terras
   bijection (residues mod 2^j <-> length-j words), exhaustively to
   j <= 8 (quick) / j <= 12 (full) plus deterministic large-n probes.
2. Threshold form (_proof.md Step 1): T^j(n) < n iff n d > rho with
   d = 2^j - 3^a != 0, exhaustively on n <= 2^10, j <= 10 (quick) /
   n <= 2^12, j <= 12 (full).
3. DFA vs oracle (_proof.md construction): for each even k in the
   range (k <= 8 quick, k <= 18 full), the constructed complete DFA
   agrees with the direct orbit oracle on ALL n <= 2^14 (quick) /
   2^16, and 2^18 for k >= 16 (full), AND on a deterministic
   adversarial per-class sweep visiting every class c mod 2^k at its
   first members m = 0, 1, 2 and at its threshold-straddling members
   -- the regime beyond exhaustion where any off-by-one must show up.
   In full mode, additionally every class at the deep high-part
   members m in {3, 5, 17, 1000} for k = 16 and 18 (n up to
   ~2.6e8) -- the regime beyond both exhaustion and the
   threshold-straddling sweep.
4. Exact table: minimal complete-DFA state counts equal
   5, 7, 10, 25, 38, 75, 118, 352, 645 at even k = 2..18 (full; the
   k <= 8 prefix in quick mode), and every effective threshold M_c
   is 0 or 1 (exactly 2 distinct values, max 1).
5. Mutation falsifiability: the per-class sweep MUST report a
   mismatch against (a) a DFA built from a table with one class
   threshold bumped 0 -> 1, and (b) a comparator whose acceptance
   demands strict inequality -- proving the sweep can catch a false
   machine.

Exact integer arithmetic only. Deterministic (no sampling). Built on
the shared ``tools`` harness; the DFA lives in util/dk_dfa.py.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~13 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import (Checker, class_word, evidence_parser, parity_word,
                   stopping_time, t_step, word_affine)
from util.dk_dfa import (bits, build_dfa, class_thresholds, in_dk,
                         moore_minimize, run_dfa)

MINIMAL_SIZES = {2: 5, 4: 7, 6: 10, 8: 25, 10: 38, 12: 75, 14: 118,
                 16: 352, 18: 645}
DEEP_MS = (3, 5, 17, 1000)


def orbit_value(n, j):
    """T^j(n) by direct iteration."""
    x = n
    for _ in range(j):
        x = t_step(x)
    return x


def check_prefix_algebra(checker, jmax):
    """Leg 1: affine identity and Terras bijection."""
    ok = True
    for n in range(1, (1 << jmax) + 1):
        word = parity_word(n, jmax)
        a, rho = word_affine(word)
        if 3**a * n + rho != orbit_value(n, jmax) << jmax:
            ok = False
    # deterministic large-n probes, far beyond the exhaustive band
    for n in (2**60 + 1, 3**40 + 7, 5**30, 2**96 - 1):
        word = parity_word(n, jmax)
        a, rho = word_affine(word)
        if 3**a * n + rho != orbit_value(n, jmax) << jmax:
            ok = False
    checker.check(f'affine identity T^j(n) = (3^a n + rho)/2^j '
                  f'(exhaustive n <= 2^{jmax} at j = {jmax}, + 4 large-n '
                  f'probes)', ok)
    ok = True
    for j in range(1, jmax + 1):
        words = {class_word(c, j) for c in range(1 << j)}
        if len(words) != 1 << j:
            ok = False
    for n in range(1, (1 << jmax) + 1):
        if class_word(n % (1 << jmax), jmax) != parity_word(n, jmax):
            ok = False
    checker.check(f'Terras bijection: classes mod 2^j <-> length-j words, '
                  f'j <= {jmax}', ok)


def check_threshold_form(checker, nmax, jmax):
    """Leg 2: T^j(n) < n iff n*d > rho; d never 0."""
    ok = True
    for n in range(1, nmax + 1):
        word = parity_word(n, jmax)
        a, rho = 0, 0
        for i, v in enumerate(word):
            if v:
                a += 1
                rho = 3 * rho + (1 << i)
            j = i + 1
            d = (1 << j) - 3**a
            if d == 0:
                ok = False
            if (orbit_value(n, j) < n) != (n * d > rho):
                ok = False
    checker.check(f'threshold form T^j(n) < n <=> n(2^j - 3^a) > rho '
                  f'(exhaustive n <= {nmax}, j <= {jmax})', ok)


def adversarial_members(k, thresholds):
    """Every class at m = 0, 1, 2 and straddling its threshold M_c."""
    size = 1 << k
    for c in range(size):
        M = thresholds[c]
        ms = {0, 1, 2}
        if M is not None:
            ms |= {max(0, M - 1), M, M + 1}
        for m in sorted(ms):
            n = c + m * size
            if n >= 1:
                yield n


def sweep_mismatch(dfa, k):
    """First (n, dfa, oracle) disagreement over the adversarial sweep,
    or None."""
    t0, t1, acc, start = dfa
    for n in adversarial_members(k, class_thresholds(k)):
        got = run_dfa(t0, t1, acc, start, bits(n))
        want = in_dk(n, k)
        if got != want:
            return (n, got, want)
    return None


def check_dfa(checker, k, exhaustive_to):
    """Legs 3-4 for one k."""
    thresholds = class_thresholds(k)
    ms = [m for m in thresholds if m is not None]
    dfa = build_dfa(k, thresholds)
    t0, t1, acc, start = dfa
    ok = all(run_dfa(t0, t1, acc, start, bits(n)) == in_dk(n, k)
             for n in range(1, exhaustive_to + 1))
    checker.check(f'k={k}: DFA == oracle, exhaustive n <= {exhaustive_to}',
                  ok)
    checker.check(f'k={k}: DFA == oracle, adversarial per-class '
                  f'threshold-straddling sweep',
                  sweep_mismatch(dfa, k) is None)
    checker.check(f'k={k}: minimal complete DFA has exactly '
                  f'{MINIMAL_SIZES[k]} states',
                  moore_minimize(t0, t1, acc) == MINIMAL_SIZES[k])
    checker.check(f'k={k}: effective thresholds M_c in {{0, 1}} '
                  f'(2 distinct, max 1)',
                  set(ms) == {0, 1})


def check_deep_members(checker, k):
    """Leg 3 deep-m extension: every class at m in DEEP_MS, the deep
    high-part regime beyond both exhaustion and the straddling sweep."""
    t0, t1, acc, start = build_dfa(k, class_thresholds(k))
    size = 1 << k
    ok = True
    for c in range(size):
        for m in DEEP_MS:
            n = c + m * size
            if run_dfa(t0, t1, acc, start, bits(n)) != in_dk(n, k):
                ok = False
    checker.check(f'k={k}: DFA == oracle, every class at deep members '
                  f'm in {DEEP_MS}', ok)


def check_mutations(checker, k):
    """Leg 5: the sweep must catch two deliberately false machines."""
    thresholds = class_thresholds(k)
    mutated = list(thresholds)
    # bump a class whose m = 0 member reaches the comparator (top bit
    # set, so its encoding has length exactly k): M = 0 -> 1 then
    # rejects that member
    for c in range(1 << (k - 1), 1 << k):
        if mutated[c] == 0:
            mutated[c] = 1
            break
    bad = build_dfa(k, mutated)
    checker.check(f'k={k}: mutation (bumped class threshold 0 -> 1) '
                  f'is caught by the sweep',
                  sweep_mismatch(bad, k) is not None)
    t0, t1, acc, start = build_dfa(k, thresholds)
    # strict-comparator mutation: accepting comparator states demand
    # rel = greater, dropping rel = equal (kills every M_c = 0 class
    # member and every exact-threshold member)
    acc2 = list(acc)
    for key, sid in _state_keys(k, thresholds).items():
        if key[0] == "c":
            _, M, i, rel, last = key
            acc2[sid] = last == 1 and (M >> i) == 0 and rel == 2
    checker.check(f'k={k}: mutation (comparator demands strict >) '
                  f'is caught by the sweep',
                  sweep_mismatch((t0, t1, acc2, start), k) is not None)


def _state_keys(k, thresholds):
    """Rebuild the state-key -> id map of build_dfa (same traversal)."""
    states = {}
    work = [("t", 0, 0)]
    states[("t", 0, 0)] = 0
    while work:
        key = work.pop()
        for b in (0, 1):
            kind = key[0]
            if kind == "t":
                _, i, c = key
                if i + 1 < k:
                    nxt = ("t", i + 1, c + (b << i))
                else:
                    c2 = c + (b << i)
                    M = thresholds[c2]
                    nxt = ("d",) if M is None else ("c", M, 0, 1, b)
            elif kind == "c":
                M, i, rel = key[1], key[2], key[3]
                L = M.bit_length()
                mu = (M >> i) & 1 if i < L else 0
                rel2 = 2 if b > mu else (0 if b < mu else rel)
                nxt = ("c", M, min(i + 1, L), rel2, b)
            else:
                nxt = ("d",)
            if nxt not in states:
                states[nxt] = len(states)
                work.append(nxt)
    return states


def main():
    arguments = evidence_parser('Verify L20: D_k exactly regular, exact '
                                'minimal DFA sizes.').parse_args()
    checker = Checker()
    quick = arguments.quick

    checker.check('sigma(1) undefined: 1 belongs to no D_k '
                  '(stopping_time returns None)',
                  stopping_time(1, max_steps=1000) is None
                  and not in_dk(1, 100))

    check_prefix_algebra(checker, 8 if quick else 12)
    if quick:
        check_threshold_form(checker, 1 << 10, 10)
    else:
        check_threshold_form(checker, 1 << 12, 12)

    ks = (2, 4, 6, 8) if quick else (2, 4, 6, 8, 10, 12, 14, 16, 18)
    for k in ks:
        exhaustive_to = 1 << 14 if quick else (1 << 18 if k >= 16
                                               else 1 << 16)
        check_dfa(checker, k, exhaustive_to)
    if not quick:
        for k in (16, 18):
            check_deep_members(checker, k)

    check_mutations(checker, 6 if quick else 10)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
