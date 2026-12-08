#!/usr/bin/env python3
"""Structural and small-instance checks for L13667 (SkolemProblem.lean)."""

from __future__ import annotations

import math
import sys

from tools import Checker, evidence_parser


def rec_seq_list(c: list[int], u0: list[int], k: int) -> int:
    """Evaluate reversed-indexed recSeqList c u0 k (padding/truncating u0)."""
    n = len(c)
    if n == 0:
        return 0
    state = [u0[i] if i < len(u0) else 0 for i in range(n)]
    for _ in range(k):
        nxt = sum(c[i] * state[n - 1 - i] for i in range(n))
        state = [*state[1:], nxt]
    return state[0]


def list_recurrence(a: list[int], init: list[int], m: int) -> int:
    """Evaluate forward-indexed listRecurrence a init m."""
    if not init:
        return 0
    state = list(init)
    for _ in range(m):
        nxt = sum(ai * si for ai, si in zip(a, state))
        state = [*state[1:], nxt]
    return state[0]


def main(argv: list[str] | None = None) -> int:
    """Run structural checks for L13667 and return process exit code."""
    parser = evidence_parser(
        'Check L13667 (SkolemProblem.lean) dual indexing and constant structure.'
    )
    parser.parse_args(argv)

    chk = Checker()

    # 1. Dual reversed-vs-forward coefficient ordering hazard.
    c_rev = [3, -1, 2]
    u0 = [1, 2, 5]
    seq_skolem = [rec_seq_list(c_rev, u0, k) for k in range(15)]
    seq_fwd_same = [list_recurrence(c_rev, u0, k) for k in range(15)]
    seq_fwd_reversed = [
        list_recurrence(list(reversed(c_rev)), u0, k) for k in range(15)
    ]
    chk.check(
        'recSeq(c, u0) != listRecurrence(c, u0) on asymmetric c, but == listRecurrence(rev(c), u0)',
        seq_skolem != seq_fwd_same and seq_skolem == seq_fwd_reversed,
    )

    # 2. Periodic SML zero set: u_k = 1 + (-1)^k has c = [0, 1], u0 = [2, 0].
    zeros = [k for k in range(30) if rec_seq_list([0, 1], [2, 0], k) == 0]
    expected_zeros = list(range(1, 30, 2))
    p1 = math.factorial((2 * 1) ** 2)
    chk.check(
        'SML periodic zero set for u_k = 1 + (-1)^k is all odd k (period 2 | skolemPeriod(1) = 24)',
        zeros == expected_zeros and p1 == 24 and p1 % 2 == 0,
    )

    # 3. N = 0 and u0 zero-padding edge cases in recSeqList.
    pad_ok = all(rec_seq_list([], [], k) == 0 for k in range(5)) and [
        rec_seq_list([1, 1], [1], k) for k in range(6)
    ] == [1, 0, 1, 1, 2, 3]
    chk.check('recSeqList N = 0 and short-u0 zero-padding behavior verified', pad_ok)

    # 4. Exact R(1, M) polynomial-in-(M+1) term and signsExplicit inner argument.
    r_ok = True
    for m_val in (0, 1, 2, 5):
        f_val = math.factorial(1)
        p_val = math.factorial((2 * f_val) ** (f_val + 1))
        r_val = (
            (1**2)
            * ((m_val + 1) ** p_val)
            * ((2 * p_val) ** 1)
            * (f_val * (((1**1) * ((m_val + 1) ** 1)) ** 1))
        )
        if r_val != 48 * ((m_val + 1) ** 25):
            r_ok = False
    sgn_inner_ok = (math.factorial(3) + 5 + 490) == 501
    chk.check(
        'Exact R(1, M) = 48 (M + 1)^25 and signsExplicit inner arg k! + H + 490',
        r_ok and sgn_inner_ok,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
