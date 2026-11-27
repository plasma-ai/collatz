from exact import require
from flint import fmpz_mat
from math import gcd
from random import Random
from itertools import combinations
from pathlib import Path
import json

def nons(x):
    x = abs(x)
    if not x:
        return 0
    for p in (2, 3):
        while x % p == 0:
            x //= p
    return x

def divisor(mat):
    H = mat.transpose().hnf()
    rank = mat.rank()
    prod = 1
    for i in range(rank):
        prod *= abs(int(H[i, i]))
    return (nons(prod), rank)

def run():
    rng = Random(527)
    passed = 0
    controls = []
    for N in (3, 4, 5, 6, 8):
        for trial in range(8):
            f = [1] + [rng.randrange(1, 30) for _ in range(2 * N - 2)]
            A = fmpz_mat([[f[k - i] for i in range(N + 1)] for k in range(N + 1, 2 * N - 1)])
            H = fmpz_mat([[f[k - i] for i in range(N)] for k in range(N, 2 * N - 1)])
            da, ra = divisor(A)
            dh, rh = divisor(H)
            if ra != N - 2 or rh != N - 1:
                continue
            ht, t = A.transpose().hnf(transform=True)
            require(abs(int(t.det())) == 1, 'exact arithmetic obligation')
            K = [[int(t[j, i]) for i in range(N + 1)] for j in range(N - 2, N + 1)]
            for z in (1, 2, 3, 5):
                image = []
                for b in K:
                    u = sum((bi * z ** i for i, bi in enumerate(b)))
                    v = sum((sum((b[i] * f[k - i] for i in range(k + 1))) * z ** k for k in range(N + 1)))
                    image.append((u, v))
                di = nons(gcd(*(abs(image[i][0] * image[j][1] - image[j][0] * image[i][1]) for i, j in combinations(range(3), 2))))
                require(di * da == nons(z ** (2 * N - 1)) * dh, (N, z, di, da, dh))
                if z == 5 and trial == 0:
                    controls.append(dict(N=N, factor=di * da // dh))
                passed += 1
    result = dict(cases=passed, nonunit_controls=controls)
    pass
    return result
