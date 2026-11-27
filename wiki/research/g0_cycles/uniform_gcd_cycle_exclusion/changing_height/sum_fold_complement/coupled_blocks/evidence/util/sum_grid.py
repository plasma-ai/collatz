"""Integer sum-grid identities and exact height-37 block-count certificates."""
from common import require

def run():
    from fractions import Fraction as Q
    from math import comb, gcd
    from itertools import combinations
    from common import rho, primitive

    def profile(al):
        n = len(al)
        a = sum(al)
        E = 0
        ps = []
        for i, e in enumerate(al):
            ps.append(Q(E) - Q(a * i, n))
            E += e
        return max(ps) - min(ps)

    def windows(al, L):
        return [tuple((al[(i + j) % len(al)] for j in range(L))) for i in range(len(al))]
    checked = 0
    for t in range(4, 16):
        for r in range(1, min(t, 5)):
            for rev in combinations(range(t), r):
                if gcd(t, r) != 1:
                    continue
                al = [1 + 3 * (i in rev) for i in range(t)]
                al[rev[0]] += 2
                D = 2 ** sum(al) - 3 ** t
                if D <= 0:
                    continue
                require(primitive(al), 'primitive(al)')
                zz = [Q(rho(al[i:] + al[:i]), D) for i in range(t)]
                delta = zz[0].denominator
                require(all((z.denominator == delta for z in zz)), 'all((z.denominator == delta for z in zz))')
                P = profile(al)
                for L in (1, 2, 3, 4):
                    ww = windows(al, L)
                    for i in range(t):
                        for j in range(i + 1, t):
                            if ww[i] != ww[j]:
                                continue
                            S = sum(ww[i])
                            diff = delta * (zz[i] - zz[j])
                            require(diff.denominator == 1 and diff != 0, 'diff.denominator == 1 and diff != 0')
                            require(int(diff) % 2 ** S == 0, 'int(diff) % 2 ** S == 0')
                            require(2 ** S <= abs(diff) < delta * max(zz), '2 ** S <= abs(diff) < delta * max(zz)')
                            checked += 1
                    rmax = max((sum((e > 1 for e in w)) for w in ww))
                    N = sum((comb(L, j) * comb(2 + j, j) for j in range(rmax + 1)))
                    require(len(set(ww)) <= N, 'len(set(ww)) <= N')
    print('exact repeated-block sum-grid checks:', checked)
    H = s = 37
    L0 = 17893411524264
    p = 7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602
    q = 4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163
    t = L0 * q
    a = L0 * p
    r = (a - t) // H - 1
    require(a == t + H * r + s and gcd(t, r) == 1, 'a == t + H * r + s and gcd(t, r) == 1')
    require(gcd(a, t) == L0, 'gcd(a, t) == L0')
    require(2 ** 345 < t < 2 ** 346 and Q(a, t) < Q(8, 5), '2 ** 345 < t < 2 ** 346 and Q(a, t) < Q(8, 5)')
    require(gcd(2 ** H + 1, pow(2, a, 2 ** H + 1) - pow(3, t, 2 ** H + 1)) == 45812984491, 'gcd(2 ** H + 1, pow(2, a, 2 ** H + 1) - pow(3, t, 2 ** H + 1)) == 45812984491')
    require(45812984491 < 2 ** 36, '45812984491 < 2 ** 36')

    def certificate(P):
        L = (4 * P + 1368 + 2) // 3
        rmax = min(L, (3 * L + 5 * P) // (5 * H))
        N = sum((comb(L, j) * comb(s + j, j) for j in range(rmax + 1)))
        return (L, rmax, N)
    passing = []
    for P in range(0, 1001):
        L, j, N = certificate(P)
        if N < t:
            passing.append(P)
    P = max(passing)
    L, j, N = certificate(P)
    require(P == max(passing) and all((certificate(k)[2] < t for k in range(P + 1))), 'P == max(passing) and all((certificate(k)[2] < t for k in range(P + 1)))')
    print('arbitrary reversal placement profile certificate:', {'profile_bound': P, 'block_length': L, 'reversals_per_block_max': j, 'pattern_count_bits': N.bit_length(), 'period_bits': t.bit_length(), 'next_profile_pattern_bits': certificate(P + 1)[2].bit_length()})
    for pp in (74, 300, 500, P):
        LL, jj, NN = certificate(pp)
        print('profile case:', pp, 'length', LL, 'max_reversals', jj, 'patterns', NN, 'strictly_less_than_t', NN < t)
    cluster_profile_lower = Q((H + 1) * r + s) - Q(a * r, t)
    require(cluster_profile_lower > 2 ** 300, 'cluster_profile_lower > 2 ** 300')
    print('same-parameter clustered profile exceeds 2^300; a universal small-profile supplier is false without further arithmetic input')
    P = 74
    L, rmax, _ = certificate(P)
    Nall = comb(s + L, L) * sum((comb(L, j) for j in range(rmax + 1)))
    require(Nall < 2 ** 300 < t // gcd(t, a), 'Nall < 2 ** 300 < t // gcd(t, a)')
    print('extras also at normal positions:', {'profile_bound': P, 'block_length': L, 'pattern_count_bits': Nall.bit_length(), 'primitive_period_lower_bits': (t // gcd(t, a)).bit_length()})

    def mul(A, B, p):
        return (A[0] * B[0] % p, (A[0] * B[1] + A[1]) % p)

    def power(A, n, p):
        out = (1, 0)
        while n:
            if n & 1:
                out = mul(A, out, p)
            A = mul(A, A, p)
            n //= 2
        return out
    prime = 17
    require((pow(2, a, prime) + pow(3, t, prime)) % prime == 0, '(pow(2, a, prime) + pow(3, t, prime)) % prime == 0')
    require((2 ** H - 1) % prime != 0, '(2 ** H - 1) % prime != 0')
    normal = (3 * pow(2, -1, prime) % prime, -pow(2, -1, prime) % prime)
    rev = (-3 * pow(pow(2, H + 1, prime), -1, prime) % prime, pow(pow(2, H + 1, prime), -1, prime))
    exception = (-3 * pow(pow(2, H + 1 + s, prime), -1, prime) % prime, pow(pow(2, H + 1 + s, prime), -1, prime))
    ret = mul(power(normal, t - r, prime), mul(exception, power(rev, r - 1, prime), prime), prime)
    require(ret[0] == 1 and ret[1] != 0, 'ret[0] == 1 and ret[1] != 0')
    print('clustered rational profile control explicitly fails full M at prime 17:', ret[1])
    require(checked == 320835, 'complete repeated-block window')
    require(certificate(731)[2] < 2 ** 345, 'reversal-only count threshold')
    require(Nall.bit_length() == 271, 'arbitrary-extra count')
    require(ret == (1, 14), 'clustered control fails M at 17')
