"""Exact original-graph coefficients; no sampled integration or truncation."""

from collections import Counter, defaultdict
from fractions import Fraction

from tools import Checker

checker = Checker(quiet=True)


def require(condition, description):
    if not checker.check(description, bool(condition)):
        raise ValueError(description)


def orbit(n, a=3, c=1, count=1, repeat_stop=False):
    require(n > 0 and a >= 3 and a % 2 == 1 and c in (-1, 1), "orbit domain")
    xs, seen = [], set()
    for _ in range(count):
        if repeat_stop and n in seen:
            break
        require(n > 0, "positive ordinary source states")
        seen.add(n)
        xs.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return xs


def staircase(blocks):
    word = [b for k in range(1, blocks + 1) for b in [1] * k + [0]]
    slope, toll = 1, 0
    for t, odd in enumerate(word):
        if odd:
            slope, toll = 3 * slope, 3 * toll + (1 << t)
    modulus = 1 << len(word)
    n = (-toll * pow(slope, -1, modulus)) % modulus or modulus
    xs = orbit(n, count=len(word))
    require([x % 2 for x in xs] == word, "entire staircase parity word")
    return n


def multiply(left, right):
    out = defaultdict(int)
    for (t, x), c in left.items():
        for (v, y), d in right.items():
            out[t + v, x + y] += c * d
    return {key: value for key, value in out.items() if value}


def weight(xs, q):
    out = defaultdict(int)
    out[0, 0] = 1
    fibres = defaultdict(list)
    for t, x in enumerate(xs):
        fibres[x % q].append((t, x))
    for fibre in fibres.values():
        for t, x in fibre:
            for v, y in fibre:
                out[t - v, x - y] += 1
    return dict(out)


def weighted_square(C, A):
    return sum(c * d * A.get((t - v, x - y), 0)
               for (t, x), c in C.items() for (v, y), d in C.items())


def levels(xs, cubic=True, base=3):
    V, q, rows = weight(xs, 1), 1, []
    old_sum, best_sum = Fraction(0), Fraction(0)
    while any(x for _, x in V):
        A = {key: value for key, value in V.items() if key[1] % (base * q) == 0}
        require(A == weight(xs, base * q), "complete root-average fibre identity")
        if base == 3:
            C = {key: value for key, value in V.items() if (key[1] // q) % 3 == 1}
            factor = Fraction(8, 9)
            conjugate = {(-t, -x): value for (t, x), value in C.items()}
            require(V == A | C | conjugate, "three disjoint spatial Fourier classes")
        else:
            require(base == 2 and not cubic, "binary comparison scope")
            C = {key: value for key, value in V.items() if key not in A}
            factor = Fraction(1, 2)
        B = sum(value * value for value in C.values())
        D = weighted_square(C, A)
        old = factor * Fraction(B ** 3, D ** 2) if B else Fraction(0)
        row = {"k": len(rows), "B": B, "D": D, "old": str(old)}
        new = Fraction(0)
        if cubic and B:
            CA, CC = multiply(C, A), multiply(C, C)
            T0 = sum(value * CC.get((-t, -x), 0) for (t, x), value in C.items())
            T1 = sum(value * CC.get((-t, -x), 0) for (t, x), value in CA.items())
            U0 = 3 * D - 2 * T0
            U1 = 3 * sum(value * value for value in CA.values()) - 2 * T1
            require(U0 > 0 and U1 > 0, "positive cubic weighted measures")
            new = Fraction(U0 ** 4, 3 * U1 ** 3)
            row.update(T0=T0, T1=T1, U0=U0, U1=U1)
        row["new"] = str(new)
        rows.append(row)
        old_sum += old
        best_sum += max(old, new)
        V, q = A, base * q
    if len(set(xs)) == len(xs):
        require(V == {(0, 0): len(xs) + 1}, "distinct-state terminal weight")
    return rows, old_sum, best_sum, V


def fourth_moment(xs):
    N = len(xs)
    total, maximum = N * N, 0
    for p in range(1, N):
        counts = Counter(xs[t + p] - xs[t] for t in range(N - p))
        total += 2 * sum(value * value for value in counts.values())
        maximum = max(maximum, max(counts.values()))
    return total, maximum


def pair_sum_fourth(xs):
    counts = Counter((t + v, x + y) for t, x in enumerate(xs) for v, y in enumerate(xs))
    return sum(value * value for value in counts.values())
