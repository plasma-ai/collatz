"""Simultaneous free-tail optimum, through almost all the original horizon.

No integer source is asserted to have the completed word. The exact odd
rational q approaches the named integer from BELOW and retains its long
actual prefix. This is a test of information available to a prefix guard.
"""

import json
from bisect import bisect_right
from pathlib import Path
from util.source_cells import Word, analyse, step, H


def power_leq(U, V, e):
    return U <= V << e if e >= 0 else U << -e <= V


def log2_floor(p, q):
    h = p.bit_length() - q.bit_length()
    if p < q << h if h >= 0 else p << -h < q:
        h -= 1
    return h


def complete(m, ell, expected_failure=True):
    actual = analyse(m, detail=True)
    prefix = [actual['As'][i + 1] - actual['As'][i] for i in range(ell)]
    V = Word(prefix)
    K0 = H(m, 16)
    if not V.A[-1] <= K0:
        raise AssertionError('V.A[-1] <= K0')
    if not min(map(int, actual['ns'][: ell + 1])) >= 3:
        raise AssertionError("min(map(int, actual['ns'][:ell + 1])) >= 3")
    K = [V.K(t, m) for t in range(ell + 1)]
    M0 = max(V.w)
    predicted = []
    certificates = []
    for t in range(1, ell + 1):
        end = min(ell, bisect_right(V.A, K[t]) - 1)
        Mt = max(V.w[t : end + 1])
        Ft = Mt
        if V.A[-1] <= K[t]:
            Ft = max(Ft, V.w[-1] + 9 * (K[t] - V.A[-1]))
        E = min(9 * max(0, K[t] - K0), Ft - M0)
        predicted.append(E)
        if not power_leq(m**10, (V.P[t] * m + V.C[t]) ** 10, E - 19 * t):
            certificates.append(t)
    if not bool(certificates) != expected_failure:
        raise AssertionError('bool(certificates) != expected_failure')
    if not K[1] > K0:
        raise AssertionError('K[1] > K0')
    T = ell + K[1] - V.A[-1]
    W = Word(prefix + [1] * (T - ell))
    needed = max((W.K(t, m) for t in range(T + 1)))
    W = Word(W.word + [1] * (needed + 1 - W.A[-1]))
    formal = W.failure(m)
    if not (formal is not None and formal[0] == expected_failure):
        raise AssertionError('formal is not None and formal[0] == expected_failure')
    for t, E in enumerate(predicted, start=1):
        if K[t] > K0:
            if not formal[3][t] - formal[3][0] == E:
                raise AssertionError('formal[3][t] - formal[3][0] == E')
    r, M = W.residue()
    B = 100 * m.bit_length()
    d = (M << B) + 1
    delta = (m - r) % M or M
    p = m * d - delta
    if not (p > 0 and p % 2 == d % 2 == 1 and (0 < delta <= M)):
        raise AssertionError('p > 0 and p % 2 == d % 2 == 1 and (0 < delta <= M)')
    numerators = [p]
    for a in W.word:
        z = 3 * numerators[-1] + d
        got = (z & -z).bit_length() - 1
        if not got == a:
            raise AssertionError('got == a')
        numerators.append(z >> a)
    d16 = d**16
    Ks = [W.A[t] + log2_floor(numerators[t] ** 16, d16) for t in range(T + 1)]
    if not bisect_right(W.A, Ks[1]) - 1 == T:
        raise AssertionError('bisect_right(W.A, Ks[1]) - 1 == T')
    js = [bisect_right(W.A, k) - 1 for k in Ks]
    if not max(js) < W.L:
        raise AssertionError('max(js) < W.L')
    mus = [max(W.w[t : j + 1]) for t, j in enumerate(js)]
    ranks = [numerators[t] ** 10 << mus[t] - W.w[t] for t in range(T + 1)]
    first = next((t for t in range(1, T + 1) if ranks[t] < ranks[0]), None)
    if expected_failure:
        if not first is None:
            raise AssertionError('first is None')
        if not all((R > ranks[0] for R in ranks[1:])):
            raise AssertionError('all((R > ranks[0] for R in ranks[1:]))')
        if not Ks[: ell + 1] == K:
            raise AssertionError('Ks[:ell + 1] == K')
        if not all(
            (Ks[t] in [W.K(t, m), W.K(t, m) - 1] for t in range(ell + 1, T + 1))
        ):
            raise AssertionError(
                'all((Ks[t] in [W.K(t, m), W.K(t, m) - 1] for t in range(ell + 1, T + 1)))'
            )
    elif not first is not None:
        raise AssertionError('first is not None')
    n = m
    first_mismatch = None
    A = 0
    for t, a in enumerate(W.word, start=1):
        n, got = step(n)
        A += got
        if got != a:
            first_mismatch = dict(letter=t, actual=got, chosen=a, actual_A=A)
            break
    if not first_mismatch is not None:
        raise AssertionError('first_mismatch is not None')
    cut = first_mismatch['letter']
    Z = Word(W.word[:cut])
    rz, mz = Z.residue()
    if not mz > 1 << m.bit_length():
        raise AssertionError('mz > 1 << m.bit_length()')
    if not rz >= 1 << m.bit_length():
        raise AssertionError('rz >= 1 << m.bit_length()')
    tail = W.L - ell
    if not numerators[ell] + d < d << tail + 1:
        raise AssertionError('numerators[ell] + d < d << tail + 1')
    return dict(
        m=m,
        ell=ell,
        A=V.A[-1],
        K0=K0,
        actual_J0=actual['J0'],
        actual_first_drop=actual['first_rank_drop'],
        coherent_first_drop=first,
        certificate_times=certificates,
        T=T,
        completion_L=W.L,
        completion_A=W.A[-1],
        denominator_bits=d.bit_length(),
        B=B,
        source='q=m-delta/d; M=2^(completion_A+1); d=M*2^B+1; delta=(m-r) mod M, or M',
        from_below=True,
        strict_failure=expected_failure,
        first_mismatch=first_mismatch,
        first_wrong_residue_bits=rz.bit_length(),
        first_wrong_modulus_bits=mz.bit_length(),
        violates_integer_run_height=True,
    )


out = {'positive_cases': [], 'certificate_boundary_cases': []}
for m, ell in [(1723519, 200), (6649279, 224), (8400511, 217), (10383226991, 331)]:
    row = complete(m, ell)
    out['positive_cases'].append(row)
    pass
for m, ell in [(1723519, 201), (8400511, 218)]:
    row = complete(m, ell, False)
    out['certificate_boundary_cases'].append(row)
    pass
pass
pass
