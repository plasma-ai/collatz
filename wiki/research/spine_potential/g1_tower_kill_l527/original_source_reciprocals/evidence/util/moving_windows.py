"""Moving windows at the same original integer, with literal ordinary replay.

The source-root controls are retained. Finite realizers are not infinite H1
witnesses, and the signed/quinary controls assert algebraic identities only.
"""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm
from .checking import require


def v(n, p):
    if not n:
        raise ValueError("valuation of zero")
    n = abs(n)
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def vf(q, p):
    return v(q.numerator, p) - v(q.denominator, p)


def out6(q):
    d = q.denominator
    for p in (2, 3):
        while d % p == 0:
            d //= p
    return d


def fixture(depths, words, p=3, bank=None):
    N, S, B = ([0], [0], [0])
    tolls = []
    for i, word in enumerate(words):
        A, o = (0, 0)
        for j, ch in enumerate(word):
            if ch == "O":
                A *= p
                o += 1
            else:
                A += 2**j
        K, D = (len(word) + depths[i + 1], depths[i] + o)
        tolls.append(A)
        B.append(p**D * B[-1] + 2 ** N[-1] * A)
        N.append(N[-1] + K)
        S.append(S[-1] + D)
    modulus = 2 ** (N[-1] + 1)
    if bank is None:
        bank = (2 ** N[-1] - B[-1]) * pow(p ** S[-1], -1, modulus) % modulus
        bank = bank or modulus
        while bank % p == 0:
            bank += modulus
    banks = [F(p**s * bank + b, 2**n) for n, s, b in zip(N, S, B)]
    require(
        all((m.denominator == 1 and m.numerator % 2 for m in banks)),
        "moving window: all((m.denominator == 1 and m.numerator % 2 for m in banks))",
    )
    banks = [int(m) for m in banks]
    Q = [F(b, p**s) for b, s in zip(B, S)]
    x = (2 ** depths[0] * bank - 1) // (p - 2)
    require(
        (p - 2) * x + 1 == 2 ** depths[0] * bank,
        "moving window: (p - 2) * x + 1 == 2 ** depths[0] * bank",
    )
    letters = 0
    for i, word in enumerate(words):
        for ch in "O" * depths[i] + word:
            require(
                bool(x % 2) == (ch == "O"), "moving window: bool(x % 2) == (ch == 'O')"
            )
            x = (p * x + 1) // 2 if ch == "O" else x // 2
            letters += 1
        require(
            (p - 2) * x + 1 == 2 ** depths[i + 1] * banks[i + 1],
            "moving window: (p - 2) * x + 1 == 2 ** depths[i + 1] * banks[i + 1]",
        )
    for ch in "O" * depths[-1]:
        require(x % 2, "moving window: x % 2")
        x = (p * x + 1) // 2
        letters += 1
    return dict(
        M=bank,
        depths=depths,
        words=words,
        p=p,
        N=N,
        S=S,
        B=B,
        banks=banks,
        Q=Q,
        tolls=tolls,
        letters=letters,
    )


def barycentric(poles):
    H = lcm(*(q.denominator for q in poles))
    aa = [int(H * q) for q in poles]
    P = [
        reduce(lambda x, y: x * y, (a - b for j, b in enumerate(aa) if i != j), 1)
        for i, a in enumerate(aa)
    ]
    V = lcm(*(abs(p) for p in P))
    c = [V // p for p in P]
    require(gcd(*c) == 1, "moving window: gcd(*c) == 1")
    return c


def check_windows(f):
    M, Q, N, S, p = (f[k] for k in ("M", "Q", "N", "S", "p"))
    tested = 0
    for a in range(len(Q) - 1):
        t = F(2 ** N[a], p ** S[a])
        for b in range(a + 1, len(Q)):
            local = [(q - Q[a]) / t for q in Q[a : b + 1]]
            c = barycentric(Q[a : b + 1])
            require(c == barycentric(local), "moving window: c == barycentric(local)")
            original = sum((F(ci, M + q) for ci, q in zip(c, Q[a : b + 1])))
            normalized = sum((F(ci, f["banks"][a] + q) for ci, q in zip(c, local)))
            require(
                original == normalized / t, "moving window: original == normalized / t"
            )
            require(vf(original, 2) == -N[b], "moving window: vf(original, 2) == -N[b]")
            require(
                out6(original) == out6(normalized),
                "moving window: out6(original) == out6(normalized)",
            )
            for j in range(b - a):
                require(
                    sum((ci * q**j for ci, q in zip(c, local))) == 0,
                    "moving window: sum((ci * q ** j for ci, q in zip(c, local))) == 0",
                )
            h = lcm(*(q.denominator for q in Q[a : b + 1]))
            rooted = sum(
                (ci * (h * q + h * M) / (M + q) for ci, q in zip(c, Q[a : b + 1]))
            )
            require(rooted == 0, "moving window: rooted == 0")
            tested += 1
    return tested


def pair_rows(f):
    M, N, S, Q, banks = (f[k] for k in ("M", "N", "S", "Q", "banks"))
    rows = []
    for a in range(len(Q) - 1):
        b = a + 1
        R = 1 / (M + Q[a]) - 1 / (M + Q[b])
        D = out6(R)
        require(
            gcd(banks[a], banks[b]) == 1, "moving window: gcd(banks[a], banks[b]) == 1"
        )
        require(
            banks[a] % 3 and banks[b] % 3,
            "moving window: banks[a] % 3 and banks[b] % 3",
        )
        require(D == banks[a] * banks[b], "moving window: D == banks[a] * banks[b]")
        require(
            D * R == F(3 ** S[a], 2 ** N[b]),
            "moving window: D * R == F(3 ** S[a], 2 ** N[b])",
        )
        lam_a, lam_b = (F(3 ** S[a], 2 ** N[a]), F(3 ** S[b], 2 ** N[b]))
        mu_a, mu_b = (F(f["B"][a], 2 ** N[a]), F(f["B"][b], 2 ** N[b]))
        slope = banks[b] * lam_a - banks[a] * lam_b
        constant = banks[b] * mu_a - banks[a] * mu_b
        require(
            slope == D * R and constant == -M * slope,
            "moving window: slope == D * R and constant == -M * slope",
        )
        rows.append(dict(a=a, b=b, R=str(R), D_out=D, paid_image=str(D * R)))
    return rows


def run():
    fast = fixture([6, 9, 13, 19], ["E"] * 3)
    seed7 = fixture([3, 1, 1, 1], ["E", "EE", "EEE"], bank=1)
    minus = fixture([2, 2, 2, 2], ["E"] * 3, bank=-1)
    five = fixture([2, 2, 2, 2], ["EEE"] * 3, p=5, bank=1)
    shallow = fixture([18, 33, 48, 63], ["EOO" * z + "E" for z in (7, 14, 21)])
    core = fixture([24, 25, 26, 27], ["EEOEEOOEEOEEOEEEEEE"] * 3)
    checks = sum((check_windows(f) for f in (fast, seed7, minus, five, shallow, core)))
    require(
        F(9 * (8 * seed7["M"] - 1 - 7), 4096) == 0,
        "moving window: F(9 * (8 * seed7['M'] - 1 - 7), 4096) == 0",
    )
    require(minus["banks"] == [-1] * 4, "moving window: minus['banks'] == [-1] * 4")
    require(five["banks"] == [1] * 4, "moving window: five['banks'] == [1] * 4")
    require(
        all((3 * fast["depths"][i + 1] <= 5 * fast["depths"][i] + 2 for i in range(3))),
        "moving window: all((3 * fast['depths'][i + 1] <= 5 * fast['depths'][i] + 2 for i in range(3)))",
    )
    report = {
        k: fast[k] for k in ("M", "depths", "words", "N", "S", "B", "banks", "letters")
    }
    report["pairs"] = pair_rows(fast)
    report["exact_window_checks"] = checks
    report["scope"] = (
        "Finite ordinary replay only; no infinite positive integer realization asserted."
    )
    return report
