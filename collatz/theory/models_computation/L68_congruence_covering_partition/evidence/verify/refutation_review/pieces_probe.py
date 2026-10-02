#!/usr/bin/env python3
"""Reviewer probe: what the (3,-1) piece inventory counts.

(1) Count (level, class) pairs with d < 0 and rho < 0 regardless of U,
    to see whether the 'nonempty' qualifier changes 1,755.
(2) Members not covered by any drift-dip ray: for positive n up to a
    bound, n 'dips by level 12' iff T^j(n) < n for some j <= 12; n is
    'ray-covered' iff at some level j <= 12 its class is drift-dipped
    (d_j > 0) and n >= floor(rho_j/d_j) + 1.  List the smallest
    uncovered dippers and the (level, class) piece they sit in.
(3) The first piece entry (3, 2 mod 8): is its member 2 already
    ray-covered at level 1?
"""


def affine(n, j, m, b):
    """(a_j, T^j(n)) by direct orbit."""
    v = n
    a = 0
    for _ in range(j):
        if v & 1:
            a += 1
            v = (m * v + b) >> 1
        else:
            v >>= 1
    return a, v


def ceil_div(p, q):
    return -((-p) // q)


def main():
    m, b, K = 3, -1, 12
    all_neg = 0
    nonempty = 0
    for j in range(1, K + 1):
        two_j = 1 << j
        for c in range(two_j):
            a, v = affine(c, j, m, b)
            rho = two_j * v - m ** a * c
            d = two_j - m ** a
            if d < 0 and rho < 0:
                all_neg += 1
                if ceil_div(rho, d) - 1 >= 1:
                    nonempty += 1
    print('(level, class) pairs with d < 0 and rho < 0:', all_neg,
          '; of which U >= 1:', nonempty)

    # member-level covering
    bound = 1 << 14
    uncovered = []
    for n in range(1, bound):
        dips_at = []
        covered_at = []
        for j in range(1, K + 1):
            two_j = 1 << j
            c = n % two_j
            a, v = affine(c, j, m, b)
            rho = two_j * v - m ** a * c
            d = two_j - m ** a
            an, vn = affine(n, j, m, b)
            if vn < n:
                dips_at.append(j)
            if d > 0 and n >= rho // d + 1:
                covered_at.append(j)
        if dips_at and not covered_at:
            uncovered.append((n, dips_at))
    print('positive n < 2^14 dipping at some j <= 12 but ray-covered at '
          'no level j <= 12:', len(uncovered))
    print('smallest such n and their dip levels:', uncovered[:10])
    if uncovered:
        n, levels = uncovered[0]
        j = levels[0]
        c = n % (1 << j)
        a, v = affine(c, j, m, b)
        rho = (1 << j) * v - m ** a * c
        d = (1 << j) - m ** a
        print('  first uncovered dipper n=%d: level %d, class %d mod %d, '
              'a=%d rho=%d d=%d U=%d' % (n, j, c, 1 << j, a, rho, d,
                                         ceil_div(rho, d) - 1))
    # (3) member 2 at level 1
    a, v = affine(0, 1, m, b)
    rho = 2 * v - 1 * 0
    d = 2 - 1
    print('class 0 mod 2 at level 1: rho=%d d=%d ray threshold=%d; '
          '2 >= threshold: %s (so 2 is ray-covered at level 1)'
          % (rho, d, rho // d + 1, 2 >= rho // d + 1))


if __name__ == '__main__':
    main()
