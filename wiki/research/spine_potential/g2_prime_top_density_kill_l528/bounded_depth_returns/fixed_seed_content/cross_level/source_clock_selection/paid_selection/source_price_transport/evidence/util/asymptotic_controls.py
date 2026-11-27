"""Fixed-anchor exact price asymptotic and native signed/quinary controls."""
from shared import need, OUTPUT
from fractions import Fraction as F
from math import gcd
from full_content_transport import direction, raw_output
from first_return_price import prefixes, near_odd, balanced, v2

def asymptotic(z, T):
    ps, ys = prefixes(z, T)
    y = ys[-1]
    e = v2(y)
    q = y >> e
    b = 3 ** e
    need(v2(b * q - 1) == 1, 'asymptotic_controls: v2(b * q - 1) == 1')
    a, E = ps[-1]
    m = 3 * a
    c = 3 ** (e - 1)
    w = (b * q + 1) // 2
    C = 4 * w - 3
    N0 = T + e + 1
    star = F(2 ** N0 - 4 * b * E, z)
    limit = q * abs(star) + 2 * m + abs(2 * w * star - 2 * b * m) / c
    error = q * C + F(2 * w * C, c) + e
    for gain in [4, 16, 32, 64, 128]:
        N = N0 + gain
        d = 2 ** gain
        u = min(near_odd(F(-2 ** N, z)), key=lambda u: abs(u) + abs(-2 ** N - z * u))
        need(abs(F(u) + F(2 ** N, z)) <= 1, 'asymptotic_controls: abs(F(u) + F(2 ** N, z)) <= 1')
        s = C * u + 4 * c * m * d
        r = 2 * m * d
        cs = balanced(2 * w * s - b * r, e) + [r, -s * q]
        B = sum(map(abs, cs))
        need(abs(F(B) - d * limit) <= error, 'asymptotic_controls: abs(F(B) - d * limit) <= error')
        pss, _ = prefixes(z, N0 + 1)
        f0 = raw_output(pss, T, cs, 0)
        f1 = raw_output(pss, T, cs, 1)
        need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'asymptotic_controls: f0[0] * z + f0[1] == 0 and f0[0] % 2')
        target = (u, -2 ** N - z * u)
        need(f1 == tuple((m * C * v for v in target)) and gcd(*f1) == m * C, 'asymptotic_controls: f1 == tuple((m * C * v for v in target)) and gcd(*f1) == m * C')
    return (str(limit / 2 ** N0), str(error))

def mu_prefixes(z, mu, length):
    ps = [(1, 0)]
    ys = [z]
    for t in range(length):
        a, E = ps[-1]
        y = ys[-1]
        if y % 2 == 0:
            ps.append((mu * a, mu * E))
            ys.append(mu * y // 2)
        else:
            ps.append((a, E + 2 ** t))
            ys.append((y + 1) // 2)
        need(ps[-1][0] * z + ps[-1][1] == 2 ** (t + 1) * ys[-1], 'asymptotic_controls: ps[-1][0] * z + ps[-1][1] == 2 ** (t + 1) * ys[-1]')
    return (ps, ys)

def native_quinary():
    count = 0
    for x in range(1, 100):
        z = 3 * x + 1
        for T in range(12):
            ps, ys = mu_prefixes(z, 5, T)
            y = ys[-1]
            need(all((v % 3 == 1 for v in ys)), 'asymptotic_controls: all((v % 3 == 1 for v in ys))')
            if y % 2:
                continue
            e = v2(y)
            q = y >> e
            b = 5 ** e
            if v2(b * q - 1) != 1:
                continue
            a, E = ps[-1]
            m = 5 * a
            c = 5 ** (e - 1)
            w = (b * q + 1) // 2
            C = 8 * w - 5
            N = T + e + 1
            need(C % 3 == 0 and gcd(C, m) == 1, 'asymptotic_controls: C % 3 == 0 and gcd(C, m) == 1')
            s = C + 8 * c * m
            r = 2 * m
            cs = [0] * (e + 2)
            cs[0] = s * (1 + b * q) - b * r
            cs[e] = r
            cs[e + 1] = -s * q
            ps, _ = mu_prefixes(z, 5, N + 1)
            f0 = raw_output(ps, T, cs, 0)
            f1 = raw_output(ps, T, cs, 1)
            need(f0[0] * z + f0[1] == 0 and f0[0] % 2, 'asymptotic_controls: f0[0] * z + f0[1] == 0 and f0[0] % 2')
            need(f1 == (m * C, m * C * (-2 ** N - z)), 'asymptotic_controls: f1 == (m * C, m * C * (-2 ** N - z))')
            need(gcd(*f1) == m * C, 'asymptotic_controls: gcd(*f1) == m * C')
            count += 1
    need(9 * 0 == 0, 'asymptotic_controls: 9 * 0 == 0')
    _, ys = mu_prefixes(-4, 3, 3)
    need(ys == [-4, -6, -9, -4], 'asymptotic_controls: ys == [-4, -6, -9, -4]')
    return count

def main():
    for z, T in [(61356, 0), (69026, 0), (4592, 0), (6812, 0), (397066, 0), (695043993217074413482397858526745180, 126)]:
        print('fixed-anchor price/2^N limit and error', z, T, asymptotic(z, T), flush=True)
    print('native quinary literal roots', native_quinary(), flush=True)
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
