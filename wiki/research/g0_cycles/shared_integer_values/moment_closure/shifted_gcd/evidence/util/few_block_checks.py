"""Complete few-block check for L2762: no word with at most four blocks fails.

A word with m blocks 1^(a_i-1),(1+b_i) satisfies rho < m F 2^(-K/S_m) by L2732,
with S_m = sum_(j<m) log2(3)^j and F = 2^E/D.  L328 gives
E - K log2(3) > 1/(360 K^13.3), hence F < 1 + 520 K^13.3.  Exact integer
power comparisons close every K >= 2048.  L2731 places failures in
log2(3) < E/K < 2.  Every remaining (K,E) pair is enumerated over all m-block
words with gcd(b) >= 2 that end in a drop (tau is rotation invariant), and the
shifted denominator d = D/gcd(D,T_0) is compared with M = 2^H-1 and with the
sharp value 2^(H+1)-3.  Pair selection uses rational upper bounds for S_m
and exact integer powers; no floating-point comparison determines coverage.
"""

from fractions import Fraction
from math import gcd

S_UPPER = {1: Fraction(1), 2: Fraction(13, 5),
           3: Fraction(51, 10), 4: Fraction(91, 10)}
K_TAIL = 2048


def compositions(n, k):
    if k == 1:
        if n >= 1:
            yield (n,)
        return
    for x in range(1, n - k + 2):
        for rest in compositions(n - x, k - 1):
            yield (x,) + rest


def pairs_for(m):
    s = S_UPPER[m]
    a, b = s.numerator, s.denominator
    alpha_upper = Fraction(65, 41)
    if not (3**41 < 2**65 and sum(alpha_upper**j for j in range(m)) <= s):
        raise ArithmeticError('invalid upper bound for S_m')
    # ln(2) > 2(1/3 + 1/81 + 1/1215) > 9/13, so 360/ln(2) < 520.
    if not 2 * (Fraction(1, 3) + Fraction(1, 81) + Fraction(1, 1215)) > Fraction(9, 13):
        raise ArithmeticError('invalid lower bound for ln(2)')
    kt = K_TAIL
    # m F < 2084 K^14.  The power comparison holds at kt and propagates
    # because ((K+1)/K)^14 decreases with K.
    if not (2084 * kt**14)**a < 1 << (b * kt):
        raise ArithmeticError('tail base inequality failed')
    if not (kt + 1)**(14*a) < (1 << b) * kt**(14*a):
        raise ArithmeticError('tail monotonicity inequality failed')
    pairs = []
    for K in range(max(1, m), kt):
        # bit_length(3**K) is the least E with 2**E > 3**K.
        for E in range(max(K + 2*m, (3**K).bit_length()), 2*K):
            D = (1 << E) - 3**K
            # m F 2^(-K/s) < 1 iff the following integer inequality holds.
            if (m * (1 << E))**a < D**a * (1 << (b*K)):
                break  # F decreases with E, so this also closes every larger E.
            pairs.append((K, E))
    return s, kt, pairs


def check_pair(m, K, E):
    D = (1 << E) - 3**K
    p3 = [3**i for i in range(K)]
    drops = [b for b in compositions(E - K, m) if gcd(*b) >= 2]
    words = failures = sharp = 0
    worst = None
    for a in compositions(K, m):
        js = []
        c = 0
        for ai in a:
            c += ai
            js.append(c - 1)
        for b in drops:
            H = gcd(*b)
            M = (1 << H) - 1
            T0 = 0
            eb = 0
            for i in range(m):
                T0 += p3[K - 1 - js[i]] * (1 << (js[i] + eb)) * (((1 << b[i]) - 1) // M)
                eb += b[i]
            d = D // gcd(D, T0)
            words += 1
            failures += d < M
            sharp += d < (1 << (H + 1)) - 3
            ratio = (d, (1 << (H + 1)) - 3)
            if worst is None or ratio[0] * worst[1] < worst[0] * ratio[1]:
                worst = ratio
    return words, failures, sharp, worst


def shifted_denominator(word):
    """Return (H, d) for a word of exponents with exact H=gcd(e-1)>=1 and D>0."""
    K, E = len(word), sum(word)
    D = (1 << E) - 3**K
    if D <= 0:
        raise ValueError("word needs D>0")
    H = 0
    for e in word:
        H = gcd(H, e - 1)
    M = (1 << H) - 1
    T0 = 0
    ej = 0
    for j, e in enumerate(word):
        T0 += 3**(K - 1 - j) * (1 << ej) * (((1 << (e - 1)) - 1) // M)
        ej += e
    return H, D // gcd(D, T0)


def run():
    out = {'sharp_equality': {str(w): shifted_denominator(w)
                              for w in ([3], [1, 1, 3], [4], [1, 1, 1, 1, 4], [5], [6])}}
    for m in range(1, 5):
        s, kt, pairs = pairs_for(m)
        words = failures = sharp = 0
        worst = None
        for K, E in pairs:
            w, f, sv, wr = check_pair(m, K, E)
            words += w
            failures += f
            sharp += sv
            if wr is not None and (worst is None or wr[0] * worst[1] < worst[0] * wr[1]):
                worst = wr
        out[m] = dict(k_tail=kt, pairs=len(pairs), max_K=max((k for k, _ in pairs), default=0),
                      words=words, failures=failures, sharp_violations=sharp,
                      least_d_over_sharp=None if worst is None else f'{worst[0]}/{worst[1]}')
    return out


if __name__ == '__main__':
    import json
    print(json.dumps(run(), indent=1))
