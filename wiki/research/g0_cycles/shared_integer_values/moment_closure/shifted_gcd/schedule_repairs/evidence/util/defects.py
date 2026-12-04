from tools import Checker
CHECKER = Checker(quiet=True)
def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm
from pathlib import Path
import json
OUT = {}

def close(word, H):
    M = 2 ** H - 1
    n, W, A, B = (0, 0, 1, 1)
    for e in word:
        require((2 ** (e - 1) - 1) % M == 0, '(2 ** (e - 1) - 1) % M == 0')
        n = 3 * n + B * ((2 ** (e - 1) - 1) // M)
        W = 3 * W + B
        A *= 3
        B *= 2 ** e
    require(2 * M * n == W + B - A, '2 * M * n == W + B - A')
    return (A, B, n, W)

def physical(word, H, n=None):
    A, B, raw, W = close(word, H)
    require(B > A, 'B > A')
    if n is not None:
        require(raw == n, 'raw == n')
    D = B - A
    g = gcd(D, W)
    q, x = (D // g, W // g)
    start = x
    low, G = (x, 0)
    for e in word:
        require(x % 2 == q % 2 == 1, 'x % 2 == q % 2 == 1')
        G = gcd(G, x + q)
        low = min(low, x)
        value = 3 * x + q
        require(value % 2 ** e == 0 and value // 2 ** e % 2 == 1, 'value % 2 ** e == 0 and value // 2 ** e % 2 == 1')
        x = value // 2 ** e
    require(x == start, 'x == start')
    d = D // gcd(D, raw)
    require(G * d == 2 * q * (2 ** H - 1), 'G * d == 2 * q * (2 ** H - 1)')
    return (d, low > q)

def two_defects():
    rows = []
    for H, block_len in ((2, 3), (3, 5), (3, 4), (4, 6), (5, 8), (6, 10), (6, 9)):
        P = (H + 1,) + (1,) * (block_len - 1)
        Q = (1, H + 1) + (1,) * (block_len - 2)
        a, b, cp, _ = close(P, H)
        aa, bb, cq, _ = close(Q, H)
        require((aa, bb) == (a, b) and cp - cq == 3 ** (block_len - 2), '(aa, bb) == (a, b) and cp - cq == 3 ** (block_len - 2)')
        A, B = (a * a, b * b)
        base, alpha, beta = (cq * (a + b), a * (cp - cq), b * (cp - cq))
        for p, q in ((3, 5), (5, 7), (7, 9)):
            m = p * q
            D = B ** m - A ** m
            L = lcm(B ** p - A ** p, B ** q - A ** q)
            F = D // L
            coeff = [base + alpha * (j % p == 0) + beta * (j % q == 0) for j in range(m)]
            weights = [A ** (m - 1 - j) * B ** j for j in range(m)]
            N = sum((c * w for c, w in zip(coeff, weights)))
            require(N % F == 0, 'N % F == 0')
            count = 0
            worst = None
            signs = Counter()
            for channel, period, gamma in ((0, p, alpha), (1, q, beta)):
                require(gcd(gamma, D) == 1, 'gcd(gamma, D) == 1')
                for i, j in combinations(range(m), 2):
                    ei = -1 if i % period == 0 else 1
                    ej = -1 if j % period == 0 else 1
                    delta = gamma * (ei * weights[i] + ej * weights[j])
                    changed = N + delta
                    h = j - i
                    surviving = gcd(F, changed)
                    if ei == ej:
                        require(surviving == 1, 'surviving == 1')
                        signs['same'] += 1
                    else:
                        require(surviving == gcd(F, B ** h - A ** h), 'surviving == gcd(F, B ** h - A ** h)')
                        require(surviving <= B ** gcd(m, h) - A ** gcd(m, h), 'surviving <= B ** gcd(m, h) - A ** gcd(m, h)')
                        signs['opposite'] += 1
                    d = D // gcd(D, changed)
                    require(d >= F // surviving, 'd >= F // surviving')
                    require(F > (B - A) ** 2 * B ** (m - p - q - 1), 'F > (B - A) ** 2 * B ** (m - p - q - 1)')
                    require(2 * m // 3 - p - q - 1 >= 1, '2 * m // 3 - p - q - 1 >= 1')
                    require(F // surviving > B * (B - A) ** 2 > 2 ** H - 1, 'F // surviving > B * (B - A) ** 2 > 2 ** H - 1')
                    count += 1
                    if worst is None or d < worst[0]:
                        worst = (d, channel, i, j, surviving)
            d, channel, i, j, surviving = worst
            word = []
            for k in range(m):
                first = (k % p == 0) ^ (channel == 0 and k in (i, j))
                second = (k % q == 0) ^ (channel == 1 and k in (i, j))
                word += (P if first else Q) + (P if second else Q)
            require(physical(tuple(word), H)[0] == d, 'physical(tuple(word), H)[0] == d')
            rows.append(dict(H=H, block_len=block_len, p=p, q=q, tests=count, signs=dict(signs), worst=[str(x) for x in worst], minimum_greater_than_one=physical(tuple(word), H)[1]))
    return rows

def coefficient_patterns():
    A, B = (729, 1024)
    alphabet = (354, 435, 450, 531)
    rows = []
    for p in (3, 5, 7):
        phi = (B ** p - A ** p) // (B - A)
        weights = [A ** (p - 1 - j) * B ** j for j in range(p)]
        best = (0, None, None)
        count = 0
        for c in product(alphabet, repeat=p):
            if len(set(c)) == 1:
                continue
            C = sum((x * y for x, y in zip(c, weights)))
            g = gcd(phi, C)
            d = (B ** p - A ** p) // gcd(B ** p - A ** p, C)
            require(d > 3, 'd > 3')
            count += 1
            if g > best[0]:
                best = (g, c, d)
        rows.append(dict(p=p, patterns=count, phi=str(phi), max_gcd=str(best[0]), witness=best[1], witness_denominator=str(best[2])))
    p = 5
    c0 = 3 * (B - A)
    c = (c0 + B, c0 - A, c0, c0, c0)
    C = sum((cj * A ** (p - 1 - j) * B ** j for j, cj in enumerate(c)))
    D = B ** p - A ** p
    require(C == 3 * D and all((0 < cj < A * B for cj in c)), 'C == 3 * D and all((0 < cj < A * B for cj in c))')
    z = 3
    values = []
    for cj in c:
        values.append(z)
        require((A * z + cj) % B == 0, '(A * z + cj) % B == 0')
        z = (A * z + cj) // B
    require(z == 3 and values == [3, 4, 3, 3, 3], 'z == 3 and values == [3, 4, 3, 3, 3]')
    return dict(tests=rows, changed_coefficient_control=dict(A=A, B=B, c=c, values=values, d=1))

def mixed_defects():
    rows = []
    for H, k in ((2, 3), (3, 5), (3, 4), (4, 6), (5, 8), (6, 10), (6, 9)):
        a, b = (3 ** k, 2 ** (k + H))
        cq = 2 * 3 ** (k - 2)
        gamma = 3 ** (k - 2)
        lower = Fraction(b * b - a * a, b) * (1 - Fraction(a, b) ** 15)
        require(lower > 2 ** H - 1, 'lower > 2 ** H - 1')
        for p, q in ((3, 5), (5, 7), (7, 9)):
            m = p * q
            D = b ** (2 * m) - a ** (2 * m)
            L = lcm(b ** (2 * p) - a ** (2 * p), b ** (2 * q) - a ** (2 * q))
            F = D // L
            switches = tuple((z for j in range(m) for z in (j % p == 0, j % q == 0)))
            weights = [a ** (2 * m - 1 - j) * b ** j for j in range(2 * m)]
            N = sum(((cq + gamma * x) * v for x, v in zip(switches, weights)))
            require(N % F == 0, 'N % F == 0')
            count = 0
            worst = None
            for i in range(0, 2 * m, 2):
                for j in range(1, 2 * m, 2):
                    ni, nj = (-1 if switches[i] else 1, -1 if switches[j] else 1)
                    changed = N + gamma * (ni * weights[i] + nj * weights[j])
                    h = abs(j - i)
                    g = gcd(2 * m, h)
                    require(g <= m, 'g <= m')
                    common = gcd(D, b ** h + (1 if ni == nj else -1) * a ** h)
                    require(common == b ** g + (1 if ni == nj else -1) * a ** g, 'common == b ** g + (1 if ni == nj else -1) * a ** g')
                    f = gcd(F, changed)
                    require(f == gcd(F, common) and f <= b ** m + a ** m, 'f == gcd(F, common) and f <= b ** m + a ** m')
                    den = D // gcd(D, changed)
                    require(Fraction(F, f) > lower and den >= Fraction(F, f), 'Fraction(F, f) > lower and den >= Fraction(F, f)')
                    count += 1
                    if worst is None or den < worst[0]:
                        worst = (den, i, j, f)
            rows.append(dict(H=H, k=k, p=p, q=q, tests=count, lower=str(lower), worst=[str(z) for z in worst]))
    return rows

def correlations():
    A, B = (3 ** 266, 2 ** 422)
    s = 0
    rows = []
    for k in range(1, 9):
        mod = 7 ** k
        alpha = A * pow(B, -1, mod) % mod
        beta = 3 * alpha * pow(2, -1, mod) % mod
        target = -pow(beta, -1, mod) % mod
        if k > 1:
            s = next((z for z in (s + d * 7 ** (k - 2) for d in range(7)) if pow(alpha, 3 * z, mod) == target))
        j, o = (3 * s, 3 * 7 ** (k - 1))
        require(pow(alpha, j, mod) == target, 'pow(alpha, j, mod) == target')

        def compose(f, g):
            return (f[0] * g[0] % mod, (f[0] * g[1] + f[1]) % mod)

        def power(a, n):
            answer, base = ((1, 0), (a, 1))
            while n:
                if n & 1:
                    answer = compose(base, answer)
                base = compose(base, base)
                n //= 2
            return answer
        f = (1, 0)
        for a, n in ((alpha, j + o), (beta, 1), (alpha, j), (beta, 1)):
            f = compose(power(a, n), f)
        require(f == (1, 0), 'f == (1, 0)')
        m = 2 * j + o + 2
        pairs = None
        if k <= 4:
            word = (0,) * (j + o) + (1,) + (0,) * j + (1,)
            rev = word[::-1]
            n = 2
            u = 1
            v = (1 - m) // 2
            y = 3 * pow(2, -1, mod) % mod
            t = pow(y, u, mod) * pow(alpha, -v, mod) % mod
            require(pow(t, m, mod) == y and pow(t, -n, mod) == alpha, 'pow(t, m, mod) == y and pow(t, -n, mod) == alpha')
            count = 0
            heights = []
            for h in range(m):
                if h:
                    count += word[-h]
                heights.append(m * count - n * h)
            sh = min(heights)
            weights = [pow(t, h - sh, mod) for h in heights]
            require(sum(weights) % mod == 0, 'sum(weights) % mod == 0')
            pairs = {str(a) + str(b): 0 for a, b in product((0, 1), repeat=2)}
            for h, z in enumerate(weights):
                pair = str(rev[h]) + str(rev[(h + 1) % m])
                pairs[pair] = (pairs[pair] + z) % mod
            require((pairs['11'] != 0) == (j == 0), "(pairs['11'] != 0) == (j == 0)")
            if j > 0:
                require(set(pairs.values()) == {0}, 'set(pairs.values()) == {0}')
            context_rows = []
            if j > 0:
                for length in (2, 3, 4, 8, 16, 64, 127):
                    require(length <= j + 1, 'length <= j + 1')
                    sums = {}
                    for h, z in enumerate(weights):
                        context = tuple((rev[(h + t) % m] for t in range(length)))
                        sums[context] = (sums.get(context, 0) + z) % mod
                    require(len(sums) == length + 1 and set(sums.values()) == {0}, 'len(sums) == length + 1 and set(sums.values()) == {0}')
                    context_rows.append(dict(length=length, contexts=len(sums), all_zero=True))
            else:
                context_rows = []
        else:
            context_rows = []
        rows.append(dict(k=k, j=j, order=o, length=m, pair_sums=pairs, T11_vanishes_structurally=j > 0, context_tests=context_rows))
    return rows
if __name__ == '__main__':
    for name, fn in [('two_defects', two_defects), ('mixed_defects', mixed_defects), ('coefficient_patterns', coefficient_patterns), ('correlations', correlations)]:
        OUT[name] = fn()
        print(name, 'passed', flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / 'defects.json').write_text(json.dumps(OUT, indent=2) + '\n')
