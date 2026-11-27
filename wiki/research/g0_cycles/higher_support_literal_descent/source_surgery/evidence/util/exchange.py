"""Exact exchange and burst identities, finite width remainder and greedy tests."""
from fractions import Fraction as F
from itertools import product
from common import check, phases, rank, primitive, canon, compositions, S_m
from selection import carry, parity, exponent_word, describe

def exchange_delta(u, m=3):
    return 2*(m-1)*carry(u, m) + 2**(len(u)+1) - m**sum(u)


def exact_checks():
    tested = 0
    for m in (3, 5):
        for length in range(13):
            ds = []
            by_weight = {}
            for u in product((0, 1), repeat=length):
                delta = exchange_delta(u, m)
                check(delta == carry((0,)+u+(1,), m) - carry((1,)+u+(0,), m),
                      "exchange polynomial identity")
                check(delta > 0, "strict exchange difference")
                ds.append(delta)
                by_weight.setdefault(sum(u), []).append(carry(u, m))
                tested += 1
            check(max(ds) == (m**(length+1)-2**(length+1))//(m-2),
                  "sharp exchange bound")
            for k, ns in by_weight.items():
                spread = (2**(length-k)-1)*(m**k-2**k)//(m-2)
                check(max(ns)-min(ns) == spread, "sharp burst bound")
                check(len(set(ns)) == len(ns), "fixed-count carry injection")
    return tested


def finite_width_remainder():
    exceptions = []
    positive_cells = 0
    # Every positive ordinary nontrivial source has K < A < 2K.
    # A=2K is retained too, so the fixed point appears as an explicit control.
    for a in range(2, 1024):
        bound = 3**(a//2)-2**(a//2)
        for k in range((a+1)//2, a):
            d = 2**a-3**k
            if d <= 0:
                continue
            positive_cells += 1
            if d <= bound:
                nums = sorted({S_m(w, 3) for w in compositions(a, k)})
                admitted = [list(w) for w in compositions(a, k) if S_m(w, 3) % d == 0]
                exceptions.append(dict(K=k, A=a, D=d, bound=bound,
                                       odd_cut_numerators=nums, admitted=admitted))
    # 3^5<2^8 and this dyadic-block comparison suffice above A=1024.
    check(3**5 < 2**8, "logarithm bound")
    check(F(2**10, 5) > 10+14*11, "large-A dyadic block base")
    return dict(positive_cells=positive_cells, exceptions=exceptions)


def greedy(name, w, m=3, b=1, desired_q=None):
    original_rank = rank(w, m, b)
    w = canon(w)
    xs = phases(w, m, b)
    if min(xs) <= 0:
        return dict(name=name, rejected="negative source")
    path = [describe(w, m, b)]
    native_rejections = 0
    repeated_rank_rejections = 0
    while True:
        bits = parity(w)
        source_q = phases(w, m, b)[0].denominator
        candidates = set()
        for i, a in enumerate(bits):
            if not a:
                continue
            for j, e in enumerate(bits):
                if e:
                    continue
                vbits = list(bits)
                vbits[i], vbits[j] = 0, 1
                candidates.add(canon(exponent_word(tuple(vbits))))
        accepted = []
        for v in candidates:
            ys = phases(v, m, b)
            if source_q % ys[0].denominator:
                native_rejections += 1
                continue
            # Work from the original primitive source, even after a presentation
            # has acquired a smaller primitive word.
            rv = rank(v, m, b)
            if rv >= rank(w, m, b) or rv >= original_rank:
                repeated_rank_rejections += 1
                continue
            if len(primitive(v)) == 1 or min(ys) <= 0:
                continue
            accepted.append((rv, v))
        if not accepted:
            break
        _, w = min(accepted)
        path.append(describe(w, m, b))
        check(len(path) <= 1000, "declared greedy path cap")
    result = dict(name=name, steps=len(path)-1, path=path,
                  native_rejections=native_rejections, rank_rejections=repeated_rank_rejections,
                  requested_cancellation_reached=(desired_q is None or
                                                  desired_q % path[-1]["conductor"] == 0))
    print("greedy", name, "steps", len(path)-1, "last", path[-1]["primitive_period"],
          path[-1]["conductor"], path[-1]["maximum"], flush=True)
    return result
