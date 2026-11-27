"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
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

    construction = []
    for d in (1, 2, 3):
        W = lambda n: len(bits(n)) + tail(n) ** d
        for n in range(3, 10000, 2):
            check(
                W(n) >= W(c(n)), "trailing potential orients all nonterminal odd steps"
            )
        for K in (3, 5, 11, 21):
            n = 2 * ((1 << K) - 1)
            check(W(n) < W(c(n)), "even obstruction")
            check(W(c(n)) - W(n) == K**d - 1, "exact even gap")
        U = lambda n: len(bits(n)) + tail(oddpart(n)) ** d
        for n in range(1, 5000):
            check(U(2 * n) == U(n) + 1, "strip-zero even repair")
        witnesses = []
        for K in (3, 5, 11, 21):
            n = ((1 << K + 2) - 5) // 3
            y = 2 * ((1 << K) - 1)
            check(c(n) == y and n & 1, "odd repair family")
            check(len(bits(n)) == len(bits(y)) == K, "equal lengths")
            check(U(y) - U(n) == K**d - 1, "exact repair failure")
            witnesses.append({"K": K, "n": n, "y": y, "gap": K**d - 1})
        construction.append({"degree": d, "witnesses": witnesses})
    control = []
    for mult in (3, 5):
        for K in (1, 2, 3, 8):
            divisor = mult - 2
            b = 1 if mult == 3 else pow(2, K, 3)
            b += divisor * 17
            x = ((1 << K) * b - 1) // divisor
            check(((1 << K) * b - 1) % divisor == 0, "integral control start")
            z = x
            for i in range(K):
                check(z & 1, "control prefix odd")
                z = (mult * z + 1) // 2
                num = mult ** (i + 1) * (1 << K - i - 1) * b - 1
                check(num % divisor == 0 and z == num // divisor, "shifted identity")
            control.append({"a": mult, "K": K, "x": x, "end": z})
    check(
        (5 * 3 + 1) // 2 == 8 and 5 * 2 - 1 == 9,
        "advance unshifted 5x+1 identity is false",
    )
