"""Check the 3-adic valuation lemma and the net-debt denominator formula
for suffix-period shadows in the binary laboratory.

Lemma V:   v3(z_N - z_{N-L}) = 5(m_L - L) + 2, m_L = longest L-periodic suffix
           (when m_L < N).
Prop N:    v3(den w_(N,L)) = max(K_N + 3 - 5 m_L, 0) (when m_L < N),
           and 0 when the whole word is L-periodic.
"""

import random
from fractions import Fraction as Fr

from .obligations import require

BLK = {0: "1101110", 1: "1110110"}
c = {0: 172, 1: 136}


def S(z):
    return 3 * z // 2 if z % 2 == 0 else (z + 1) // 2


def least_source(word):
    N = len(word)
    C = sum((243 ** (N - 1 - i) * 128**i * c[s] for i, s in enumerate(word)))
    M = 2 ** (7 * N)
    r = -C * pow(243, -N, M) % M
    return r if r > 0 else M


def follows(z, word):
    for s in word:
        for b in BLK[s]:
            if (z % 2 == 0) != (b == "1"):
                return False
            z = S(z)
    return True


def v3(x):
    x = abs(x)
    if x == 0:
        return 10**9
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k


def v3den(q):
    return v3(Fr(q).denominator)


def m_L(word, L):
    N = len(word)
    m = L
    while m < N and word[N - 1 - m] == word[N - 1 - m + L]:
        m += 1
    return m


def check(word):
    N = len(word)
    r = least_source(word)
    require(follows(r, word), "least source does not follow word")
    zs = [r]
    for s in word:
        zs.append((243 * zs[-1] + c[s]) // 128)
    R0 = 13 * r - c[word[0]]
    require(R0 % 128 == 0, "R0 % 128 == 0")
    R0 //= 128
    T = 7 * (N - 1)
    z = R0
    letters = []
    for _ in range(T):
        letters.append(1 if z % 2 == 0 else 0)
        z = S(z)
    ZN = z
    O = sum(letters)
    K = 5 * (N - 1) - O
    out = []
    for L in range(1, N + 1):
        j = N - L
        w = word[j:]
        Cw = sum((243 ** (L - 1 - i) * 128**i * c[s] for i, s in enumerate(w)))
        p = Fr(-Cw, 243**L - 128**L)
        a = p
        for s in reversed(word[:j]):
            a = (128 * a - c[s]) / 243
        A = (13 * a - c[word[0]]) / 128
        x = A
        for b in letters:
            x = Fr(3, 2) * x if b == 1 else (x + 1) / 2
        require(
            x == ZN - Fr(13 * 3**O * (zs[N] - zs[j]), 243**j * (243**L - 128**L)),
            "x == ZN - Fr(13 * 3 ** O * (zs[N] - zs[j]), 243 ** j * (243 ** L - 128 ** L))",
        )
        m = m_L(word, L)
        e = v3den(x)
        if m < N:
            pred = max(K + 3 - 5 * m, 0)
            vz = v3(zs[N] - zs[j])
            okV = vz == 5 * (m - L) + 2
        else:
            pred = 0
            okV = True
        out.append((L, m, e, pred, okV, x.denominator, abs(x.numerator)))
    return (r, K, out)


def main():
    random.seed(1)
    bad = 0
    tested = 0
    worst = []
    words = []
    for N in range(2, 13):
        for _ in range(40):
            words.append([random.randint(0, 1) for _ in range(N)])
    for N in (20, 30, 40):
        for per in ([0], [1], [0, 1], [0, 0, 1], [1, 1, 0, 1]):
            for pre in range(0, 8):
                body = [random.randint(0, 1) for _ in range(pre)]
                words.append(body + (per * N)[: N - pre])
    for N in (30, 50, 70):
        for _ in range(15):
            words.append([random.randint(0, 1) for _ in range(N)])
    for word in words:
        r, K, out = check(word)
        for L, m, e, pred, okV, den, num in out:
            tested += 1
            if e != pred or not okV:
                bad += 1
                if len(worst) < 10:
                    worst.append(
                        dict(
                            word="".join(map(str, word)),
                            L=L,
                            m=m,
                            e=e,
                            pred=pred,
                            okV=okV,
                            K=K,
                        )
                    )
    require(bad == 0, "ternary valuation and net-debt formula")
    return dict(words=len(words), shadows=tested, mismatches=bad)
