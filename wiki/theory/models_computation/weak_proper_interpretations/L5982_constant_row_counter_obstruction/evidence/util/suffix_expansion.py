def run(require):
    """Every low binary suffix admits an actual expanding orbit segment."""
    from collections import deque

    def C(n):
        return (3 * n + 1) // 2 if n % 2 else n // 2

    def make(r, z, K):
        c, odd = (z, 0)
        for _ in range(r):
            odd += c % 2
            c = C(c)
        q = 3**odd
        A = (c + 1) * pow(2, -K, q) % q if q > 1 else 0
        A = A or q
        k, rem = divmod(A * 2**K - 1 - c, q)
        require(rem == 0 and k > 0, 'rem == 0 and k > 0')
        n = z + 2**r * k
        y = A * 3**K - 1
        u = n
        for _ in range(r):
            require(u > 1, 'u > 1')
            u = C(u)
        require(u == A * 2**K - 1, 'u == A * 2 ** K - 1')
        for _ in range(K):
            require(u > 1 and u % 2 == 1, 'u > 1 and u % 2 == 1')
            u = C(u)
        require(u == y and n % 2**r == z, 'u == y and n % 2 ** r == z')
        return dict(
            r=r,
            z=z,
            K=K,
            A=A,
            odd=odd,
            start=str(n),
            end=str(y),
            length_gain=y.bit_length() - n.bit_length(),
        )

    def main():
        rows = [make(r, z, 80) for r in range(1, 9) for z in range(2**r)]
        require(
            min((a['length_gain'] for a in rows)) > 32,
            "min((a['length_gain'] for a in rows)) > 32",
        )
        require(len(rows) == 510, 'all 510 suffixes of lengths 1 through 8')

    main()
