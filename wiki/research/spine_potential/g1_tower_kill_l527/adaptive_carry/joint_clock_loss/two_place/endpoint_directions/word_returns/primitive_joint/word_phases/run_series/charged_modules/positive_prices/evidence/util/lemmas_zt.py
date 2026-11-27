from checks import OUT, ASSETS, require
from fractions import Fraction as F
import random

def to_prefix(Y, maxruns=40):
    x = Y - 1
    runs = []
    while len(runs) < maxruns:
        r = 0
        while x % 2 == 1:
            x = (3 * x + 1) // 2
            r += 1
        if r == 0:
            break
        x //= 2
        runs.append(r)
        if x % 2 == 0:
            break
    return runs

def check(Y):
    w = to_prefix(Y)
    J = len(w) - 1
    if J < 3:
        return None
    sig = [sum(w[:l + 1]) for l in range(len(w))]
    m = [None] * (J + 1)
    m[0] = F(Y, 2 ** w[0])
    for l in range(J):
        nxt = (3 ** w[l] * m[l] + 1) / 2 ** (w[l + 1] + 1)
        require(nxt.denominator == 1 and nxt % 2 == 1, 'lemmas_zt: nxt.denominator == 1 and nxt % 2 == 1')
        m[l + 1] = nxt
    for j in range(1, J + 1):
        S = sum((F(2 ** (l + sig[l]), 3 ** sig[l]) for l in range(j)))
        require(2 ** (j + sig[j]) * m[j] == 3 ** sig[j - 1] * (Y + S), 'lemmas_zt: 2 ** (j + sig[j]) * m[j] == 3 ** sig[j - 1] * (Y + S)')
        require((2 ** (w[j] + 1) * m[j] - 1) % 3 ** w[j - 1] == 0 and m[j] % 3 != 0, 'lemmas_zt: (2 ** (w[j] + 1) * m[j] - 1) % 3 ** w[j - 1] == 0 and m[j] % 3 != 0')
        Phi = sum((F(2 ** (l + sig[l]) * 3 ** (sig[j - 1] - sig[l]), 2 ** (j + sig[j])) for l in range(j)))
        require(m[j] - Phi == F(3 ** sig[j - 1] * Y, 2 ** (j + sig[j])), 'lemmas_zt: m[j] - Phi == F(3 ** sig[j - 1] * Y, 2 ** (j + sig[j]))')
    return (J, w)
random.seed(1)
n = 0
mx = 0
for _ in range(200000):
    Y = random.randrange(2, 2 ** 60)
    res = check(Y)
    if res:
        n += 1
        mx = max(mx, res[0])
print('checked prefixes with >=3 toll-one steps:', n, 'max steps:', mx)
