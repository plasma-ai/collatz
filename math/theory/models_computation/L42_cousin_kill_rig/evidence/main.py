#!/usr/bin/env python3
"""Evidence for L42 (the 3n-1 kill rig).

What this checks
----------------
1. Segment inventories (_proof.md (i)/(ii)): for every k up to the
   bound (60 quick / 400 full), the FULL run trace of D' from a^k is
   compared word-for-word against the closed-form inventories —
   a-phase, pivot, b/c-phase, endpoint, exact step counts, no
   premature halt, no intermediate pure-a word.
2. Composition (_proof.md (iii)): the pure-a checkpoint sequence of
   the run from E(n) equals E of the T'-orbit of n, halting exactly
   when the orbit reaches {1, 2}, cycling orbits detected as value
   repeats. Starts: every n <= 60 (quick) / every n <= 400, then
   401..2000 in steps of 7, plus 17, 34, 68 — the known 3n-1
   11-cycle entries (full).
3. Immortal cycle (_proof.md (iv)): the orbit of E(5) = a^4 first
   returns to a^4 at step 20 exactly; its pure-a members are exactly
   {a^4, a^6, a^9}; every member has length >= 2. Full mode adds the
   second immortal encoding cycle at E(17): first return at step 640
   exactly, pure-a members exactly {a^(k-1) : k in the T'-orbit
   17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34} — extra rig
   validation, unclaimed by the statement.
4. Contrast with D: from the same seed value 5, De Mol's D runs
   a^5 -> a^8 (T's (3n+1)/2) while D' runs E(5) = a^4 into the
   cycle (T''s (3n-1)/2) — the two systems diverge exactly as T
   vs T' do.
5. Bridge identity: T'(n) = -T(-n) on both parities for
   1 <= n <= 10^3 (quick) / 10^6 (full), with T extended to negative
   integers by the same formulas.
6. Mutation falsifiability: (a) the segment-inventory comparison of
   leg 1 MUST fail when run against D's productions (a -> bc) —
   the checker catches the pivot orientation; (b) the first-return
   detector of leg 3 MUST reject every claimed period != 20 for
   E(5) up to 100 steps.

Exact string and integer arithmetic only; deterministic. Built on
the shared ``tools`` harness; the tag machinery lives in
util/cousin_rig.py. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~3 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.cousin_rig import (PROD_D, PROD_DP, encode, halted,
                             pure_a_checkpoints, step, t_cousin,
                             t_shortcut, trace)


def inventory_even(k):
    """Closed-form trace from a^k for even k = 2s (_proof.md (i))."""
    s = k // 2
    words = ["a" * (k - 2 * j) + "cb" * j for j in range(s + 1)]
    words += ["cb" * (s - j) + "a" * (3 * j) for j in range(1, s + 1)]
    return words


def inventory_odd(k):
    """Closed-form trace from a^k for odd k = 2s+1 (_proof.md (ii))."""
    s = (k - 1) // 2
    words = ["a" * (k - 2 * j) + "cb" * j for j in range(s + 1)]
    words += ["b" + "cb" * (s - j) + "a" * j for j in range(s + 1)]
    words += ["a" * s]
    return words


def segment_mismatch(k, productions):
    """None if the actual run from a^k matches the closed-form
    inventory word-for-word (with the side conditions); else a short
    tag naming the first mismatch."""
    want = inventory_even(k) if k % 2 == 0 else inventory_odd(k)
    got = trace("a" * k, productions, len(want) - 1)
    if got != want:
        return f"k={k}: trace differs from inventory"
    if any(len(word) < 2 for word in want[:-1]):
        return f"k={k}: premature halt"
    if any(set(word) == {"a"} for word in want[1:-1]):
        return f"k={k}: interior pure-a word"
    return None


def check_segments(checker, kmax):
    """Leg 1: word-for-word inventories for every k = 2..kmax."""
    bad = [segment_mismatch(k, PROD_DP) for k in range(2, kmax + 1)]
    bad = [tag for tag in bad if tag is not None]
    checker.check(
        f"(i)/(ii) inventories word-for-word, k <= {kmax}"
        + (f" [first: {bad[0]}]" if bad else ""),
        not bad)


def orbit_checkpoints(n, max_values):
    """E-lengths of the T'-orbit of n (as len(E)), ending at the
    first value in {1, 2} (inclusive) or at the first repeated value
    (cycling), capped at max_values. Returns (lengths, halts)."""
    lengths, seen, value = [], set(), n
    for _ in range(max_values):
        lengths.append(value - 1)
        if value in (1, 2):
            return lengths, True
        if value in seen:
            return lengths, False
        seen.add(value)
        value = t_cousin(value)
    return lengths, False


def check_composition(checker, starts):
    """Leg 2: pure-a checkpoints of the run from E(n) = E(T'-orbit)."""
    bad = []
    for n in starts:
        lengths, halts = orbit_checkpoints(n, 400)
        # Cap the tag run generously past the orbit's own step budget.
        cap = sum(length + 2 for length in lengths) + 1000
        got, got_halts = pure_a_checkpoints(encode(n), PROD_DP, cap)
        ok = got_halts == halts and (got == lengths if halts
                                     else got[:len(lengths)] == lengths)
        if not ok:
            bad.append(n)
    checker.check(
        f"(iii) composition on {len(starts)} start values"
        + (f" [first: n={bad[0]}]" if bad else ""),
        not bad)


def first_return(start, productions, max_steps):
    """The first step index at which the run from ``start`` revisits
    ``start``, or None within max_steps."""
    word = start
    for step_index in range(1, max_steps + 1):
        if halted(word):
            return None
        word = step(word, productions)
        if word == start:
            return step_index
    return None


def check_cycle(checker, full):
    """Leg 3: the immortal encoding cycles at E(5) and (full) E(17)."""
    words = trace("a" * 4, PROD_DP, 20)
    checker.check("(iv) E(5) first return at step 20 exactly",
                  first_return("a" * 4, PROD_DP, 20) == 20)
    checker.check("(iv) pure-a members exactly {a^4, a^6, a^9}",
                  sorted(len(w) for w in words[:-1]
                         if set(w) == {"a"}) == [4, 6, 9])
    checker.check("(iv) every cycle member has length >= 2",
                  all(len(w) >= 2 for w in words))
    if full:
        orbit_17 = [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]
        lengths, halts = pure_a_checkpoints(encode(17), PROD_DP, 641)
        checker.check("(3b) E(17) first return at step 640 exactly",
                      first_return(encode(17), PROD_DP, 640) == 640)
        checker.check("(3b) E(17) pure-a members = E(11-cycle at 17)",
                      not halts
                      and lengths[:12] == [v - 1 for v in orbit_17] + [16])


def check_contrast(checker):
    """Leg 4: D and D' diverge on the seed value 5 exactly as T vs T'."""
    d_words = trace("a" * 5, PROD_D, 6)
    checker.check("(contrast) D: a^5 -> a^8 in 6 steps (T(5) = 8)",
                  len(d_words) == 7 and d_words[-1] == "a" * 8
                  and t_shortcut(5) == 8)
    checkpoints, halts = pure_a_checkpoints(encode(5), PROD_DP, 20)
    checker.check("(contrast) D': E(5) -> E(7) -> E(10) -> E(5), immortal",
                  not halts and checkpoints == [4, 6, 9, 4]
                  and [t_cousin(v) for v in (5, 7, 10)] == [7, 10, 5])


def t_signed(x):
    """T extended to all nonzero integers by the same formulas."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def check_bridge(checker, nmax):
    """Leg 5: the negation conjugation T'(n) = -T(-n), both parities."""
    bad = next((n for n in range(1, nmax + 1)
                if t_cousin(n) != -t_signed(-n)), None)
    checker.check(
        f"(bridge) T'(n) = -T(-n) for 1 <= n <= {nmax}"
        + (f" [first: n={bad}]" if bad is not None else ""),
        bad is None)


def check_mutations(checker, kmax):
    """Leg 6: the checkers catch a flipped pivot and a wrong period."""
    caught = any(segment_mismatch(k, PROD_D) is not None
                 for k in range(2, kmax + 1))
    checker.check("(mutation) inventory check fails on D's a -> bc",
                  caught)
    checker.check("(mutation) no period != 20 accepted for E(5)",
                  all((first_return("a" * 4, PROD_DP, p) or 0) != p
                      for p in range(1, 101) if p != 20)
                  and first_return("a" * 4, PROD_DP, 100) == 20)


def main():
    arguments = evidence_parser("Verify L42: D' = {a -> cb, b -> a, "
                                "c -> aaa} with E(n) = a^(n-1) computes "
                                "the 3n-1 shortcut T'; immortal encoding "
                                "cycle at E(5).").parse_args()
    full = not arguments.quick
    checker = Checker()
    kmax = 400 if full else 60
    check_segments(checker, kmax)
    starts = (list(range(1, 401)) + list(range(401, 2001, 7)) + [17, 34, 68]
              if full else list(range(1, 61)))
    check_composition(checker, starts)
    check_cycle(checker, full)
    check_contrast(checker)
    check_bridge(checker, 10**6 if full else 10**3)
    check_mutations(checker, 40)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
