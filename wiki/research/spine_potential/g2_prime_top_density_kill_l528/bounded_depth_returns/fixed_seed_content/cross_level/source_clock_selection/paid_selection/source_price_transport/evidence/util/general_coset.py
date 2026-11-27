"""Nonempty original odd cosets at every positive-depth first return.
Checks a repaired all-H2 interface; supplies no upper price rate.
"""
from shared import need, OUTPUT
from math import gcd

def v2(x):
    need(x > 0, 'general_coset: x > 0')
    return (x & -x).bit_length() - 1

def prefixes(z, length):
    y = z
    ps = [(1, 0)]
    ys = [y]
    for t in range(length):
        a, E = ps[-1]
        if y % 2 == 0:
            y = 3 * y // 2
            ps.append((3 * a, 3 * E))
        else:
            y = (y + 1) // 2
            ps.append((a, E + 2 ** t))
        ys.append(y)
        need(ps[-1][0] * z + ps[-1][1] == 2 ** (t + 1) * y, 'general_coset: ps[-1][0] * z + ps[-1][1] == 2 ** (t + 1) * y')
    return (ps, ys)

def check(z, T):
    ps, ys = prefixes(z, T)
    y = ys[-1]
    if y % 2:
        return None
    e = v2(y)
    q = y >> e
    b = 3 ** e
    K = v2(b * q - 1)
    k = e + K
    w = 1 + (b * q - 1) // 2 ** K
    aT, ET = ps[-1]
    N = T + k
    M = N + 1
    ps, ys = prefixes(z, M)
    need(ys[N] == w, 'general_coset: ys[N] == w')
    conductor = 4 * w - 3
    cs = [0] * (k + 1)
    if K >= 2:
        m = b * aT
        L = 2 * w - 1
        R0 = L - 2 * m
        d = gcd(conductor, R0)
        ell = conductor // d
        lam = m * ell
        u = ell
        rho = R0 // d
        cc = (u - rho) // 2
        for j, value in [(e, 2 * rho * L + 2 * cc), (e + 1, -rho * L - cc), (k - 1, -2 * rho * (w - 1) - 2 * cc), (k, cc)]:
            cs[j] += value
    else:
        m = 3 * aT
        lam = m * conductor // gcd(conductor, m)
        U = lam // m
        r = -2 * lam // conductor
        s = U + 2 * 3 ** (e - 1) * r
        S = s * (1 + b * q) - b * r
        cs[0] = S
        cs[e] = r
        cs[k] = -s * q

    def output(i):
        return tuple((sum((cs[j] * ps[T + j + i][c] for j in range(k + 1))) for c in range(2)))
    F0 = output(0)
    F1 = output(1)
    need(F0[0] % 2 and F0[0] * z + F0[1] == 0, 'general_coset: F0[0] % 2 and F0[0] * z + F0[1] == 0')
    need(F1 == (lam, lam * (2 ** N - z)), 'general_coset: F1 == (lam, lam * (2 ** N - z))')
    g0 = 3 * aT
    scale = g0 // gcd(g0, lam)
    cs = [scale * c for c in cs]
    F0 = output(0)
    F1 = output(1)
    g = gcd(*F1)
    need(g == lam * scale and g % 2 and (g % g0 == 0), 'general_coset: g == lam * scale and g % 2 and (g % g0 == 0)')
    need(F1[0] * z + F1[1] == 2 ** N * g, 'general_coset: F1[0] * z + F1[1] == 2 ** N * g')
    need((F1[0] * z + F1[1] - 2 ** N * g0) % (2 ** (N + 1) * g0) == 0, 'general_coset: (F1[0] * z + F1[1] - 2 ** N * g0) % (2 ** (N + 1) * g0) == 0')
    need(sum(cs) % 2, 'general_coset: sum(cs) % 2')
    B = sum(map(abs, cs))
    aM, EM = ps[M]
    need(aM // g0 == 3 ** e, 'general_coset: aM // g0 == 3 ** e')
    need(aM * z + EM == 3 * 2 ** N * w, 'general_coset: aM * z + EM == 3 * 2 ** N * w')
    need(B * w >= aT, 'general_coset: B * w >= aT')
    need((abs(F1[0]) + abs(F1[1])) * g0 <= B * (aM + EM) * g, 'general_coset: (abs(F1[0]) + abs(F1[1])) * g0 <= B * (aM + EM) * g')
    need(B * (aM * z + EM) >= 2 ** N * g0, 'general_coset: B * (aM * z + EM) >= 2 ** N * g0')
    return (e, K, k, B, g, N)

def main():
    count = 0
    ks = set()
    for z in range(2, 250):
        for T in range(12):
            r = check(z, T)
            if r:
                count += 1
                ks.add(r[1])
    for z, T in [(61356, 8), (69026, 5), (38, 0), (4592, 0), (6812, 0)]:
        print('control', z, T, check(z, T), flush=True)
    print('arbitrary-return ordinary checks', count, 'K values', sorted(ks), flush=True)
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
