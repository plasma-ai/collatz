def run(require):
    """Exact first tests of ternary valuation compression and two even closures.

    The dyadic infimum is evaluated globally, with an exact increasing lower
    bound certifying that no unexamined larger doubling can improve the result.
    """
    from fractions import Fraction

    def C(n, a=3, c=1):
        return (a * n + c) // 2 if n % 2 else n // 2

    def F(n, lam):
        u = n + 1
        v = 0
        while u % 3 == 0:
            u //= 3
            v += 1
        return lam**v * u

    def log3floor(n):
        e = 0
        while n >= 3:
            n //= 3
            e += 1
        return e

    def M(n, lam):
        require(1 < lam <= 3, '1 < lam <= 3')
        best = F(n, lam)
        bestj = 0
        j = 1
        while True:
            x = (n << j) + 1
            if lam ** log3floor(x) >= best:
                return (best, bestj, j)
            v = F(n << j, lam)
            if v < best:
                best = v
                bestj = j
            j += 1

    def H(n, lam):
        out = F(n, lam)
        while n % 2 == 0:
            n //= 2
            out = max(out, F(n, lam))
        return out

    out = []
    for lam in [Fraction(5, 4), Fraction(3, 2), Fraction(7, 4), Fraction(2)]:
        for n in range(1, 2000, 2):
            require(
                F(C(n), lam) == lam / 2 * F(n, lam),
                'F(C(n), lam) == lam / 2 * F(n, lam)',
            )
        for n in range(1, 128):
            require(
                M(2 * n, lam)[0] >= M(n, lam)[0], 'M(2 * n, lam)[0] >= M(n, lam)[0]'
            )
            require(H(2 * n, lam) >= H(n, lam), 'H(2 * n, lam) >= H(n, lam)')
        vals = {n: M(n, lam) for n in [3, 5, 8, 13, 20]}
        require(vals[13][0] == lam**3, 'vals[13][0] == lam ** 3')
        require(
            vals[20][0] == min(7 * lam, lam**4) > vals[13][0],
            'vals[20][0] == min(7 * lam, lam ** 4) > vals[13][0]',
        )
        require(
            H(5, lam) == 2 * lam < H(8, lam) == 5,
            'H(5, lam) == 2 * lam < H(8, lam) == 5',
        )
        out.append(
            {
                'lambda': lam,
                'M_values_value_minimizer_stop': vals,
                'H_failure': [5, 8, H(5, lam), H(8, lam)],
            }
        )
    controls = []
    for a, c, cyc in [(3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])]:
        require(
            all((C(n, a, c) == cyc[(i + 1) % len(cyc)] for i, n in enumerate(cyc))),
            'all((C(n, a, c) == cyc[(i + 1) % len(cyc)] for i, n in enumerate(cyc)))',
        )
        controls.append({'map': [a, c], 'cycle': cyc})
    require(len(out) == 4 and len(controls) == 2, 'detector and control coverage')
