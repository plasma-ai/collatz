#!/usr/bin/env python3
"""Evidence for L198 (per-K restriction sweep, coupled reading).

What this checks (exact arithmetic; q = 3, T(x) = (3x+1)/2 for odd x,
x/2 for even x; vendored re-derivation of the door-2 shared window
calculus slice this claim consumes — map, nu2, window data over
U_PRIMARY, the exact s1 schedule and its fibers; the instrument's
agreement with the canonical evaluator is L195's claim):

1. LTE CLOSED FORMS (the shallow-edge reads' engine), asserted
   exhaustively for j = 1..200: nu2(3^j - 1) = 1 for j odd,
   2 + nu2(j) for j even; nu2(3^j + 1) = 2 for j odd, 1 for j even;
   and the boundedness the symbolic-beyond-24 leg consumes:
   both reads <= 2 + bitlen(j).
2. c = 1/2 COUPLED TRAVERSAL, K in [4, 24] exact: the anchor family
   x_0 = 2^t - 1 traverses every K exactly twice (t = 2K+1, 2K+2),
   endpoint depth t - K >= K + 1 is DEEP, and the exact K-window
   response is the fixed-K CLIMB base vector (word 1^K, o = K,
   D = (0, -K, 0, 0, 0), gamma classes equal at 15): the coupled
   sequence realizes the kill's binding face at every traversed K —
   the FAIL verdict's machine half (the closure it feeds is L196's).
3. c = 1 COUPLED TRAVERSAL, K in [4, 24] exact: every K traversed
   exactly once, at the shallow edge t = K + 1 (endpoint depth
   exactly 1); response = C1 base MODIFIED by the LTE endpoint reads
   (D_{x-1} = nu2(3^K - 1), D_{x+3} = nu2(3^K + 1),
   D_{3x+1} = nu2(3^(K+1) - 1)), endpoint literally 2*3^K - 1, gamma
   transition 15 -> (2*3^K - 1) mod 16.
4. c = 1 SURVIVAL (satisfiability inside the forced alpha = 0 cone):
   two interior points checked exactly along the whole traversed
   sequence — (alpha = 0, B1 = 1, all other weights 0) gives
   Delta R = -K <= -1 at every K, and (alpha = 0, B1 = 0,
   beta_{3x+1} = -1) gives Delta R = -nu2(3^(K+1) - 1) <= -1 since
   that read is >= 1 at every K (asserted to K = 200 via the closed
   form).
5. c = 2: only odd K are traversed (K = 2t - 1) and the K-window
   overshoots the member's entire climb (word not 1^K): no coupled
   C1 instantiation exists — the beyond-horizon verdict at member
   level (L200).
6. SUPPORTING FIBERS (neither pass nor fail evidence): s1 fixed-K
   fibers are bounded intervals with exact endpoints — c = 1/2:
   [2^(2K), 2^(2K+2) - 1]; c = 1: [2^K, 2^(K+1) - 1]; c = 2 short
   with K = 1 EMPTY — asserted via the exact schedule at lo-1, lo,
   hi, hi+1 for K <= 24.
7. s2a CONTRAST: the fibers {x : nu2(x+1) = s} are the UNBOUNDED
   residue classes x == 2^s - 1 mod 2^(s+1), and fiber s = 0 alone
   carries even-start recession members at every scale — why the
   per-fiber axis kills s2a (L197) and not s1.

--quick == full (< 5 s); exit 0 = green.
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

# ----------------------------------------------------------------------
# Vendored fresh-core slice (trimmed to this claim's checks).
# ----------------------------------------------------------------------

U_LABELS = ('x', 'x+1', 'x-1', 'x+3', '3x+1')


def nu2(n: Any) -> Any:
    """Compute nu2."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    return (n & -n).bit_length() - 1


def t_map(x: Any) -> Any:
    """Compute t map."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def u_reads(x: Any) -> Any:
    """Compute u reads."""
    return (x, x + 1, x - 1, x + 3, 3 * x + 1)


def window_data(x0: Any, k: Any, m: Any = 4) -> Any:
    """Exact K-window data: parity word, odd count o, increment vector D_u over U_PRIMARY, gamma classes h0/h1 mod 2^m, endpoint."""
    x = x0
    bits = []
    for _ in range(k):
        bits.append('1' if x & 1 else '0')
        x = t_map(x)
    word = ''.join(bits)
    o = word.count('1')
    d = tuple(nu2(ue) - nu2(us) for us, ue in zip(u_reads(x0), u_reads(x)))
    return {
        'word': word,
        'o': o,
        'D': d,
        'h0': x0 % (1 << m),
        'h1': x % (1 << m),
        'x_end': x,
    }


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


def lte_minus(j: Any) -> Any:
    """nu2(3^j - 1), closed form."""
    return 1 if j % 2 == 1 else 2 + nu2(j)


def lte_plus(j: Any) -> Any:
    """nu2(3^j + 1), closed form."""
    return 2 if j % 2 == 1 else 1


def traversing_ts(K: Any, p: Any, q: Any) -> Any:
    """All t with k(2^t - 1) = K under s1 with c = p/q."""
    return [
        t
        for t in range(max(K + 1, 2), (K + 2) * q // p + 4)
        if s1_window((1 << t) - 1, p, q) == K
    ]


def main() -> None:
    """Run the evidence verification suite."""
    evidence_parser(
        'Verify L198 (coupled per-K sweep): LTE closed forms, the '
        'c = 1/2 deep traversal realizing the fixed-K climb base at '
        'every K <= 24, the c = 1 shallow-edge traversal with LTE '
        'deltas and cone satisfiability, the c = 2 overshoot, and '
        'the fiber tables as supporting data.'
    ).parse_args()
    checker = Checker()
    M = 4

    # -- 1. LTE closed forms + boundedness
    ok = all(
        nu2(3**j - 1) == lte_minus(j)
        and nu2(3**j + 1) == lte_plus(j)
        and lte_minus(j) <= 2 + j.bit_length()
        and lte_plus(j) <= 2 + j.bit_length()
        for j in range(1, 201)
    )
    checker.check(
        'LTE closed forms, j = 1..200: nu2(3^j - 1) = 1 (j odd) / '
        '2 + nu2(j) (j even); nu2(3^j + 1) = 2 (j odd) / 1 (j even); '
        'both reads <= 2 + bitlen(j)',
        ok,
    )

    # -- 2. c = 1/2: deep traversal, exact C1 base at every K
    ok = True
    for K in range(4, 25):
        ts = traversing_ts(K, 1, 2)
        ok = ok and ts == [2 * K + 1, 2 * K + 2]
        for t in ts:
            wd = window_data((1 << t) - 1, K, M)
            ok = (
                ok
                and t - K >= K + 1
                and wd['word'] == '1' * K
                and wd['o'] == K
                and wd['D'] == (0, -K, 0, 0, 0)
                and wd['h0'] == wd['h1'] == (1 << M) - 1
            )
    checker.check(
        'c = 1/2 coupled traversal, K = 4..24: every K traversed '
        'exactly twice (t = 2K+1, 2K+2), endpoint depth '
        't - K >= K + 1 DEEP, response = the fixed-K CLIMB base '
        'vector exactly (o = K, D = (0, -K, 0, 0, 0), gamma classes '
        "equal) — the kill's binding face realized at every K",
        ok,
    )

    # -- 3. c = 1: shallow edge, C1 base + LTE deltas
    ok = True
    for K in range(4, 25):
        ts = traversing_ts(K, 1, 1)
        ok = ok and ts == [K + 1]
        wd = window_data((1 << (K + 1)) - 1, K, M)
        ok = (
            ok
            and wd['word'] == '1' * K
            and wd['o'] == K
            and wd['x_end'] == 2 * 3**K - 1
            and nu2(wd['x_end'] + 1) == 1
            and wd['D'] == (0, -K, lte_minus(K), lte_plus(K), lte_minus(K + 1))
            and wd['h0'] == (1 << M) - 1
            and wd['h1'] == (2 * 3**K - 1) % (1 << M)
        )
    checker.check(
        'c = 1 coupled traversal, K = 4..24: every K traversed '
        'exactly once at the shallow edge t = K + 1 (endpoint depth '
        'exactly 1, endpoint literally 2*3^K - 1); response = C1 '
        'base modified by the LTE reads D_{x-1} = nu2(3^K - 1), '
        'D_{x+3} = nu2(3^K + 1), D_{3x+1} = nu2(3^(K+1) - 1), plus '
        'the gamma transition 15 -> (2*3^K - 1) mod 16',
        ok,
    )

    # -- 4. c = 1 survival: cone satisfiability along the sequence
    ok = True
    for K in range(4, 25):
        wd = window_data((1 << (K + 1)) - 1, K, M)
        # interior point 1: alpha = 0, B1 = 1, all else 0, gamma = 0
        dr1 = -wd['D'][1] * (-1)  # beta_{x+1} = 1 -> Delta R = D_{x+1}
        dr1 = wd['D'][1]
        # interior point 2: alpha = 0, beta_{3x+1} = -1, all else 0
        dr2 = -wd['D'][4]
        ok = ok and dr1 == -K <= -1 and dr2 <= -1
    ok = ok and all(lte_minus(K + 1) >= 1 for K in range(4, 201))
    checker.check(
        'c = 1 survival (satisfiability inside the forced alpha = 0 '
        'cone): with B1 = 1 (rest 0) Delta R = -K <= -1 at every '
        'traversed K, and with B1 = 0, beta_{3x+1} = -1 (rest 0) '
        'Delta R = -nu2(3^(K+1) - 1) <= -1 since the read is >= 1 at '
        'every K (closed form asserted to K = 200)',
        ok,
    )

    # -- 5. c = 2: overshoot, odd K only, no coupled instantiation
    # member-level half: every anchor member traverses exactly
    # K = 2t - 1 (odd), which overshoots its entire climb
    ok = True
    for t in range(3, 14):
        K = s1_window((1 << t) - 1, 2, 1)
        ok = ok and 2 * t - 1 == K and K % 2 == 1 and t - 1 < K
        wd = window_data((1 << t) - 1, K, M)
        ok = ok and wd['word'] != '1' * K
        # the climb is exactly t ones; the window runs past it into
        # the orbit-determined tail
        ok = ok and wd['word'][:t] == '1' * t and wd['word'][t] == '0'
    # instantiation half: no traversing member has its window inside
    # the pinned climb (t >= K + 1 with k(x_0) = K never happens), so
    # the coupled C1 table is EMPTY at every K
    ok = ok and all(not traversing_ts(K, 2, 1) for K in range(4, 25))
    checker.check(
        'c = 2: every anchor member traverses only K = 2t - 1 (odd), '
        'which overshoots its entire climb (K > t - 1, word not '
        '1^K), and no traversing member has its window inside the '
        'climb: the coupled C1 instantiation table is EMPTY at every '
        'K in [4, 24] — nothing exists to survive or fail, the '
        'beyond-horizon verdict at member level',
        ok,
    )

    # -- 6. supporting fibers: bounded intervals, exact endpoints
    ok = True
    for K in range(4, 25):
        lo, hi = 1 << (2 * K), (1 << (2 * K + 2)) - 1
        ok = (
            ok
            and s1_window(lo, 1, 2) == K == s1_window(hi, 1, 2)
            and s1_window(lo - 1, 1, 2) == K - 1
            and s1_window(hi + 1, 1, 2) == K + 1
        )
        lo, hi = 1 << K, (1 << (K + 1)) - 1
        ok = (
            ok
            and s1_window(lo, 1, 1) == K == s1_window(hi, 1, 1)
            and s1_window(lo - 1, 1, 1) == K - 1
            and s1_window(hi + 1, 1, 1) == K + 1
        )
    # c = 2: K = 1 fiber is empty (no integer x with 2 <= x^2 < 4)
    ok = ok and not any(s1_window(x, 2, 1) == 1 for x in range(1, 8))
    checker.check(
        'supporting data: s1 fixed-K fibers are bounded intervals '
        'with exact endpoints — c = 1/2: [2^(2K), 2^(2K+2) - 1] and '
        'c = 1: [2^K, 2^(K+1) - 1] for K = 4..24 (schedule asserted '
        'at lo-1, lo, hi, hi+1); c = 2 fibers are short and K = 1 is '
        'EMPTY — no kill family recesses inside a fixed-K fiber',
        ok,
    )

    # -- 7. s2a contrast: unbounded fibers carrying recession legs
    ok = True
    for s in range(0, 12):
        mod, rep = 1 << (s + 1), (1 << s) - 1
        for j in (1, 5, 77):
            x = rep + j * mod
            ok = ok and nu2(x + 1) == s
    # fiber s = 0 (even x) carries even-start recession members at
    # every scale: jump-x1 starts 2(2^t - 1) and descent starts 2^t
    for t in (10, 60, 180):
        ok = ok and nu2(2 * ((1 << t) - 1) + 1) == 0
        ok = ok and nu2((1 << t) + 1) == 0
    checker.check(
        's2a contrast: the fibers {x : nu2(x+1) = s} are the '
        'unbounded residue classes x == 2^s - 1 mod 2^(s+1), and '
        'fiber s = 0 alone carries even-start recession members '
        '(jump-x1 and descent starts) at every scale — the per-fiber '
        'axis kills s2a and not s1',
        ok,
    )

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
