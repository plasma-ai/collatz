"""Finite exact checks of L3346 over F_2, F_3 and F_5.

Default: all words of lengths 9, 7, 5 respectively, plus 100 deterministic
length-100 words over each of F_3 and F_5. Direct recurrence systems check
the smaller exhaustive profiles; Hankel ranks test every available jump.
--quick reduces the exhaustive lengths and random sample. Runtime is a few
seconds. The proof, not this finite grid, supplies the all-order conclusion.
"""
import itertools
import random

from flint import nmod_mat
from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def rank(rows, cols, p):
    return nmod_mat(len(rows), cols, [x % p for row in rows for x in row], p).rank()


def profile(seq, p):
    C, B, L, m, b = [1], [1], 0, 1, 1
    out = [0]
    for i, s in enumerate(seq):
        d = (s + sum(C[k]*seq[i-k] for k in range(1, L+1))) % p
        if d:
            old = C[:]
            coefficient = d*pow(b, -1, p) % p
            C += [0]*max(0, len(B)+m-len(C))
            for k in range(len(B)):
                C[k+m] = (C[k+m]-coefficient*B[k]) % p
            if 2*L <= i:
                L, B, b, m = i+1-L, old, d, 1
            else:
                m += 1
        else:
            m += 1
        out.append(L)
    return out


def direct_profile(seq, p):
    out = [0]
    for T in range(1, len(seq)+1):
        for L in range(T+1):
            A = [[seq[k-j] for j in range(1, L+1)] for k in range(L, T)]
            rhs = [seq[k] for k in range(L, T)]
            if rank(A, L, p) == rank([r+[v] for r, v in zip(A, rhs)], L+1, p):
                out.append(L)
                break
    return out


def sequence(seq, p, direct=False):
    prof = profile(seq, p)
    if direct:
        check(prof == direct_profile(seq, p), "complexity agrees with direct recurrence systems")
    cases = 0
    for T in range(len(seq)):
        if prof[T+1] <= prof[T]:
            continue
        n = prof[T+1]
        if 2*n-1 > len(seq):
            continue
        H = [[seq[i+j] for j in range(n)] for i in range(n)]
        check(rank(H, n, p) == n, "jump Hankel matrix is nonsingular")
        check(all(t-prof[t] < n for t in range(n, 2*n)), "every intermediate prefix obeys the jump inequality")
        cases += 1
    return cases


def main():
    args = evidence_parser(__doc__).parse_args()
    grids = ((2, 6), (3, 5), (5, 3)) if args.quick else ((2, 9), (3, 7), (5, 5))
    cases = 0
    for p, length in grids:
        for seq in itertools.product(range(p), repeat=length):
            cases += sequence(seq, p, direct=length <= 7)
    rng = random.Random(113)
    for p in (3, 5):
        for _ in range(10 if args.quick else 100):
            cases += sequence([rng.randrange(p) for _ in range(100)], p)
    check(profile([1, 0, 0], 3)[3] == 1, "noninvertible recurrence fixture")
    check(rank([[0, 0]], 2, 3) < rank([[0, 0], [0, 1]], 2, 3), "profile converse counterexample")
    if not args.quick:
        check(cases == 21865, "complete declared jump grid")
    print(f"Checked {cases} finite jump instances; no height or integer lift is tested.")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
