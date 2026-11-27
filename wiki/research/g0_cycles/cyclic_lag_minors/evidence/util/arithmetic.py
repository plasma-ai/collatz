"""First test, part 1: calibrations, phase-pair divisors, perturbations, lifts.

All arithmetic exact (int / Fraction).
"""

from fractions import Fraction as F
from math import gcd
import itertools, sys


def cycle(word, mult=3, offset=1):
    """Return (D, Seff, labels) with D*x0 = Seff, mult*x+offset = 2^a x'."""
    S, A = (0, 0)
    for a in word:
        S = mult * S + (1 << A)
        A += a
    D = (1 << A) - mult ** len(word)
    Seff = offset * S
    x = F(Seff, D)
    labels = []
    for a in word:
        labels.append(x)
        x = (mult * x + offset) / (1 << a)
    if not x == labels[0]:
        raise RuntimeError("no closure")
    return (D, Seff, labels)


def v(n, p):
    n = abs(n)
    if n == 0:
        return 10**9
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def core6(n):
    n = abs(n)
    if not n:
        raise RuntimeError("exact evidence obligation failed")
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def N(r):
    r = F(r)
    if r == 0:
        return F(0)
    return F(core6(r.numerator), core6(r.denominator))


def contexts(word, i, j):
    K = len(word)
    L = 0
    while L < K and word[(i - 1 - L) % K] == word[(j - 1 - L) % K]:
        L += 1
    f = 0
    while f < K and word[(i + f) % K] == word[(j + f) % K]:
        f += 1
    B = sum((word[(i + k) % K] for k in range(f)))
    return (L, f, B)


def pair_report(name, word, mult=3, offset=1):
    D, S, x = cycle(word, mult, offset)
    q = max((xx.denominator for xx in x))
    K = len(word)
    best = None
    rows = []
    for i, j in itertools.combinations(range(K), 2):
        L, f, B = contexts(word, i, j)
        diff = q * (x[i] - x[j])
        if not diff.denominator == 1:
            raise RuntimeError("exact evidence obligation failed")
        diff = int(diff)
        div = abs(mult) ** L * 2**B
        if not diff % div == 0:
            raise RuntimeError((name, i, j))
        rows.append((i, j, L, B, v(diff, 2), v(diff, abs(mult)), diff))
        if best is None or div > best[0]:
            best = (div, i, j, L, B)
    span = q * (max(x) - min(x))
    print(
        f"{name}: word={word} mult={mult} offset={offset} D={D} S={S} q={q} labels={[str(t) for t in x]}"
    )
    print(
        f"   strongest pair divisor m^L*2^B={best[0]} (pair {best[1]},{best[2]} L={best[3]} B={best[4]}), scaled span={span}"
    )
    if K <= 8:
        for r in rows:
            print(
                f"   pair {r[0]},{r[1]}: L={r[2]} B={r[3]} v2={r[4]} vm={r[5]} q*diff={r[6]}"
            )
    return (D, S, x, q)


def tri(x, rows, lag):
    K = len(x)
    M = [[F(1), x[i], x[(i + lag) % K]] for i in rows]
    return det(M)


def det(M):
    M = [[F(x) for x in row] for row in M]
    n = len(M)
    d = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            M[c], M[p] = (M[p], M[c])
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                for k in range(c, n):
                    M[r][k] -= f * M[c][k]
    return d


def main():
    print("=== Calibrations ===")
    D, S, x, q = pair_report("19/5", [1, 1, 3])
    th = tri(x, [0, 1, 2], 1)
    print(
        f"   mixed triangle (1,x_i,x_i+1) rows 0,1,2: det={th}, N={N(th)}, cleared det={th * q**2}, N={N(th * q**2)}"
    )
    D, S, x, q = pair_report("5/7", [1, 3])
    g = x[1] - x[0]
    print(f"   base gap x1-x0={g}, N={N(g)}, cleared={g * q}, N={N(g * q)}")
    pair_report("19/5 cleared (3x+5)", [1, 1, 3], 3, 5)
    pair_report("5/7 cleared (3x+7)", [1, 3], 3, 7)
    print("=== Native controls ===")
    pair_report("3x-1 through 5", [1, 2], 3, -1)
    pair_report("3x-1 through 17", [1, 1, 1, 2, 1, 1, 4], 3, -1)
    pair_report("5x+1 through 13", [1, 1, 5], 5, 1)
    pair_report("5x+1 through 17", [1, 3, 3], 5, 1)
    pair_report("neg 3x+1 through -1", [1], 3, 1) if False else None
    pair_report("neg 3x+1 through -5", [1, 2], 3, 1)
    pair_report("neg 3x+1 through -17", [1, 1, 1, 2, 1, 1, 4], 3, 1)
    print("=== Perturbations (1,1,3+2*3^(N-1)) ===")
    _, _, x0 = cycle([1, 1, 3])
    for n in range(1, 5):
        w = [1, 1, 3 + 2 * 3 ** (n - 1)]
        D, S, x = cycle(w)
        q = max((t.denominator for t in x))
        mod = 3**n
        agree = all(((a - b).numerator % mod == 0 for a, b in zip(x, x0)))
        shift1 = sum((1 for i in range(3) if w[i] == w[(i + 1) % 3]))
        th = tri(x, [0, 1, 2], 1)
        print(
            f"N={n}: word={w} D={D} S={S} q={q} labels agree mod 3^{n} with 19/5: {agree}; shift-one agreements={shift1}; triangle det={th} N={float(N(th)):.6g} cleared N={N(th * q**2)}"
        )
    print("=== Integer lifts of 19/5 closing modulo 3^N ===")
    word = [1, 1, 3]
    for n in range(3, 9):
        mod = 2 ** (5 + 1) * 3**n
        x0n = F(19, 5)
        start = 19 * pow(5, -1, mod) % mod
        traj = [start]
        y = start
        for a in word:
            t = 3 * y + 1
            if not v(t, 2) == a:
                raise RuntimeError((n, y, a))
            y = t >> a
            traj.append(y)
        defect = traj[-1] - traj[0]
        if not (defect % 3**n == 0 and defect != 0):
            raise RuntimeError("exact evidence obligation failed")
        print(
            f"N={n}: trajectory {traj}, endpoint defect {defect} (= {defect // 3**n} * 3^{n})"
        )


if __name__ == "__main__":
    main()
