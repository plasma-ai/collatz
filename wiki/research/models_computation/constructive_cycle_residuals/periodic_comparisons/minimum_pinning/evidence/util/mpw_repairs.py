"""Exact height, pinning and source-coupled prime filters."""
from mpw_cells import *

def minimum_pinned(u):
    need(u[0] == '1' and u[-1] == '0', "u[0] == '1' and u[-1] == '0'")
    pos = [i for i, b in enumerate(u) if b == '1']
    w = [b - a for a, b in zip(pos, pos[1:] + [len(u)])]
    D, rr = word_data(w)
    return (rr[0] == min(rr), str(Q(min(rr), D)))

def prime_join(K, A, primes):
    D = 2 ** A - 3 ** K
    need(all((D % p == 0 for p in primes)), 'all((D % p == 0 for p in primes))')
    count = Counter()
    examples = {}
    for w in compositions(A, K):
        _, rr = word_data(list(w))
        if not is_primitive(w):
            continue
        mask = tuple((p for p in primes if rr[0] % p == 0))
        count[mask] += 1
        if mask and mask not in examples:
            v, D, r = min_orbit_word(w)
            examples[mask] = dict(word=v, rho=r, D=D, minimum=str(Q(r, D)))
    return dict(K=K, A=A, D=D, primes=primes, counts={','.join(map(str, k)): v for k, v in count.items()}, examples={','.join(map(str, k)): v for k, v in examples.items()})

def verify():
    out = {'height': [], 'joins': []}
    for w in [[1, 1, 1, 2, 3], [1, 1, 1, 3, 2], [1, 2, 2], [1, 1, 3], [2]]:
        D, rr = word_data(w)
        r = min(rr)
        K = len(w)
        A = sum(w)
        left = (3 * r + D) ** K
        right = 2 ** A * r ** K
        need(left >= right, 'left >= right')
        row = dict(word=w, minimum=str(Q(r, D)), exact_height_slack=left - right, strict=left > right)
        out['height'].append(row)
    for K, A, ps in [(6, 10, [5, 59]), (7, 12, [23, 83]), (8, 13, [7, 233])]:
        r = prime_join(K, A, ps)
        out['joins'].append(r)
    out['terminal_shadow'] = []
    for t in range(3, 31):
        w = [1] + [2] * t
        D, rr = word_data(w)
        need(D == 2 * 4 ** t - 3 ** (t + 1) and rr[0] == 2 * 4 ** t - 3 ** t == min(rr), 'D == 2 * 4 ** t - 3 ** (t + 1) and rr[0] == 2 * 4 ** t - 3 ** t == min(rr)')
        weak = '10'
        strong = '1' + '10' * (t - 1)
        for bits in [weak, strong]:
            du, r = data(bits)
            N = du * rr[0] - D * r
            c = v2(N)
            q = N // 2 ** c
            need(0 < abs(q) < D, '0 < abs(q) < D')
            if bits == weak:
                need(N == 2 * 3 ** t and c == 1, 'N == 2 * 3 ** t and c == 1')
            else:
                need(N == -2 ** (2 * t) * 3 ** (t - 1) and c == 2 * t, 'N == -2 ** (2 * t) * 3 ** (t - 1) and c == 2 * t')
        out['terminal_shadow'].append(dict(t=t, K=t + 1, A=2 * t + 1, D=D, rho=rr[0], weak=dict(n=2, c=1, q=3 ** t), strong=dict(n=2 * t - 1, c=2 * t, q=-3 ** (t - 1))))
    return out
