"""Scalar affine replay of five coupled height-37 finite-prime witnesses."""
from common import require

def run():
    H = 37
    L = 17893411524264
    p = 7424487058133643226760315326773094104089923645409653507784052165424058333411159500681369602
    q = 4684329789982734508069668273531137423535988313371414820725252763148986544730991453819737163
    t = L * q
    a = L * p
    r = (a - t) // H
    if r % 2 == 0:
        r -= 1
    s = a - t - r * H
    cases = [(135, 171, 7), (207, 288, 29), (213, 288, 25), (33, 300, 21), (72, 221, 2)]
    for mod in (17, 97, 113, 577, 593):

        def mul(F, G):
            return (F[0] * G[0] % mod, (F[1] * G[0] + G[1]) % mod)

        def power(F, n):
            result = (1, 0)
            while n:
                if n & 1:
                    result = mul(result, F)
                F = mul(F, F)
                n //= 2
            return result

        def inv(F):
            u = pow(F[0], -1, mod)
            return (u, -F[1] * u % mod)

        def mechanical(n, k, F0, F1, upper=False):
            if k == 0:
                return power(F0, n)
            if k == n:
                return power(F1, n)
            quotient, rem = divmod(n, k)
            P = power(F0, quotient - 1)
            if upper:
                B0 = mul(F1, P)
                B1 = mul(B0, F0)
            else:
                B0 = mul(P, F1)
                B1 = mul(F0, B0)
            return mechanical(k, rem, B0, B1, not upper)

        def div(e):
            return (pow(pow(2, e, mod), -1, mod), 0)
        N = (3 * div(1)[0] % mod, -div(1)[0] % mod)
        R = (-3 * div(H + 1)[0] % mod, div(H + 1)[0])
        for n in range(1, 30):
            for k in range(n + 1):
                direct = (1, 0)
                for i in range(n):
                    direct = mul(direct, R if (i + 1) * k // n - i * k // n else N)
                require(mechanical(n, k, N, R) == direct, 'mechanical(n, k, N, R) == direct')
        whole = mechanical(t, r, N, R)
        pref = [(1, 0)]
        for j in range(1, 301):
            gap = (j * t + r - 1) // r - ((j - 1) * t + r - 1) // r
            pref.append(mul(pref[-1], mul(power(N, gap - 1), R)))
        residues = []
        for j1, j2, x in cases:
            changed = mul(mul(mul(mul(pref[j1], div(x)), mul(inv(pref[j1]), pref[j2])), div(s - x)), mul(inv(pref[j2]), whole))
            require(changed[0] == 1, 'changed[0] == 1')
            if mod in (17, 97, 113):
                require(changed[1] == 0, 'changed[1] == 0')
            residues.append(changed[1])
        expected = {
            17: [0, 0, 0, 0, 0],
            97: [0, 0, 0, 0, 0],
            113: [0, 0, 0, 0, 0],
            577: [259, 275, 254, 231, 205],
            593: [295, 582, 259, 562, 454],
        }
        require(residues == expected[mod], 'exact finite-prime witness residues')
        print(mod, residues)
