def run(require):
    from fractions import Fraction

    def v3(x):
        k = 0
        while x % 3 == 0:
            k += 1
            x //= 3
        return k

    def F(n):
        v = v3(n + 1)
        return (n + 1) // 3**v * 2**v

    rank_witnesses = []
    for d in [2, 4, 8, 12]:
        k = 1 + max(
            (v3(abs(2**i - 2**j)) for i in range(d) for j in range(d) if i != j)
        )
        witness = []
        for i in range(d):
            slopes = []
            ns = []
            for kk in [k, k + 1]:
                mod = 3 ** (kk + 1)
                n = (3**kk - 1) * pow(2**i, -1, mod) % mod
                if n == 0:
                    n += mod
                ns.append(n)
                slopes.append(
                    [Fraction(F(2**j * (n + mod)) - F(2**j * n), mod) for j in range(d)]
                )
            delta = [b - a for a, b in zip(*slopes)]
            require(
                all((delta[j] == 0 for j in range(d) if j != i)),
                'all((delta[j] == 0 for j in range(d) if j != i))',
            )
            require(
                delta[i] == 2**i * Fraction(2, 3) ** k * (Fraction(2, 3) - 1) != 0,
                'delta[i] == 2 ** i * Fraction(2, 3) ** k * (Fraction(2, 3) - 1) != 0',
            )
            witness.append({'i': i, 'n_at_two_shells': ns, 'diagonal': delta[i]})
        rank_witnesses.append({'dimension': d, 'shell': k, 'isolators': witness})
    require(
        [r['dimension'] for r in rank_witnesses] == [2, 4, 8, 12], 'kernel dimensions'
    )
