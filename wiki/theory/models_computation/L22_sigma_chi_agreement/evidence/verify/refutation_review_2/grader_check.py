#!/usr/bin/env python3
"""Grader's own check of the L22 audit through level 22.

Route: for every residue r mod 2^j (j <= 22), iterate the shortcut map
T on the class representative itself for up to j steps, keep r when its
first dip (least i with 3^a_i < 2^i) is exactly j, and read the prefix
data from the orbit (rho = 2^j T^j(r) - 3^a r, d = 2^j - 3^a). No
survivor tree, no DP. For each such class the margin n_min d - rho at
the least member exceeding 1 must be positive and equal
2^j (n_min - T^j(n_min)); the literal least member must fail the strict
inequality only for the class 1 mod 4 at level 2 (n = 1); the realized
levels must be the Beatty levels bitlength(3^a) <= 22. Pure Python,
exact integers.

Rerun from the repository root:
  .venv/bin/python <this file>        # about 5 s
Exit 0 iff every assertion holds.
"""

J = 22


def main():
    counts, minima, tight = {}, {}, []
    for j in range(1, J + 1):
        for r in range(2 ** j):
            n = r if r > 0 else 2 ** j
            t, a, first = n, 0, None
            for i in range(1, j + 1):
                if t % 2:
                    t, a = (3 * t + 1) // 2, a + 1
                else:
                    t //= 2
                if 3 ** a < 2 ** i:
                    first = i
                    break
            if first != j:
                continue
            rho = 2 ** j * t - 3 ** a * n
            d = 2 ** j - 3 ** a
            assert rho >= 0 and d > 0
            n_min = r if r > 1 else r + 2 ** j
            margin = n_min * d - rho
            x = n_min
            for _ in range(j):
                x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
            assert margin == 2 ** j * (n_min - x)
            assert margin > 0, (j, r)
            counts[j] = counts.get(j, 0) + 1
            minima[j] = min(minima.get(j, margin), margin)
            literal = r if r >= 1 else 2 ** j
            if literal * d - rho <= 0:
                tight.append((j, r))
    print(f'class counts: {counts}')
    print(f'per-level minimum margins: {minima}')
    print(f'tight classes at the literal least member: {tight}')
    assert tight == [(2, 1)]
    beatty = {(3 ** a).bit_length() for a in range(J + 1)}
    assert set(counts) == {j for j in beatty if j <= J}
    assert minima[1] == 2 and minima[2] == 4
    assert minima[12] == 438272 and minima[13] == 303104
    print('ALL CHECKS PASS')


if __name__ == '__main__':
    main()
