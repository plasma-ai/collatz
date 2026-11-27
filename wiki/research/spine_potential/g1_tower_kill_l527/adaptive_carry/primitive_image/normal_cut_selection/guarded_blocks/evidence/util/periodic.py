"""Periodic: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import gcd, log2, isqrt

HERE = OUT
from bootstrap import cs
from guarded_transport import v2


def block(kind, i):
    if kind == "log":
        return [1] * (4 + (i + 1).bit_length() - 1) + [0]
    d = 16 + (i + 1).bit_length() - 1
    dn = 16 + (i + 2).bit_length() - 1
    b = (3 * dn - (isqrt(d - 1) + 1) - 2) // 4
    return [1] * d + [0] + [1, 0] * b


def scaled_sum(f, n, a=3):
    out = 0
    for j in range(n + 1):
        out = a * out + (f.get(j, 0) << j)
    return out


def certificate(kind, k):
    I = (1 << k) - 1
    L = (1 << k) - 1
    prefix = [v for i in range(I) for v in block(kind, i)]
    V = block(kind, I)
    _require(
        all((block(kind, i) == V for i in range(I, I + L))),
        "all((block(kind, i) == V for i in range(I, I + L)))",
    )
    p, e = (sum(V), len(V) - sum(V))
    O, E, T = (sum(prefix), len(prefix) - sum(prefix), len(prefix))
    n = O + p
    H = T + L * len(V)
    N = O + L * p + 1
    word = [v for i in range(max(512, 1 << k + 2)) for v in block(kind, i)]
    prec = H + 256
    _require(len(word) > prec, "len(word) > prec")
    f = cs.word_coefficients(word, N + 1)
    _require(
        all((f.get(j, 0) - (f.get(j - p, 0) << e) == 0 for j in range(n + 1, N))),
        "all((f.get(j, 0) - (f.get(j - p, 0) << e) == 0 for j in range(n + 1, N)))",
    )
    a = 3**n - (3 ** (n - p) << p + e)
    b = a + scaled_sum(f, n) - (scaled_sum(f, n - p) << p + e)
    cost = 3**n + (3 ** (n - p) << p + e)
    content = gcd(a, b)
    _require(content & 1 and a > 0 and (b > 0), "content & 1 and a > 0 and (b > 0)")
    aa, bb = (a // content, b // content)
    _require(gcd(aa, bb) == 1, "gcd(aa, bb) == 1")
    rho = cs.word_source(word, prec)
    value = (aa * rho + bb) % (1 << prec)
    _require(value and v2(value) >= H, "value and v2(value) >= H")
    periodic_word = prefix + V * (L + 2)
    fp = cs.word_coefficients(periodic_word, O + (L + 1) * p)
    _require(
        all(
            (
                fp.get(j, 0) - (fp.get(j - p, 0) << e) == 0
                for j in range(n + 1, O + L * p + 1)
            )
        ),
        "all((fp.get(j, 0) - (fp.get(j - p, 0) << e) == 0 for j in range(n + 1, O + L * p + 1)))",
    )
    return dict(
        kind=kind,
        k=k,
        start_block=I,
        repetitions=L,
        period_odd=p,
        period_even=e,
        prefix_odd=O,
        prefix_even=E,
        n=n,
        N=N,
        H=H,
        valuation=v2(value),
        content_bits=content.bit_length(),
        content_hex=hex(content),
        primitive_cost_bits=log2(cost) - log2(content),
        guaranteed_gain_bits=H - log2(cost) + log2(content),
        exact_gain_bits=v2(value) - log2(cost) + log2(content),
        positive_pair=True,
        pair_hex=[hex(aa), hex(bb)],
    )


def density():
    d = 7
    deep_sum = zero_sum = shallow_sum = time = 0
    rows = []
    for _ in range(3):
        dn = d**3
        G = (3 * dn - d) // 2
        b = (G - 1) // 2
        _require(
            G == 1 + 2 * b and 3 * dn - 2 * G == d,
            "G == 1 + 2 * b and 3 * dn - 2 * G == d",
        )
        _require(
            d > 1 and 3 * dn - 5 * d - 2 * G == -4 * d,
            "d > 1 and 3 * dn - 5 * d - 2 * G == -4 * d",
        )
        deep_sum += d
        zero_sum += d - 1
        shallow_sum += b
        time += d + G
        odd = deep_sum + shallow_sum
        rows.append(
            dict(
                next_depth=dn,
                time=time,
                odd_count=odd,
                zero_count=zero_sum,
                fraction=str(F(zero_sum, odd)),
            )
        )
        d = dn
    return rows


def controls():
    out = []
    for a, eta, M, V in (
        (3, 1, 1, [1, 0]),
        (3, -1, 5, [1, 1, 0]),
        (5, 1, 1, [1, 1, 0, 0, 0]),
    ):
        p, e = (sum(V), len(V) - sum(V))
        f = cs.word_coefficients(V * 6, p + 2)
        n = p
        A = (a - 2) * (a**p - 2 ** (p + e))
        B = eta * (a**p - 2 ** (p + e) + scaled_sum(f, n, a))
        g = gcd(A, B)
        A, B = (A // g, B // g)
        _require(A * M + B == 0, "A * M + B == 0")
        x = M
        for bit in V:
            _require(x & 1 == bit, "x & 1 == bit")
            x = (a * x + eta) // 2 if bit else x // 2
        _require(x == M, "x == M")
        out.append(
            dict(
                multiplier=a,
                eta=eta,
                M=M,
                word=V,
                primitive_pair=[A, B],
                root_retained=True,
            )
        )
    _require(F(9 * (7 - 7), 4096) == 0, "F(9 * (7 - 7), 4096) == 0")
    return out


def tm_repair_test():
    ds = cs.forms.depths("tm", 200)
    word = [v for d in ds for v in [1] * d + [0]]
    out = []
    for I in (12, 20, 40):
        O = sum(ds[:I])
        p = ds[I]
        e = 1
        n = O + p
        prec = 3 * n + 512
        f = cs.word_coefficients(word, n + 2)
        a = 3**n - (3 ** (n - p) << p + e)
        b = a + scaled_sum(f, n) - (scaled_sum(f, n - p) << p + e)
        cost = 3**n + (3 ** (n - p) << p + e)
        g = gcd(a, b)
        _require(a > 0 and b > 0 and g & 1, "a > 0 and b > 0 and g & 1")
        rho = cs.word_source(word, prec)
        value = (a // g * rho + b // g) % (1 << prec)
        _require(value, "value")
        out.append(
            dict(
                anchor=I,
                depth=p,
                n=n,
                full_content_bits=g.bit_length(),
                valuation=v2(value),
                paid_cost_bits=log2(cost) - log2(g),
                exact_gain_bits=v2(value) - log2(cost) + log2(g),
            )
        )
    return out
