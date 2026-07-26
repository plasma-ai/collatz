#!/usr/bin/env python3
"""Evidence for the state_gated_jsr walled door on L167.

What this checks
----------------
The pole-coordinate step matrix is M_a(c) = [3/2^a, c/3; 0, 1] acting
on (u, 1), u = x + c/3 (verified against the integer map first).

1. Step linearization: for odd c in {-9..9}, a in 1..12, and integer
   samples x, the pole coordinate of (3x + c)/2^a equals
   M_a(c) (u, 1) exactly (Fraction arithmetic).
2. Conjugation witness (the wall): diag(1/c, 1) M_a(c) diag(c, 1)
   equals M_a(+1) EXACTLY for every odd c and every a -- the whole
   affine family is one matrix system; nothing matrix-level reads c.
3. Invariant-cone counterexample: the proper cone {u <= 0, t >= 0} is
   invariant under every M_a(-1) (checked on a sign-complete sample
   grid), refuting the program's "no common invariant proper cone at
   c = -1" clause.
4. Twin cycles inside the c = +1 system: the 3n-1 shortcut 5-7 cycle
   (5 -> 7 at a = 1, 7 -> 5 at a = 2) has word product fixing
   (14/3, 1) at c = -1, and the conjugated vector (-14/3, 1) is an
   eigenvalue-1 fixed vector of the SAME word in the c = +1 family.

Runtime: well under a second; no flags.
"""

import sys
from fractions import Fraction as Fr

from tools import Checker


def mat(a, c):
    return ((Fr(3, 2 ** a), Fr(c, 3)), (Fr(0), Fr(1)))


def mul(m, n):
    return tuple(
        tuple(sum(m[i][k] * n[k][j] for k in range(2)) for j in range(2))
        for i in range(2))


def apply(m, v):
    return tuple(sum(m[i][k] * v[k] for k in range(2)) for i in range(2))


def diag(p, q):
    return ((Fr(p), Fr(0)), (Fr(0), Fr(q)))


def main():
    chk = Checker()
    odd_cs = [c for c in range(-9, 10, 2)]
    a_range = range(1, 13)

    # 1. linearization against the integer map
    ok = True
    for c in odd_cs:
        for x in (1, 3, 5, 7, 27, 41, 2 ** 20 + 1, 3 ** 15 + 2):
            y = 3 * x + c
            a = (y & -y).bit_length() - 1 if y else 1
            a = max(a, 1)
            if y % (2 ** a):        # keep only exact divisions
                continue
            u = Fr(x) + Fr(c, 3)
            got = apply(mat(a, c), (u, Fr(1)))
            want = (Fr(y, 2 ** a) + Fr(c, 3), Fr(1))
            ok &= got == want
    chk.check('pole-coordinate linearization matches the integer step', ok)

    # 2. the conjugation witness
    ok = True
    for c in odd_cs:
        if c == 0:
            continue
        d, dinv = diag(Fr(1, c), 1), diag(Fr(c), 1)
        for a in a_range:
            ok &= mul(mul(d, mat(a, c)), dinv) == mat(a, 1)
    chk.check('diag(1/c, 1) conjugates M_a(c) to M_a(+1), all odd c, '
              'a = 1..12', ok)

    # 3. invariant proper cone at c = -1
    ok = True
    for a in a_range:
        m = mat(a, -1)
        for u in (Fr(0), Fr(-1), Fr(-7, 3), Fr(-2 ** 30)):
            for t in (Fr(0), Fr(1), Fr(5), Fr(2 ** 20)):
                u2, t2 = apply(m, (u, t))
                ok &= u2 <= 0 and t2 >= 0
    chk.check('the cone {u <= 0, t >= 0} is invariant under every '
              'M_a(-1)', ok)

    # 4. twin 5-7 cycle as an eigenvalue-1 fixed vector at c = +1
    word = mul(mat(2, -1), mat(1, -1))          # 5 ->a=1 7 ->a=2 5
    u0 = Fr(5) + Fr(-1, 3)                       # 14/3
    chk.check('twin 5-7 cycle word fixes (14/3, 1) at c = -1',
              apply(word, (u0, Fr(1))) == (u0, Fr(1)))
    word_plus = mul(mat(2, 1), mat(1, 1))
    chk.check('conjugated vector (-14/3, 1) is a fixed vector of the '
              'same word in the c = +1 family',
              apply(word_plus, (-u0, Fr(1))) == (-u0, Fr(1)))

    sys.exit(chk.finish())


if __name__ == '__main__':
    main()
