"""Exact native burst arithmetic; all inputs are finite words or integers."""
import random
from fractions import Fraction as F
from math import gcd

def v2(n):
    n = abs(n)
    if n == 0:
        return 10**9
    return (n & -n).bit_length() - 1

def min_assignment(cost):
    n = len(cost)
    INF = float('inf')
    u, v, p, way = [0] * (n + 1), [0] * (n + 1), [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [INF] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], INF, -1
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    return sum(cost[p[j] - 1][j - 1] for j in range(1, n + 1))

def setup(word, q=3):
    """word: list of (k,e). Returns a, K, scaled q_t (q_t * q^K_T), V mod 2^a_T, T."""
    T = len(word) - 1
    a, K = [0], [0]
    for j in range(T):
        K.append(K[-1] + word[j][0])
        a.append(a[-1] + word[j][1] + word[j + 1][0])
    KT = K[T]
    Qs = [0]
    for j in range(T):
        Qs.append(Qs[-1] + (2 ** word[j][1] - 1) * 2 ** a[j] * q ** (KT - K[j + 1]))
    mod = 2 ** a[T]
    V = (-Qs[T] * pow(q, -KT, mod)) % mod
    return a, K, Qs, V, T

def words(kind, n, seed=0):
    rng = random.Random(seed)
    if kind == 'thue_morse':
        ks = [2 + bin(i).count('1') % 2 for i in range(n)]
    elif kind == 'golden':
        th = (5 ** 0.5 - 1) / 2
        ks = [2 + int((i + 2) * th) - int((i + 1) * th) for i in range(n)]
    elif kind == 'period_doubling':
        w = [0]
        while len(w) < n:
            w = sum(([0, 1] if x == 0 else [0, 0] for x in w), [])
        ks = [2 + x for x in w[:n]]
    elif kind == 'balanced_blocks':
        ks = []
        while len(ks) < n:
            ks += rng.choice([[2, 3], [3, 2]])
        ks = ks[:n]
    elif kind == 'iid':
        ks = [rng.choice([2, 3]) for _ in range(n)]
    elif kind == 'long_runs':
        ks, c = [], 2
        while len(ks) < n:
            ks += [c] * rng.randint(1, 12)
            c = 5 - c
        ks = ks[:n]
    elif kind == 'rudin_shapiro':
        ks = []
        for i in range(n):
            x, cnt, prev = i, 0, 0
            while x:
                bit = x & 1
                if bit and prev:
                    cnt += 1
                prev = bit
                x >>= 1
            ks.append(2 + cnt % 2)
    elif kind == 'rot2':
        t1, t2 = 2 ** 0.5 - 1, (3 ** 0.5) / 2 - 0.5
        ks = [2 + (((i * t1) % 1 < 0.5) ^ ((i * t2) % 1 < 0.5)) for i in range(n)]
    elif kind == 'morphic_abbb':
        # a -> abb, b -> ba (primitive, zero entropy); letters a=2, b=3
        w = 'a'
        while len(w) < n:
            w = ''.join('abb' if c == 'a' else 'ba' for c in w)
        ks = [2 if c == 'a' else 3 for c in w[:n]]
    elif kind == 'random_rot2':
        # positive-entropy control of the same density: iid with P(3)=1/2 but resampled every 2 letters as 23/32
        ks = []
        while len(ks) < n:
            ks += rng.choice([[2, 3], [3, 2]])
        ks = ks[:n]
    else:
        raise ValueError(kind)
    return [(k, 1) for k in ks]

def require(value, label):
    if not value:
        raise ArithmeticError(label)

def source(word):
    a, K, Qs, _, T = setup(word)
    modulus = 1 << (a[T] + 1)
    V = ((1 << a[T]) - Qs[T]) * pow(3, -K[T], modulus) % modulus
    v = V
    for j in range(T):
        k, e = word[j]
        require(v > 0 and v % 2, "odd positive original cofactor")
        require(v2(3 ** k * v - 1) == e, "complete native even conductor")
        y = (3 ** k * v - 1) // (1 << e)
        require(v2(y + 1) == word[j + 1][0], "complete next odd conductor")
        v = (y + 1) // (1 << word[j + 1][0])
    return V

def actual(n0, length, q=3, carry=1):
    n, word, vs = n0, [], []
    for _ in range(length):
        y = (q-2)*n + carry
        k = v2(y)
        v = y >> k
        x = q**k * v - carry
        e = v2(x)
        nn = x // ((q-2) * (1 << e))
        require(nn > 0 and nn % 2, "native positive endpoint")
        n = nn
        word.append((k,e))
        vs.append(v)
    return word, vs

def evaluate(coeff, x):
    acc = F(0)
    for c in reversed(coeff):
        acc = acc*x+c
    return acc
