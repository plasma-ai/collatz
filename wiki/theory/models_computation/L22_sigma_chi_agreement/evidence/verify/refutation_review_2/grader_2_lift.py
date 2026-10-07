#!/usr/bin/env python3
"""Second grader's check of the L22 audit through level 30.

Route: a breadth-first lift of the survivor residues, level by level,
in plain Python integers. A survivor at level j is a residue r mod 2^j
whose parity word keeps 3^a_i > 2^i for i <= j; it is carried as
(r, t, a) with t = T^j(r) read as the j-fold image of r itself (r = 0
stands for 2^j). The two lifts r and r + 2^j have T^j values t and
t + 3^a, since T^j is affine of slope 3^a / 2^j on the class; the
next parity is read from that value and one more step of T is taken.
No rho, no depth-first stack and no numpy. A lift that first dips at
level j + 1 is audited at its least member exceeding 1, n_min, by
computing T^(j+1)(n_min) by literal iteration of T and checking
T^(j+1)(n_min) < n_min; its margin n_min d - rho is
2^(j+1) (n_min - T^(j+1)(n_min)). The literal least member (n = 1
permitted) must fail the strict inequality only for 1 mod 4 at
level 2.

Asserts: the realized levels are the 19 Beatty levels <= 30; the
per-level counts and the total 1,166,059; every margin positive; the
per-level minimum margins listed in the reviewer's report; the
unique tight point.

Rerun from the repository root:
  .venv/bin/python <this file>        # about 15 s
Exit 0 iff every assertion holds.
"""

J = 30

COUNTS = {1: 1, 2: 1, 4: 1, 5: 2, 7: 3, 8: 7, 10: 12, 12: 30, 13: 85,
          15: 173, 16: 476, 18: 961, 20: 2652, 21: 8045, 23: 17637,
          24: 51033, 26: 108950, 27: 312455, 29: 663535}
MINIMA = {1: 2, 2: 4, 4: 16, 5: 32, 7: 256, 8: 256, 10: 83968,
          12: 438272, 13: 303104, 15: 1638400, 16: 2228224,
          18: 43253760, 20: 122683392, 21: 77594624, 23: 2298478592,
          24: 654311424, 26: 23756537856, 27: 939524096,
          29: 24159191040}


def step(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def iterate(x, k):
    for _ in range(k):
        x = step(x)
    return x


def main():
    counts, minima, tight = {}, {}, []
    level = [(0, 0, 0)]  # (r, t, a) at j = 0: T^0(r) = r
    for j in range(J):
        two_j = 1 << j
        nxt = []
        for r, t, a in level:
            for r2, t2 in ((r, t), (r + two_j, t + 3 ** a)):
                if t2 % 2:
                    t3, a3 = (3 * t2 + 1) // 2, a + 1
                else:
                    t3, a3 = t2 // 2, a
                k = j + 1
                if 3 ** a3 > 2 ** k:
                    nxt.append((r2, t3, a3))
                    continue
                n_min = r2 if r2 > 1 else r2 + 2 ** k
                tk = iterate(n_min, k)
                assert tk < n_min, (k, r2)
                margin = 2 ** k * (n_min - tk)
                counts[k] = counts.get(k, 0) + 1
                minima[k] = min(minima.get(k, margin), margin)
                literal = r2 if r2 >= 1 else 2 ** k
                if iterate(literal, k) >= literal:
                    tight.append((k, r2))
        level = nxt
    beatty = {(3 ** a).bit_length() for a in range(J + 1)}
    print(f'class counts: {counts}')
    print(f'total: {sum(counts.values())}')
    print(f'per-level minimum margins: {minima}')
    print(f'tight classes at the literal least member: {tight}')
    print(f'survivors past level {J}: {len(level)}')
    assert set(counts) == {j for j in beatty if j <= J}
    assert counts == COUNTS and sum(counts.values()) == 1166059
    assert minima == MINIMA
    assert tight == [(2, 1)]
    print('ALL CHECKS PASS')


if __name__ == '__main__':
    main()
