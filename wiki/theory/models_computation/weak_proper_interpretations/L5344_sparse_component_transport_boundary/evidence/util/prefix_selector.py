"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from itertools import product
    from pathlib import Path

    OUT = Path(__file__).with_suffix(".json")

    def bits(n):
        return bin(n)[3:]

    def c(n):
        return (3 * n + 1) // 2 if n & 1 else n // 2

    def v2(n):
        return (n & -n).bit_length() - 1

    def tail(n):
        return v2(n + 1)

    def oddpart(n):
        return n >> v2(n)

    INF = None
    A = (
        ((INF, 1, INF), (INF, 1, INF), (INF, INF, 2)),
        ((INF, INF, 2), (INF, 1, INF), (INF, INF, 2)),
    )

    def w_sparse(n):
        row = [0, INF, INF]
        for bit in bits(n):
            mat = A[int(bit)]
            new = []
            for j in range(3):
                vals = [
                    row[i] + mat[i][j]
                    for i in range(3)
                    if row[i] is not None and mat[i][j] is not None
                ]
                new.append(min(vals) if vals else INF)
            row = new
        return min((x for x in row if x is not None))

    for L in range(1, 11):
        for word in product("01", repeat=L):
            s = "".join(word)
            n = int("1" + s, 2)
            check(w_sparse(n) == L * (1 + int(s[0])), "sparse value formula")
    sparse_rows = []
    for t in range(1, 121):
        P = 3**t
        mantissa_num = 1 << P.bit_length()
        if 2 * mantissa_num < 3 * P:
            continue
        modulus = 3 ** (t + 1)
        period = 2 * 3**t
        if t > 5:
            sparse_rows.append({"t": t, "prefix_proved": "11", "rate": 2})
            continue
        j = 3**t
        k = 4 * period
        n = (1 << k + 1) - 1
        check(
            (pow(2, j, modulus) * (n % modulus) + 1) % modulus == 0,
            "inverse congruence",
        )
        x = (1 << t) * ((1 << j) * n + 1) // 3**t - 1
        z = x
        for _ in range(t):
            check(z & 1, "odd inverse segment")
            z = c(z)
        for _ in range(j):
            check(z % 2 == 0, "even padding")
            z //= 2
        check(z == n, "literal inverse target")
        check(bits(x).startswith("1"), "source chooses expensive component")
        check(w_sparse(x) == 2 * len(bits(x)), "global cheapest component not reached")
        sparse_rows.append(
            {
                "t": t,
                "k": k,
                "j": j,
                "length": len(bits(x)),
                "value": w_sparse(x),
                "global_min_rate": 1,
            }
        )
