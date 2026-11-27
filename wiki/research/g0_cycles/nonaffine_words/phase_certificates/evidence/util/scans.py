"""Complete binary-pair and odd-trinomial candidate reductions."""

import re
import subprocess

from arithmetic import core, need


def pair_scan(word, D, Cs, lam=22):
    K = len(word)
    need(set(word) <= {1, 2} and 1 <= lam < K, 'binary large-word scan domain')
    W = bytes(word) * 3
    P, q = 0, 1
    while q < 2**lam:
        P += 1
        q *= 3
    P += 1
    need(P < K, 'enough context positions')
    candidates = set()
    for p in range(P + 1):
        rho = 0
        while 2**rho * 3**p < 2 ** (lam - 1):
            rho += 1
        groups = {}
        for i in range(K):
            f = s = 0
            while s < rho:
                need(f < K, 'future threshold fits one period')
                s += W[K + i + f]
                f += 1
            key = (W[K + i - p : K + i], W[K + i : K + i + f])
            groups.setdefault(key, []).append(i)
        for group in groups.values():
            for t, i in enumerate(group):
                for j in group[:t]:
                    candidates.add((j, i))
    context_count = len(candidates)
    order = sorted(range(K), key=lambda i: Cs[i])
    for t, i in enumerate(order):
        for u in range(t + 1, K):
            j = order[u]
            if Cs[j] - Cs[i] >= 2**lam * D:
                break
            candidates.add(tuple(sorted((i, j))))
    hits = 0
    for i, j in candidates:
        value, valuations = core(Cs[i] - Cs[j])
        f = R = p = 0
        while word[(i + f) % K] == word[(j + f) % K]:
            R += word[(i + f) % K]
            f += 1
            need(f < K, 'primitive future')
        while word[(i - p - 1) % K] == word[(j - p - 1) % K]:
            p += 1
            need(p < K, 'primitive past')
        need(valuations == (R + 1, p), 'exact binary context valuations')
        hits += value < D
    return len(candidates), context_count, hits


def trie_scan(executable, output, D, Cs, weights):
    fa, fb, fc = weights
    need((fa + fb + fc) % 2 == 1, 'odd coefficient sum')
    need(all(x in (1, 2) for x in weights), 'declared coefficient domain')
    need(max(Cs) // D < 2**100, 'signed 128-bit floor headroom')
    data = output / 'trie_input.txt'
    data.write_text(
        str(len(Cs)) + '\n' + ''.join(f'{c // D} {c % 3**39}\n' for c in Cs)
    )
    run = subprocess.run(
        [str(executable), str(data), '1000000', *map(str, weights)],
        capture_output=True,
        text=True,
        check=True,
        timeout=600,
    )
    receipt = re.search(
        r'complete 1 pairs (\d+) queries \d+ candidates (\d+) nodes \d+', run.stderr
    )
    need(receipt is not None, 'complete uncapped trinomial enumeration')
    n = len(Cs)
    need(
        int(receipt[1]) == (n * (n + 1) // 2 if fa == fb else n * n),
        'all pair indices visited',
    )
    lines = run.stdout.splitlines()
    need(len(lines) == int(receipt[2]), 'all emitted candidates received')
    hits, boundary = set(), 0
    for line in lines:
        i, j, k, sign, p = map(int, line.split())
        need(
            0 <= i < n and 0 <= j < n and 0 <= k < n and sign in (-1, 1),
            'candidate domain',
        )
        N = fa * Cs[i] + fb * Cs[j] + sign * fc * Cs[k]
        value, valuations = core(N)
        need(
            valuations[0] == 0
            and (valuations[1] == p or p == 39 and valuations[1] >= 39),
            'exact ternary valuation',
        )
        boundary += value == D
        if value < D:
            hits.add((i, j, k, sign))
    return hits, len(lines), boundary
