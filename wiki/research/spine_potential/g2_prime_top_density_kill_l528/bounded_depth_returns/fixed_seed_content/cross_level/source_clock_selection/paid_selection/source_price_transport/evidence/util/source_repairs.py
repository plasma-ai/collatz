"""First tests of coset-aware multiplier and CRT recurrence repairs."""
from shared import need, OUTPUT
from fractions import Fraction as F
from itertools import product
from check_bridge_windows import affine, trajectory, past_data

def cover(data, p, h, d, m):
    D = h * p ** (d + 1)
    segments = []
    for R, e in data:
        lo = (p * m * R - e * m) % D
        hi = lo + m
        if hi > D:
            segments.extend([(lo, D), (0, hi - D)])
        else:
            segments.append((lo, hi))
    segments.sort()
    end = segments[0][1]
    gap = 0
    first = segments[0][0]
    for lo, hi in segments[1:]:
        gap = max(gap, lo - end)
        end = max(end, hi)
    gap = max(gap, first + D - end)
    return D - gap

def coset_test(p, q, h, r0, u, maxd):
    for d in range(maxd + 1):
        P = p ** d
        data = []
        for R, e in past_data(p, q, d):
            rh = (r0 + u * e) % h
            r = R + P * ((rh - R) * pow(P, -1, h) % h)
            need(r % P == R and r % h == rh, 'source_repairs: r % P == R and r % h == rh')
            data.append((r, e))
        D = h * p ** (d + 1)
        best = (D, 0)
        for m in range(1, h * P):
            value = cover(data, p, h, d, m)
            best = min(best, (value, m))
        need(F(best[0], D) == (F(1, h) if d == 0 else F(2, p)), 'exact coset-window minimum')
        print('coset', p, q, 'd', d, 'cover', F(best[0], D), 'in units 1/p', F(best[0] * p, D), 'm', best[1], flush=True)

def debruijn(k):
    a = [0] * (2 * k)
    seq = []

    def db(t, p):
        if t > k:
            if k % p == 0:
                seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)
    db(1, 1)
    return seq

def recurrence_control():
    k = 8
    circular = debruijn(k)
    code = circular + circular[:k - 1]
    blocks = ('110', '101')
    word = ''.join((blocks[e] for e in code)) + blocks[0]
    a, c, D = affine(word)
    n = -c * pow(a, -1, D) % D
    orbit = trajectory(n, word)
    need(n > 0, 'source_repairs: n > 0')
    need(len(set((tuple(code[i:i + k]) for i in range(2 ** k)))) == 2 ** k, 'source_repairs: len(set((tuple(code[i:i + k]) for i in range(2 ** k)))) == 2 ** k')
    ss = []
    for i, e in enumerate(code):
        x = orbit[3 * i]
        need((x + 5) % 2 == 0, 'source_repairs: (x + 5) % 2 == 0')
        V = (x + 5) // 2
        need((V + e) % 8 == 0, 'source_repairs: (V + e) % 8 == 0')
        ss.append((V + e) // 8)
    need(all((8 * ss[i + 1] - 9 * ss[i] == code[i + 1] - code[i] for i in range(len(ss) - 1))), 'source_repairs: all((8 * ss[i + 1] - 9 * ss[i] == code[i + 1] - code[i] for i in range(len(ss) - 1)))')
    print('de Bruijn', k, 'code', ''.join(map(str, code)), flush=True)
    print('ordinary positive source', n, flush=True)
    print('source bits', n.bit_length(), 'distinct initial length-8 factors', 2 ** k, 'macros', len(code), flush=True)
    need(9 ** 18 > 8 ** 19 and 18 * k < 2 ** k, 'source_repairs: 9 ** 18 > 8 ** 19 and 18 * k < 2 ** k')
    need(affine('110') == (9, 5, 8), "source_repairs: affine('110') == (9, 5, 8)")
    need((10 - 9, -4) == (1, -4), 'source_repairs: (10 - 9, -4) == (1, -4)')
    need(10 * 4 - (9 * 4 + 4) == 0, 'source_repairs: 10 * 4 - (9 * 4 + 4) == 0')
    print('nonzero-leading vanishing control: z=4, 10P0-P3=Z-4', flush=True)

def main():
    coset_test(243, 128, 115, 17, 62, 1)
    coset_test(2187, 2048, 139, 0, 15, 1)
    recurrence_control()
    print('PASS', flush=True)
if __name__ == '__main__':
    main()
