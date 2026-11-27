def run(require):
    """Exact finite checks of the complete-family exclusion and its reset argument."""
    import random
    import numpy as np

    def C(n):
        return (3 * n + 1) // 2 if n % 2 else n // 2

    def main():
        rng = np.random.default_rng(5347)
        prng = random.Random(5347)
        D, h, B = (64, 3, 8)
        weights = rng.integers(-B, B + 1, size=(2, h, h, D), dtype=np.int64)
        constants = rng.integers(-B, B + 1, size=(2, h, D), dtype=np.int64)
        weights[0, 0, 0] = np.maximum(1, weights[0, 0, 0])
        kinds = np.ones((2, h, D), dtype=bool)
        kinds[1, 0] = False

        def step(p, b, floor, ops=kinds):
            raw = p[None, :, :] + weights[b]
            lo, hi = (raw.min(axis=1), raw.max(axis=1))
            if floor:
                hi = np.maximum(hi, constants[b])
                if b == 0:
                    lo = np.minimum(lo, constants[b])
                else:
                    lo[1:] = np.minimum(lo[1:], constants[b, 1:])
            result = np.where(ops[b], hi, lo)
            return np.maximum(0, result) if floor else result

        def run(w, floor, state=None, ops=kinds):
            p = np.zeros((h, D), dtype=np.int64) if state is None else state.copy()
            for ch in w:
                p = step(p, int(ch), floor, ops)
            return p

        for _ in range(64):
            p = rng.integers(-100000, 100001, size=(h, D), dtype=np.int64)
            q = step(p, 0, False)
            require(
                np.all(q.max(axis=0) - q.min(axis=0) <= 2 * B),
                'np.all(q.max(axis=0) - q.min(axis=0) <= 2 * B)',
            )
        defects = []
        for _ in range(64):
            u = ''.join((prng.choice('01') for _ in range(57))) + '0'
            v = ''.join((prng.choice('01') for _ in range(69))) + '0'
            Fu, Fv, Fuv = (run(w, False).max(axis=0) for w in (u, v, u + v))
            delta = Fuv - Fu - Fv
            require(
                np.all((-2 * B <= delta) & (delta <= 0)),
                'np.all((-2 * B <= delta) & (delta <= 0))',
            )
            defects.extend(delta.tolist())
        for digit in (0, 1):
            ops = kinds.copy()
            ops[digit, 1] = False
            p = rng.integers(0, 100001, size=(h, D), dtype=np.int64)
            for t in (1, 2, 7, 20):
                w = '0' + '1' * t if digit == 0 else '1' * (t + 1)
                got = run(w, True, p, ops)[0]
                bound = (t + 1) * B if digit == 0 else 2 * B
                require(np.all(got <= bound), 'np.all(got <= bound)')
        n1, y1 = (2**29 - 1, 3**29 - 1)
        n0, y0 = ((2**33 - 5) // 3, 3**31 - 1)
        z = n1
        for _ in range(29):
            z = C(z)
        require(
            z == y1 and y1.bit_length() - 1 > n1.bit_length() - 1 + 2 * B,
            'z == y1 and y1.bit_length() - 1 > n1.bit_length() - 1 + 2 * B',
        )
        z = n0
        for _ in range(33):
            z = C(z)
        require(
            z == y0 and y0.bit_length() - 1 > n0.bit_length() - 1 + 2 * B,
            'z == y0 and y0.bit_length() - 1 > n0.bit_length() - 1 + 2 * B',
        )
        require(
            bin(n0).endswith('01') and bin(n1).endswith('11'),
            "bin(n0).endswith('01') and bin(n1).endswith('11')",
        )

    main()
