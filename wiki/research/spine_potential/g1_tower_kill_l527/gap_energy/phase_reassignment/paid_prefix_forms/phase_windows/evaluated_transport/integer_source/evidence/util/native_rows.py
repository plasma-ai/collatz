"""Native source rows and exact prefix arithmetic; all checks survive -O."""

def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1

def rows_from_orbit(q, sigma, x, nrows):
    """Anchor rows of an actual orbit starting at an anchor x (odd)."""
    if q == 3 and sigma == 1:
        y = x + 1
    elif q == 3 and sigma == -1:
        y = x - 1
    else:
        y = 3 * x + 1
    d = v2(y)
    u = y >> d
    rows = []
    for _ in range(nrows):
        z = q ** d * u
        if q == 3 and sigma == 1:
            xe = z - 1
        elif q == 3 and sigma == -1:
            xe = z + 1
        else:
            if not (z - 1) % 3 == 0:
                raise AssertionError('native arithmetic obligation')
            xe = (z - 1) // 3
        if xe == 0:
            break
        o = v2(xe)
        xn = xe >> o
        if q == 3 and sigma == 1:
            yn = xn + 1
        elif q == 3 and sigma == -1:
            yn = xn - 1
        else:
            yn = 3 * xn + 1
        if yn == 0:
            break
        dn = v2(yn)
        un = yn >> dn
        A = sigma * (2 ** o - 1)
        if not q ** d * u + A == 2 ** (o + dn) * un:
            raise AssertionError((q, sigma, d, u, o, dn, un))
        rows.append((d, A, o + dn))
        d, u = (dn, un)
    return rows

def prefix_data(q, rows):
    K = [0]
    P = [0]
    C = [0]
    for D, A, k in rows:
        C.append(q ** D * C[-1] + 2 ** K[-1] * A)
        K.append(K[-1] + k)
        P.append(P[-1] + D)
    return (K, P, C)

def canon(q, K, P, C, N):
    m = 2 ** K[N]
    return -C[N] * pow(q ** P[N], -1, m) % m

def bank(q, K, P, C, i, u):
    num = q ** P[i] * u + C[i]
    if not num % 2 ** K[i] == 0:
        raise AssertionError('native arithmetic obligation')
    return num // 2 ** K[i]
