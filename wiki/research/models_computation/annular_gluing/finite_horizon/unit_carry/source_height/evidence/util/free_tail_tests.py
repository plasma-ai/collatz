"""Sharp prefix-envelope check and coherent positive rational completion."""

import itertools
import json
from bisect import bisect_right
from pathlib import Path
from fractions import Fraction
from util.source_cells import Word, step, ROOT


def extension_words(A, target):
    if A > target:
        yield ()
    else:
        for a in range(1, target - A + 2):
            for tail in extension_words(A + a, target):
                yield ((a,) + tail)


checks = 0
for ell in [1, 2, 3]:
    for word in itertools.product([1, 2, 3], repeat=ell):
        W = Word(word)
        for t in range(1, ell + 1):
            for K0 in range(max(0, W.A[-1] - 2), W.A[-1] + 4):
                for Kt in range(max(W.A[t], W.A[-1] - 2), W.A[-1] + 4):
                    j0 = bisect_right(W.A, K0) - 1
                    jt = bisect_right(W.A, Kt) - 1
                    mu0 = max(W.w[: j0 + 1])
                    known = max(W.w[t : jt + 1])
                    upper = known
                    if W.A[-1] <= Kt:
                        upper = max(upper, W.w[-1] + 9 * (Kt - W.A[-1]))
                    predicted = min(9 * max(0, Kt - K0), upper - mu0)
                    best = None
                    for tail in extension_words(W.A[-1], max(K0, Kt)):
                        X = Word(word + tail)
                        j0x = bisect_right(X.A, K0) - 1
                        jtx = bisect_right(X.A, Kt) - 1
                        gain = max(X.w[t : jtx + 1]) - max(X.w[: j0x + 1])
                        best = gain if best is None else max(best, gain)
                    if best != predicted:
                        raise AssertionError((word, t, K0, Kt, best, predicted))
                    checks += 1
pass


def log2_ratio_floor(p, q):
    h = p.bit_length() - q.bit_length()
    if p < q << h if h >= 0 else p << -h < q:
        h -= 1
    return h


def rational_completion(m):
    k = m.bit_length() - 1
    prefix = []
    A = 0
    n = m
    while True:
        nn, a = step(n)
        if A + a > k - 1:
            break
        prefix.append(a)
        A += a
        n = nn
    word = prefix + [1] * (20 * k + 40)
    W = Word(word)
    T = bisect_right(W.A, W.K(1, m)) - 1
    needed = max((W.K(t, m) for t in range(T + 1)))
    if W.A[-1] <= needed:
        word.extend([1] * (needed + 1 - W.A[-1]))
        W = Word(word)
    before = W.failure(m)
    if before is None or not before[0]:
        raise AssertionError(
            'free all-ones completion should fail at fixed real source'
        )
    r, M = W.residue()
    B = 100 * k + 100
    d = (M << B) + 1
    delta = (r - m) % M
    p = m * d + delta
    if delta <= 0 or delta >= M or p % 2 != 1 or (d % 2 != 1):
        raise AssertionError('positive odd rational approximation failed')
    numerators = [p]
    for a in word:
        z = 3 * numerators[-1] + d
        got = (z & -z).bit_length() - 1
        if got != a:
            raise AssertionError('rational source fails literal valuation word')
        numerators.append(z >> a)
    d16 = d**16
    Ks = [W.A[t] + log2_ratio_floor(numerators[t] ** 16, d16) for t in range(T + 1)]
    Tq = bisect_right(W.A, Ks[1]) - 1
    if Tq != T:
        raise AssertionError('shifted horizon changed under approximation')
    js = [bisect_right(W.A, K) - 1 for K in Ks]
    if any((j >= W.L for j in js)):
        raise AssertionError('incomplete rational closure')
    mus = [max(W.w[t : j + 1]) for t, j in enumerate(js)]
    ranks = [numerators[t] ** 10 << mus[t] - W.w[t] for t in range(T + 1)]
    if any((R < ranks[0] for R in ranks[1:])):
        raise AssertionError('coherent rational completion has a rank drop')
    if js != before[2]:
        raise AssertionError('horizon cell changed')
    if min(numerators) < 33 * d:
        raise AssertionError('rational completion left the stated core-avoiding domain')
    numerator = 3**T * p + W.C[T] * d
    denominator = 3**T * p
    if numerator**10 >= 2 * denominator**10:
        raise AssertionError('rational completion fails E_T<1/10')
    tail_ones = W.L - len(prefix)
    if numerators[len(prefix)] + d >= d << tail_ones + 1:
        raise AssertionError(
            'long rational ones tail unexpectedly passes integer run height'
        )
    return dict(
        source=m,
        k=k,
        prefix_letters=len(prefix),
        prefix_A=A,
        completion_length=W.L,
        completion_A=W.A[-1],
        denominator_bits=d.bit_length(),
        source_distance_less_than_power=-B,
        T=T,
        prefix_word=prefix,
        tail_ones=W.L - len(prefix),
        construction='M=2^(completion_A+1); d=M*2^B+1; p=m*d+((r-m) mod M)',
        B=B,
        all_literal_valuations_checked=True,
        all_complete_rank_comparisons_failed=True,
        minimum_floor=min(numerators) // d,
        small_unit_carry=True,
        violates_integer_ones_run_height=True,
    )


out = {'exact_free_tail_cases': checks, 'rational_completions': []}
for m in [1723519, 6649279, 10383226991]:
    row = rational_completion(m)
    out['rational_completions'].append(row)
    pass


def run_height_test(start, word, mult=3, add=1):
    ns = [start]
    for a in word:
        n, got = step(ns[-1], mult, add)
        if got != a:
            raise AssertionError('word mismatch in run-height control')
        ns.append(n)
    run = 0
    tested = 0
    violations = []
    for s in range(len(word) - 1, -1, -1):
        run = run + 1 if word[s] == 1 else 0
        if run:
            form = (mult - 2) * ns[s] + add
            if form != 0 and abs(form) < 2 ** (run + 1):
                violations.append(s)
            tested += 1
    return dict(run_starts=tested, violations=violations)


data = json.loads(
    (
        ROOT
        / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json'
    ).read_text()
)
q = Fraction(int(data['source_numerator']), int(data['source_denominator']))
out['L5013_ones_run_height'] = run_height_test(q, list(map(int, data['closure_word'])))
if out['L5013_ones_run_height']['violations']:
    raise AssertionError('L5013 should survive the local-period subclass')
out['native_ones_run_height'] = {}
for mult, add, m, period in [
    (3, -1, 5, 2),
    (3, -1, 17, 7),
    (5, 1, 13, 3),
    (5, 1, 17, 3),
]:
    word = []
    n = m
    for _ in range(2 * period):
        n, a = step(n, mult, add)
        word.append(a)
    row = run_height_test(m, word, mult, add)
    if row['violations']:
        raise AssertionError('native cycle violates valid run height')
    out['native_ones_run_height'][f'{mult},{add},{m}'] = row
pass
pass
