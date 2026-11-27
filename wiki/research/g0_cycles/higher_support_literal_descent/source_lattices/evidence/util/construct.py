"""Finite full-local-image enumeration; no uniform nonemptiness is claimed."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import gcd, lcm
from sympy import Matrix
from .arithmetic import literal
from .common import CASES, need, prefix, period


def compositions(A, K):
    for cuts in combinations(range(1, A), K - 1):
        ss = (0,) + cuts + (A,)
        yield tuple((ss[i + 1] - ss[i] for i in range(K)))


def canonical(v):
    return min((v[i:] + v[:i] for i in range(len(v))))


def verify(w, v, m, b, B, c):
    K, A = (len(w), sum(w))
    S, H = (prefix(w), prefix(v))
    X, Y = (literal(w, m, b), literal(v, m, b))
    D = abs(2**A - m**K)
    need(
        min(B) >= 0 and all((gcd(z.denominator, D) == 1 for z in B)),
        "min(B) >= 0 and all((gcd(z.denominator, D) == 1 for z in B))",
    )
    need(
        len(set(((j - c[j]) % K for j in range(K)))) == K,
        "len(set(((j - c[j]) % K for j in range(K)))) == K",
    )
    E = []
    for j in range(K):
        Z = sum((B[t] * Q(2) ** S(j - t) for t in range(K)))
        need(
            Z == Q(m) ** c[j] * Q(2) ** H(j - c[j]),
            "Z == Q(m) ** c[j] * Q(2) ** H(j - c[j])",
        )
        weighted = sum((B[t] * Q(2) ** S(j - t) * X[(j - t) % K] for t in range(K))) / Z
        crossing = Q(0)
        span = max(c) - min(c)
        for i in range(j - span + 1, j + span):
            sig = i - c[i % K]
            sigj = j - c[j]
            if i > j and sig < sigj:
                crossing += Q(m) ** (sigj - sig - 1) * Q(2) ** (H(sig) - H(sigj))
            if i < j and sig > sigj:
                crossing -= Q(m) ** (sigj - sig - 1) * Q(2) ** (H(sig) - H(sigj))
        need(
            Y[(j - c[j]) % K] == weighted + b * crossing,
            "Y[(j - c[j]) % K] == weighted + b * crossing",
        )
        E.append(crossing)
    need(
        X[0].denominator % Y[0].denominator == 0,
        "X[0].denominator % Y[0].denominator == 0",
    )
    k = -c[0] % K
    Z = Q(m) ** c[0] * Q(2) ** H(-c[0])
    alpha = sum((B[t] * Q(m) ** (-t) for t in range(K))) / Z
    gamma = Y[k] - alpha * X[0]
    initial = (alpha, gamma)
    need(
        gcd(alpha.denominator, D) == gcd(gamma.denominator, D) == 1,
        "gcd(alpha.denominator, D) == gcd(gamma.denominator, D) == 1",
    )
    for i in range(K):
        e = v[(i + k) % K]
        aa = alpha * Q(2) ** (w[i] - e)
        gg = (m * gamma + b * (1 - alpha)) / 2**e
        need(
            (m * gamma + b) / 2**e == aa * Q(b, 2 ** w[i]) + gg,
            "(m * gamma + b) / 2 ** e == aa * Q(b, 2 ** w[i]) + gg",
        )
        need(
            Q(m) * alpha / 2**e == aa * Q(m, 2 ** w[i]),
            "Q(m) * alpha / 2 ** e == aa * Q(m, 2 ** w[i])",
        )
        need(
            aa * X[(i + 1) % K] + gg == Y[(i + k + 1) % K],
            "aa * X[(i + 1) % K] + gg == Y[(i + k + 1) % K]",
        )
        alpha, gamma = (aa, gg)
    need((alpha, gamma) == initial, "(alpha, gamma) == initial")
    den = lcm(*(z.denominator for z in B))
    ints = [int(z * den) for z in B]
    common = gcd(*ints)
    ints = [z // common for z in ints]
    return dict(
        target=v,
        target_primitive=period(v),
        carries=c,
        B=list(map(str, B)),
        source_q=X[0].denominator,
        target_q=Y[0].denominator,
        source_max=str(max(map(abs, X))),
        target_max=str(max(map(abs, Y))),
        rank_down=(period(v), max(map(abs, Y))) < (period(w), max(map(abs, X))),
        E=list(map(str, E)),
        alpha=str(initial[0]),
        gamma=str(initial[1]),
        integer_filter=ints,
    )


def run(name, folded=False, all_results=False, rank_labels=False):
    w, m, b = CASES[name]
    K, A = (len(w), sum(w))
    d = gcd(K, A) if folded else 1
    k, a = (K // d, A // d)
    S = prefix(w)
    X = literal(w, m, b)
    q = X[0].denominator
    M = Matrix(
        k,
        k,
        lambda j, r: sum(Q(2) ** (a * lap + S(j - r - k * lap)) for lap in range(d)),
    )
    need(M.det() != 0, "M.det() != 0")
    inv = M.inv()
    den = lcm(*(int(x.q) for x in inv))
    nums = [[int(inv[t, j] * den) for j in range(k)] for t in range(k)]
    D = abs(2**A - m**K)
    rem = den
    Dpart = 1
    while (g := gcd(rem, D)) > 1:
        Dpart *= g
        rem //= g
    candidates = []
    stats = Counter()
    for small in compositions(a, k):
        if small != canonical(small):
            continue
        v = small * d
        stats["canonical_words"] += 1
        if canonical(v) == canonical(w):
            continue
        Y = literal(v, m, b)
        if q % Y[0].denominator:
            continue
        stats["compatible_changed_words"] += 1
        if (period(v), max(map(abs, Y))) >= (period(w), max(map(abs, X))):
            continue
        candidates.append((max(map(abs, Y)), small, v))
    candidates.sort()
    stats["compatible_lower_words"] = len(candidates)
    witnesses = []
    if rank_labels:
        need(d == 1, "d == 1")
        ranks = tuple((sorted(X).index(x) for x in X))
        ps = [ranks, tuple((k - 1 - r for r in ranks))]
    else:
        ps = list(permutations(range(k)))
    for _, base_small, base_v in candidates:
        rootings = list(
            dict.fromkeys((base_small[r:] + base_small[:r] for r in range(k)))
        )
        for small in rootings:
            v = small * d
            H = prefix(v)
            table = [[m**c * 2 ** (H(j - c) + a) for c in range(k)] for j in range(k)]
            for p in ps:
                c = tuple(((j - p[j]) % k for j in range(k)))
                U = [table[j][c[j]] for j in range(k)]
                stats["label_pairs"] += 1
                Bn = []
                for row in nums:
                    z = sum((x * u for x, u in zip(row, U)))
                    if z < 0:
                        break
                    Bn.append(z)
                if len(Bn) < k:
                    continue
                stats["nonnegative"] += 1
                if any((z % Dpart for z in Bn)):
                    continue
                stats["local"] += 1
                B0 = [Q(z, den * 2**a) for z in Bn]
                B = [B0[t % k] * 2 ** (a * (t // k)) for t in range(K)]
                cert = verify(w, v, m, b, B, c * d)
                cert["small_word"] = small
                witnesses.append(cert)
                if not all_results:
                    break
            if witnesses and (not all_results):
                break
        if witnesses and (not all_results):
            break
    data = dict(
        name=name,
        source=w,
        m=m,
        b=b,
        folded=folded,
        rank_labels=rank_labels,
        method="source-only enumeration of full local image lattice",
        scope="canonical c_j=(j-p_j) modulo reduced K; every target rooting",
        statistics=dict(stats),
        inverse_D_part=Dpart,
        witnesses=witnesses,
    )
    return data
