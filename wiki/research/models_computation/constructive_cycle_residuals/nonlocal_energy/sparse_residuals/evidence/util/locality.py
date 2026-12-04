from checks import require


def run():
    """Exact author verifier of the strong locality counterexample; exits nonzero on failure.
    Reads only its complete word, reconstructs all original numerators by the
    closed formula, and exhausts every allowed coefficient vector. About 1 second.
    """
    import itertools, json, math
    from pathlib import Path

    root = Path(__file__).resolve().parent.parent / 'assets'
    w = json.loads((root / 'local_word.json').read_text())[0]['word']
    K = len(w)
    A = sum(w)
    D = 2**A - 3**K
    require(
        (K, A, D) == (41, 65, 420491770248316829),
        '(K, A, D) == (41, 65, 420491770248316829)',
    )
    require(
        4 * A < 7 * K and all((w[d:] + w[:d] != w for d in range(1, K))),
        '4 * A < 7 * K and all((w[d:] + w[:d] != w for d in range(1, K)))',
    )
    rs = []
    for i in range(K):
        n = e = 0
        for j in range(K):
            n += 3 ** (K - 1 - j) * 2**e
            e += w[(i + j) % K]
        rs.append(n)
    require(
        all((2 ** w[i] * rs[(i + 1) % K] == 3 * rs[i] + D for i in range(K))),
        'all((2 ** w[i] * rs[(i + 1) % K] == 3 * rs[i] + D for i in range(K)))',
    )
    require(
        min(rs) > 5 * D and math.gcd(D, *rs) == 19,
        'min(rs) > 5 * D and math.gcd(D, *rs) == 19',
    )
    starts = [i for i in range(K) if w[(i - 1) % K] > 1]
    require(len(starts) == 17, 'len(starts) == 17')
    ns = rs[:]
    labs = [f'x{i}' for i in range(K)]
    for s in starts:
        k = 1
        while w[(s + k - 1) % K] == 1:
            k += 1
        require((rs[s] + D) % 2**k == 0, '(rs[s] + D) % 2 ** k == 0')
        ns.append((rs[s] + D) // 2**k)
        labs.append(f'q{s}')
    require(all((n % 2 for n in ns)), 'all((n % 2 for n in ns))')
    windows = []
    for b, start in enumerate(starts):
        end = starts[(b + 2) % len(starts)]
        win = {end, K + b, K + (b + 1) % len(starts)}
        i = start
        while True:
            win.add(i)
            i = (i + 1) % K
            if i == end:
                break
        windows.append(win)

    def free3(n):
        n = abs(n)
        require(n, 'n')
        while n % 3 == 0:
            n //= 3
        return n

    pair_min = None
    for x, y in itertools.combinations(ns, 2):
        n = abs(x - y)
        if n:
            n //= n & -n
            n = free3(n)
            require(n >= D, 'n >= D')
            pair_min = n if pair_min is None else min(pair_min, n)
    require(pair_min == 472105548546000443, 'pair_min == 472105548546000443')
    local_min = odd_two_min = global_min = None
    certificates = local_vectors = all_vectors = 0
    for h in range(1, 4):
        for inds in itertools.combinations(range(len(ns)), h):
            allowed = any((set(inds) <= win for win in windows))
            for cs in itertools.product((-2, -1, 1, 2), repeat=h):
                if cs[0] < 0 or sum(cs) % 2 == 0:
                    continue
                N = sum((c * ns[i] for c, i in zip(cs, inds)))
                require(N % 2, 'N % 2')
                s = free3(N)
                all_vectors += 1
                global_min = s if global_min is None else min(global_min, s)
                certificates += s < D
                if h <= 2:
                    require(s >= D, 's >= D')
                    odd_two_min = s if odd_two_min is None else min(odd_two_min, s)
                if allowed:
                    require(s >= D, 's >= D')
                    local_vectors += 1
                    local_min = s if local_min is None else min(local_min, s)
    require(
        local_vectors == 19054 and all_vectors == 500366,
        'local_vectors == 19054 and all_vectors == 500366',
    )
    require(local_min == odd_two_min == D, 'local_min == odd_two_min == D')
    require(
        global_min == 3226238371242083 and certificates == 192,
        'global_min == 3226238371242083 and certificates == 192',
    )
    N = rs[13] + rs[18] - rs[34]
    require(
        N == -(3**9) * global_min and 0 < global_min < D,
        'N == -3 ** 9 * global_min and 0 < global_min < D',
    )
    c = [0] * len(ns)
    c[13] = -1
    c[18] = -1
    c[34] = 1
    u = [0] * len(ns)
    u[0] = -3
    u[1] = 2
    require(
        sum((a * n for a, n in zip(u, ns))) == D,
        'sum((a * n for a, n in zip(u, ns))) == D',
    )
    m = pow(3**9, -1, D)
    if 2 * m > D:
        m -= D
    k = (m * 3**9 - 1) // D
    s = global_min
    v = [(1 + k * s) * a - m * b for a, b in zip(u, c)]
    require(sum(v) % 2 == 0, 'sum(v) % 2 == 0')
    require(
        sum((a * n for a, n in zip(v, ns))) == 417265531877074746 < D,
        'sum((a * n for a, n in zip(v, ns))) == 417265531877074746 < D',
    )
    require(
        sum((abs(a) for a in v)) == 115326599146184144838,
        'sum((abs(a) for a in v)) == 115326599146184144838',
    )
    require(
        max(map(abs, v)) == 68922130324844619126,
        'max(map(abs, v)) == 68922130324844619126',
    )
    require(sum((bool(a) for a in v)) == 5, 'sum((bool(a) for a in v)) == 5')
    print(
        'PASS: full source; pair and support-two failures;',
        local_vectors,
        'local vectors rejected;',
        all_vectors,
        'full vectors checked;',
        certificates,
        'nonlocal certificates; literal numerator and costs verified.',
    )
