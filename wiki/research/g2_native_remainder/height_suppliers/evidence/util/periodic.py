"""Periodic norms, complete switch cycles, and opposite-tail quota controls."""

from fractions import Fraction as Q
from .obligations import require
from .native import source, clocks, step, rational_step, deposit, v3


def periodic_case(first):
    bits = [first, 1 - first]
    C = deposit(bits)
    d = 243**2 - 128**2
    require(d == 42665 and C in (59204, 55064), 'exact mathematical obligation')
    z = -Q(C, d)
    R = (13 * z - (172 - 36 * first)) / 128
    visited = {}
    word = []
    x = R
    while x not in visited:
        require(len(word) < 10000, 'required rational cycle did not close')
        visited[x] = len(word)
        word.append(int(x.numerator % 2 == 0))
        x = rational_step(x)
    transient = visited[x]
    period = len(word) - transient
    require(
        period == 1242 and sum(word[transient:]) == 642, 'exact mathematical obligation'
    )
    V = [t for t, e in enumerate(word) if not e]
    delta = [Q(v) - Q(207, 100) * k for k, v in enumerate(V)]
    mn, mx = (min(delta), max(delta))
    plus = mx - Q(8, 5)
    const = Q(21, 100) - mn
    threshold = 4
    while not (
        plus <= Q(7 * threshold - 23, 2)
        and Q(73, 50) * threshold + const <= Q(7 * threshold - 23, 2)
    ):
        threshold += 1
    finite = []
    for N in range(2, threshold):
        bs = [(first + i) % 2 for i in range(N)]
        r = source(bs)
        U, W = clocks(bs, r)
        num = max((abs(5 * v - 4 * u) for u, v in zip(U, W)))
        require(2 ** (2 * num) <= r**5, 'exact mathematical obligation')
        m = N // 2
        require(
            (d * r + C) % (1 << 14 * m) == 0 and d * r + C > 0,
            'exact mathematical obligation',
        )
        finite.append(dict(N=N, r=r, largest_error=str(Q(num, 5))))
    return dict(
        first=first,
        C=C,
        denominator=d,
        transient=transient,
        period=period,
        zeros=600,
        delta_min=str(mn),
        delta_max=str(mx),
        positive_bound=str(plus),
        negative_constant=str(const),
        all_large_N_from=threshold,
        finite_boundary=finite,
        theorem='Every positive integer alternating prefix, at every length, satisfies CC via f(t)=4t/5.',
    )


def norm_checks():
    checks = 0
    for L in range(1, 5):
        for code in range(1 << L):
            w = [code >> i & 1 for i in range(L)]
            C = deposit(w)
            A = 243**L - 128**L
            for m in (1, 2, 3, 5, 7):
                r = source(w * m)
                norm = A * r + C
                modulus = 128 ** (L * m)
                require(
                    norm > 0 and norm % modulus == 0 and (norm >= modulus),
                    'exact mathematical obligation',
                )
                checks += 1
    return checks


def shadow_test(bits):
    N = len(bits)
    r = source(bits)
    c0 = 172 - 36 * bits[0]
    tail = 1 - bits[-1]
    tailvalue = -Q(172 - 36 * tail, 115)
    shadow = (128**N * tailvalue - deposit(bits)) / 243**N
    require(-Q(172, 115) <= shadow <= -Q(136, 115), 'exact mathematical obligation')
    R = (13 * r - c0) // 128
    A = (13 * shadow - c0) / 128
    h = v3(A.denominator)
    core = A.denominator // 3**h
    require(115 % core == 0, 'exact mathematical obligation')
    length = 7 * (N - 1)
    x = R
    y = A
    ones = 0
    first_difference = None
    at_precision = None
    t = 0
    while t < length or ones < h:
        a = int(x % 2 == 0)
        b = int(y.numerator % 2 == 0)
        if a != b and first_difference is None:
            first_difference = t
        if t < length:
            require(a == b, 'exact mathematical obligation')
        ones += a
        x = step(x)
        y = rational_step(y)
        t += 1
        if t == length:
            at_precision = dict(
                time=t,
                output_ones=ones,
                residual_denominator_exponent=v3(y.denominator),
                residual_denominator=str(y.denominator),
                count_debt=5 * (N - 1) - ones,
            )
            require(
                v3(y.denominator) == max(h - ones, 0), 'exact mathematical obligation'
            )
        require(t < 100000, 'exact mathematical obligation')
    return dict(
        N=N,
        bits=''.join(map(str, bits)),
        r=r,
        R=R,
        shadow=str(shadow),
        initial_output_shadow=str(A),
        initial_denominator_exponent=h,
        denominator_core=core,
        at_precision=at_precision,
        actual_quota_time=t,
        first_parity_difference=first_difference,
        quota_clock_within_known_precision=t <= length,
        scope='One literal ordinary output; a shadow is never substituted beyond its parity window.',
    )
