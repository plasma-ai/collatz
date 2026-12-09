#!/usr/bin/env python3
"""Evidence for L200 (beyond-horizon c > 1: vacuous, parked).

What this checks (exact arithmetic; q = 3, T(x) = (3x+1)/2 for odd x,
x/2 for even x; vendored re-derivation of the door-2 shared window
calculus slice this claim consumes — map, window word, exact s1
schedule; the instrument's agreement with the canonical evaluator is
L195's claim, and the bijection engine is L199's):

1. WORD PINNING, exhaustively at B = 8: a residue class mod 2^B
   determines exactly the first B parity letters — all members agree
   there — and the two lifts of the class mod 2^(B+1) have distinct
   length-(B+1) words differing at position B (0-indexed): pinning
   provably stops at the class's bit budget.
2. FRESH BIJECTION INSTANCE (k, d) = (8, 5): all 2^13 classes yield
   distinct (word, endpoint mod 2^d) pairs — an independent instance
   of the L199 engine beyond that claim's committed triple.
3. WINDOW EXCEEDS THE BUDGET AT EVERY SCALE: at c = 2 the schedule
   k0(x) = floor(2 log2 x) satisfies k0 = 2n - 2 > n - 1 at the
   scale-n block endpoints (n = 8..64 sampled) — the window is
   longer than the start's entire bit budget, so no class pins its
   own window's word (via check 1).
4. THE COMMITTED EXHIBIT: the three members r + i*2^30, i in
   {1, 3, 5}, of one class mod 2^30 (r = 2^30 + 12345) have windows
   k0 in [62, 65], all > 30; their window words agree at positions
   0..30 (the 30 pinned letters plus ONE step forced by their common
   class mod 2^31: i*2^30 == 2^30 mod 2^31 for odd i) and first
   diverge at position 31 exactly — >= 30 is all the theory
   needs, 31 is the committed measured value.
5. RANDOM-CLASS PROBE mod 2^40 (seeded, deterministic): for 5 random
   classes, 4 random lifts each, all 40 pinned letters agree.

--quick == full (< 5 s); exit 0 = green.
"""

from __future__ import annotations

import random
import sys
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored fresh-core slice (trimmed to this claim's checks).
# ----------------------------------------------------------------------


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def word_and_end(x0: Any, k: Any) -> Any:
    """Compute word and end."""
    x = x0
    bits = []
    for _ in range(k):
        bits.append('1' if x & 1 else '0')
        x = t_map(x)
    return ''.join(bits), x


def s1_window(x: Any, p: Any, q: Any) -> Any:
    """Compute s1 window."""
    if not (x >= 1 and p >= 1 and q >= 1):
        raise AssertionError('check failed: x >= 1 and p >= 1 and q >= 1')
    xb = x.bit_length() - 1
    K = max((p * xb) // q, 0)
    xp = x**p
    while (1 << ((K + 1) * q)) <= xp:
        K += 1
    while K > 0 and (1 << (K * q)) > xp:
        K -= 1
    if not ((1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp):
        raise AssertionError(
            'check failed: (1 << (K * q)) <= xp and (1 << ((K + 1) * q)) > xp'
        )
    return K


def main() -> None:
    """Run the evidence verification suite."""
    evidence_parser(
        'Verify L200 (beyond-horizon c > 1): word pinning stops at '
        'the class bit budget, the c = 2 window exceeds every '
        "start's budget, the committed three-member exhibit "
        '(divergence at step 31), a fresh bijection instance, and a '
        'random-class pinning probe.'
    ).parse_args()
    checker = Checker()

    # -- 1. word pinning, exhaustive at B = 8
    B = 8
    ok = True
    for r in range(1 << B):
        # two lifts of class r mod 2^B, distinct mod 2^(B+1); offset
        # by the next modulus so representatives are positive and
        # generic
        a = r + (1 << (B + 1))
        b = r + (1 << B) + (1 << (B + 1))
        wa, _ = word_and_end(a, B + 1)
        wb, _ = word_and_end(b, B + 1)
        ok = ok and wa[:B] == wb[:B] and wa[B] != wb[B]
    checker.check(
        'word pinning at B = 8, exhaustive: class mod 2^B pins '
        'exactly the first B letters; the two lifts mod 2^(B+1) '
        'diverge at position B',
        ok,
    )

    # -- 2. fresh bijection instance (k, d) = (8, 5)
    k, d = 8, 5
    mod = 1 << (k + d)
    seen = set()
    for r in range(mod):
        w, end = word_and_end(r + mod, k)
        seen.add((w, end & ((1 << d) - 1)))
    checker.check(
        'bijection instance (k, d) = (8, 5): all 2^13 classes yield '
        'distinct (word, endpoint mod 2^5) pairs',
        len(seen) == mod,
    )

    # -- 3. the c = 2 window exceeds the full bit budget at every scale
    ok = True
    for n in range(8, 65, 8):
        lo = 1 << (n - 1)
        k0 = s1_window(lo, 2, 1)
        ok = ok and k0 == 2 * n - 2 and k0 > n - 1
    checker.check(
        'c = 2 schedule: k0 = floor(2 log2 x) = 2n - 2 > n - 1 at '
        'the scale-n block base, n = 8..64 — the window is longer '
        "than the start's entire bit budget",
        ok,
    )

    # -- 4. the committed exhibit
    Bx = 30
    r = (1 << Bx) + 12345
    words = []
    ok = True
    for i in (1, 3, 5):
        x0 = r + (i << Bx)
        k0 = s1_window(x0, 2, 1)
        ok = ok and 62 <= k0 <= 65 and k0 > Bx
        w, _ = word_and_end(x0, k0)
        words.append(w)
    shared = words[0][:Bx] == words[1][:Bx] == words[2][:Bx]
    div = None
    for pos in range(Bx, min(len(w) for w in words)):
        if len({w[pos] for w in words}) > 1:
            div = pos
            break
    checker.check(
        'exhibit: members r + i*2^30 (i in {1, 3, 5}, '
        'r = 2^30 + 12345) have windows k0 in [62, 65] > 30 and '
        'agree on the 30 pinned letters',
        ok and shared,
    )
    checker.check(
        'exhibit: the words agree at positions 0..30 (30 pinned plus '
        'one step forced by the common class mod 2^31) and first '
        'diverge at position 31 '
        'exactly (>= 30 is all the theory needs)',
        div == 31 and words[0][30] == words[1][30] == words[2][30],
    )

    # -- 5. random-class probe mod 2^40 (seeded)
    rng = random.Random(20260715)
    Bp = 40
    ok = True
    for _ in range(5):
        cls = rng.randrange(1 << Bp)
        ws = []
        for _ in range(4):
            lift = cls + rng.randrange(1, 1 << 20) * (1 << Bp)
            w, _ = word_and_end(lift, Bp)
            ws.append(w)
        ok = ok and all(w == ws[0] for w in ws)
    checker.check(
        'random-class probe mod 2^40 (seeded): 5 classes x 4 random '
        'lifts, all 40 pinned letters agree',
        ok,
    )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
