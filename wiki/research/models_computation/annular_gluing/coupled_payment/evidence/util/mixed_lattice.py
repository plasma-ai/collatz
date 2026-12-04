"""Exact comparison denominators and exhaustive least-source pruning."""

from fractions import Fraction as F

from source_clock_checks import need, v2


def least_source(h, C):
    M = 2 * 8**h
    p = ((8**h - C) * pow(9**h, -1, M)) % M
    need(p > 0 and p % 2 == 1, "positive odd least source")
    return p


def cone_certificate(Y, M, low=0, high=1):
    """Minimum odd d with a=Y*d-M*k in [low*d,high*d].

    A rational k/d must lie in [(Y-1)/M,Y/M]. A jumped Stern--Brocot
    search gives the minimum-denominator rational. If that denominator
    is even, the minimum odd one is found among the first interior
    mediants adjacent to it on either side. All inequalities are exact.
    """
    Y %= M
    if low <= Y <= high:
        return Y, 1
    need(high < Y < M and Y % 2 == 0, "nonzero even residue")
    ln, ld, rn, rd = 0, 1, 1, 0
    lo, hi = Y - high, Y - low
    while True:
        n, d = ln + rn, ld + rd
        if M * n < lo * d:
            # Largest number of right additions that remains below lo/M.
            k = (lo * ld - M * ln - 1) // (M * rn - lo * rd)
            need(k >= 1, "left Stern--Brocot jump")
            ln, ld = ln + k * rn, ld + k * rd
        elif M * n > hi * d:
            k = (M * rn - hi * rd - 1) // (hi * ld - M * ln)
            need(k >= 1, "right Stern--Brocot jump")
            rn, rd = rn + k * ln, rd + k * ld
        else:
            break
    if d % 2 == 1:
        return Y * d - M * n, d
    candidates = []
    left_gap = M * n - lo * d
    if left_gap > 0:
        gap = lo * ld - M * ln
        k = max(1, (gap + left_gap - 1) // left_gap)
        candidates.append((k * n + ln, k * d + ld))
    right_gap = hi * d - M * n
    if right_gap > 0:
        gap = M * rn - hi * rd
        k = max(1, (gap + right_gap - 1) // right_gap)
        candidates.append((k * n + rn, k * d + rd))
    need(candidates, "an odd-denominator interior fraction exists")
    n, d = min(candidates, key=lambda pair: pair[1])
    a = Y * d - M * n
    need(d % 2 == 1 and low*d <= a <= high*d and (Y * d - a) % M == 0,
         "odd cone certificate")
    return a, d


def self_check():
    count = 0
    for e in range(2, 11):
        M = 1 << e
        for Y in range(0, M, 2):
            a, d = cone_certificate(Y, M)
            direct = next(j for j in range(1, M + 2, 2) if Y * j % M <= j)
            need(d == direct, f"minimum odd denominator {Y,M,d,direct}")
            need(a == Y*d % M, "cone numerator")
            count += 1
    return count


def native_replay(p, motifs):
    n = p
    for tag in motifs:
        for a in ((1, 2) if tag == "f" else (1, 1, 2, 2)):
            need(v2(3*n+1) == a, "native word at one original")
            n = (3*n+1) >> a
    return n


def clock_search(max_h):
    """Exhaustive source-pruned proof of MC2 for weights <= max_h.

    A descendant's least positive source cannot be less than its prefix's.
    Prune once Y >= 2**max_h; that prefix and all possible descendants of
    allowed weight then satisfy MC2. No random/beam omission is used.
    """
    cutoff = 1 << max_h
    inverses = {h:pow(9**h,-1,2*8**h) for h in range(max_h+1)}
    stack = [(0,0,())]
    examined = 0
    pruned = 0
    max_unpruned = (0,None)
    failures = []
    while stack:
        h,C,word = stack.pop()
        if h:
            M = 2*8**h
            p = ((8**h-C)*inverses[h])%M
            Y = p+5
            examined += 1
            if Y < 1 << h:
                failures.append({"p":p,"h":h,"word":"".join(word)})
                break
            if Y >= cutoff:
                pruned += 1
                continue
            if h > max_unpruned[0]:
                max_unpruned = h,{"p":p,"word":"".join(word)}
        if h+1 <= max_h:
            stack.append((h+1,9*C+8**h*5,word+("f",)))
        if h+2 <= max_h:
            stack.append((h+2,81*C+8**h*73,word+("g",)))
    uncensored = max_unpruned[0]+2 <= max_h and not failures
    return {"max_weight":max_h,"examined":examined,"pruned":pruned,
            "max_unpruned":max_unpruned,"MC2_failures":failures,
            "scope":"all words of weight <= max_weight by monotone source pruning",
            "source_range_tree_uncensored":uncensored,
            "native_source_range":"positive odd p with p+5 < 2^max_weight",
            "native_maximum_completed_weight":max_unpruned[0] if uncensored else None}
