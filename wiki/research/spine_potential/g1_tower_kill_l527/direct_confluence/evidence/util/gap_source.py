"""Complete positive-source coefficients and maximal native zero intervals."""

def orbit_data(x0, K):
    c, u, x, E = [], [], x0, 0
    for _ in range(K):
        r = (x & -x).bit_length() - 1 if x else 0
        u.append((1 << E) * (x + 1))
        c.append((1 << E) * ((1 << r) - 1))
        y = x >> r
        x = (3 * y + 1) // 2
        E += r
    u.append((1 << E) * (x + 1))
    return c, u


def find_gaps(c, dmin):
    gaps, j = [], 1
    while j < len(c):
        if c[j] == 0 and c[j - 1] != 0:
            e = j
            while e < len(c) and c[e] == 0:
                e += 1
            if e < len(c) and e - j >= dmin:
                gaps.append((j, e - j))
            j = e
        else:
            j += 1
    return gaps
