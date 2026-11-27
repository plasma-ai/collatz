def run(require):
    from fractions import Fraction

    'First test of the weaker endpoint-cycle lemma, not a proof of its limit.\n\nUse actual expanding Collatz segments, matched suffixes, a shared leading\nprefix and equal automaton period phase. Test nonsynchronizing automata.\n'
    from collections import Counter, deque
    import random

    rng = random.Random(5348)

    def ceildiv(a, b):
        return -(-a // b)

    def C(n):
        return (3 * n + 1) // 2 if n % 2 else n // 2

    def state(n, A):
        s = 0
        for b in bin(n)[3:]:
            s = A[int(b)][s]
        return s

    def minrank(A):
        d = len(A[0])
        start = tuple(range(d))
        seen = {start}
        queue = deque([start])
        rank = d
        while queue:
            v = queue.popleft()
            rank = min(rank, len(set(v)))
            for row in A:
                w = tuple((row[i] for i in v))
                if w not in seen:
                    seen.add(w)
                    queue.append(w)
        return (rank, len(seen))

    def fair(w, J=2, delta=Fraction(7, 20)):
        counts = Counter((w[i : i + J] for i in range(len(w) - J + 1)))
        N = len(w) - J + 1
        return all(
            (
                abs(counts[format(i, f'0{J}b')] * 2**J - N) <= delta * N
                for i in range(2**J)
            )
        )

    automata = [
        ('permutation_three', [[1, 2, 0], [1, 0, 2]], 1),
        (
            'phase_three_parity',
            [
                [2 * (i // 2 + 1) % 6 + i % 2 for i in range(6)],
                [2 * (i // 2 + 1) % 6 + (1 - i % 2) for i in range(6)],
            ],
            3,
        ),
        (
            'two_point_minimum_image',
            [[1 - i % 2 for i in range(4)], [2 + i % 2 for i in range(4)]],
            1,
        ),
    ]
    results = []
    for name, A, period in automata:
        t = 6
        r = 16
        c = r + 5
        q = 3**t
        K = 1842
        M = (3 ** (K + t)).bit_length() - 1 + c
        rho = pow(2, -K - 1, q)
        mod2 = 2**r
        ar = -(2**t) * pow(q * 3**K, -1, mod2) % mod2
        residue = ar + mod2 * ((rho - ar) * pow(mod2, -1, q) % q)
        modulus = q * mod2
        prefix = '0110'
        num = int('1' + prefix, 2)
        ell = len(prefix)
        interval = None
        for e in range(M - t * 2 - 3, M + 2):
            if e - c < ell:
                continue
            qlo = num * 2 ** (e - ell)
            qhi = (num + 1) * 2 ** (e - ell)
            hlo = num * 2 ** (e - c - ell)
            hhi = (num + 1) * 2 ** (e - c - ell)
            lo = max(2**M, q * qlo + rho, ceildiv(hlo * 2**M + 1, 3**K))
            hi = min(2 ** (M + 1), q * qhi + rho, ceildiv(hhi * 2**M + 1, 3**K))
            if lo < hi:
                interval = (lo, hi)
                break
        require(interval, 'interval')
        ilo = ceildiv(interval[0] - residue, modulus)
        ihi = ceildiv(interval[1] - residue, modulus)
        require(ilo < ihi, 'ilo < ihi')
        joint = Counter()
        accepted = 0
        for trial in range(250):
            a = residue + modulus * rng.randrange(ilo, ihi)
            n = (a << K) - 1
            cc = (2 * n + 1) // q
            require(cc * q == 2 * n + 1, 'cc * q == 2 * n + 1')
            x = (cc << t) - 1
            y = a * 3**K - 1
            xx = x
            for _ in range(t + 1 + K):
                require(xx > 1, 'xx > 1')
                xx = C(xx)
            require(xx == y, 'xx == y')
            bx, by = (bin(x)[3:], bin(y)[3:])
            require(
                bx.startswith(prefix) and by.startswith(prefix),
                'bx.startswith(prefix) and by.startswith(prefix)',
            )
            require(x % mod2 == y % mod2, 'x % mod2 == y % mod2')
            require(
                (len(by) - len(bx)) % period == 0, '(len(by) - len(bx)) % period == 0'
            )
            if fair(bx) and fair(by):
                joint[state(x, A), state(y, A)] += 1
                accepted += 1
        sources = {s for s, _ in joint}
        targets = {v for _, v in joint}
        require(
            accepted == 250 and targets <= sources,
            'accepted == 250 and targets <= sources',
        )
        require(
            [len(bx), len(by)] == [4789, 5869], '[len(bx), len(by)] == [4789, 5869]'
        )
        edge = {s: next((v for ss, v in joint if ss == s)) for s in sources}
        node = min(sources)
        trace = []
        while node not in trace:
            trace.append(node)
            node = edge[node]
        cyc = trace[trace.index(node) :]
        rank, size = minrank(A)
        require(
            rank
            == dict(
                permutation_three=3, phase_three_parity=6, two_point_minimum_image=2
            )[name],
            'rank == dict(permutation_three=3, phase_three_parity=6, two_point_minimum_image=2)[name]',
        )
        results.append(
            {
                'name': name,
                'maps': A,
                'period': period,
                'minimum_rank': rank,
                'transformation_monoid_size': size,
                't': t,
                'K': K,
                'M': M,
                'r': r,
                'fair_pairs': accepted,
                'joint_counts': {f'{a},{b}': n for (a, b), n in sorted(joint.items())},
                'cycle': cyc,
                'lengths': [len(bx), len(by)],
            }
        )
    require(len(results) == 3, 'three automata with all 750 pairs')
