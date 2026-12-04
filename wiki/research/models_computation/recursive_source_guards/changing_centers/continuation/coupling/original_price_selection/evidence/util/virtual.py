"""Complete bounded-coefficient inverse trees and actual CRT originals."""

from fractions import Fraction as F

from .common import need
from .native import initial, rel_step, source_bits

N0, DN = (181549864782, 188286357654)
OLD = 326211293769454532
BINARY = 2**117


def orbit(n):
    seen = []
    while n not in seen:
        seen.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    return seen


def virtual_tree(peak):
    need("peak >= 7", peak >= 7)
    stack = [(48, F(27, 16), F(3, 4), 0, "")]
    nodes = []
    boundary = []
    values = set()
    maxodd = 0
    threshold = F(28)
    while stack:
        W, a, b, odds, word = stack.pop()
        need(
            "W == 28 * a + b and a <= peak and (W >= 2)",
            W == 28 * a + b and a <= peak and (W >= 2),
        )
        need("W not in values", W not in values)
        values.add(W)
        need("W <= 28 * peak", W <= 28 * peak)
        maxodd = max(maxodd, odds)
        if len(word) >= 2:
            need("b <= 0", b <= 0)
        if W % 2 == 0 and W % 3:
            need("W >= 28", W >= 28)
            need("a >= 1", a >= 1)
            need("a > 1 or b >= 0", a > 1 or b >= 0)
        nodes.append(dict(W=W, a=str(a), b=str(b), odds=odds, word=word))
        if W % 3 == 1:
            continue
        for bit in (0, 1):
            if bit:
                if W % 3:
                    continue
                V, aa, bb, oo = (2 * W // 3, a * F(2, 3), b * F(2, 3), odds + 1)
            else:
                V, aa, bb, oo = (2 * W - 1, 2 * a, 2 * b - 1, odds)
            ww = word + str(bit)
            if aa <= peak:
                stack.append((V, aa, bb, oo, ww))
            else:
                threshold = max(threshold, -bb / (aa - peak))
                boundary.append(dict(W=V, a=str(aa), b=str(bb), odds=oo, word=ww))
    need("len(nodes) <= 28 * peak", len(nodes) <= 28 * peak)
    guard = maxodd + 1
    return dict(
        peak=peak,
        nodes=nodes,
        boundary=boundary,
        maxodd=maxodd,
        guard_exponent=guard,
        threshold=str(threshold),
    )


def Rmod(j, k):
    N = N0 + DN * j
    z = pow(2, N + 36, 3 ** (23 + k))
    numerator = z + 17 * 2**30
    need("numerator % 3 ** 23 == 0", numerator % 3**23 == 0)
    return (numerator // 3**23 - 4) % 3**k


def lifted_parameter(k):
    j = 0
    for precision in range(2, k + 1):
        step = 3 ** (precision - 2)
        j = next(
            (
                j + d * step
                for d in range(3)
                if Rmod(j + d * step, precision) == 28 % 3**precision
            )
        )
    need("Rmod(j, k) == 28 % 3 ** k", Rmod(j, k) == 28 % 3**k)
    return (j, 3 ** (k - 1))


def run(peak):
    cert = virtual_tree(peak)
    k = cert["guard_exponent"]
    residue, modulus = lifted_parameter(k)
    period = modulus * BINARY
    least = residue + modulus * ((OLD - residue) * pow(modulus, -1, BINARY) % BINARY)
    j = least + (peak + 1) * period
    need(
        "j % modulus == residue and (j - OLD) % BINARY == 0",
        j % modulus == residue and (j - OLD) % BINARY == 0,
    )
    need("Rmod(j, k) == 28 % 3 ** k", Rmod(j, k) == 28 % 3**k)
    A, bits = source_bits(j, 121)
    need("bits == source_bits(OLD, 121)[1]", bits == source_bits(OLD, 121)[1])
    # Replay both germs directly, without using the relative-state update.
    x = (pow(3, A, 2**123) - 10) % 2**123
    z = (pow(3, A + 13, 2**123) - 1) % 2**123
    source_odd = donor_odd = 0
    source_constant, donor_constant = -10, -1
    for t, source_bit in enumerate(bits):
        need("actual source bit in paired replay", x % 2 == source_bit)
        donor_bit = z % 2
        if source_bit:
            source_odd += 1
            source_constant = 3 * source_constant + 2**t
        if donor_bit:
            donor_odd += 1
            donor_constant = 3 * donor_constant + 2**t
        x = (3 * x + 1) // 2 if source_bit else x // 2
        z = (3 * z + 1) // 2 if donor_bit else z // 2
    need("exact paired odd counts", (source_odd, donor_odd) == (69, 56))
    need(
        "exact paired affine constants",
        source_constant == donor_constant == 1648691966868149746225273614651054085,
    )
    N = N0 + DN * j
    need(
        "N == 3 * (A - 2) // 2 and A + 13 < N - 1",
        N == 3 * (A - 2) // 2 and A + 13 < N - 1,
    )
    need("A < 2 ** (70 * peak)", A < 2 ** (70 * peak))
    need(
        "(17 * 2 ** 30 * pow(3 ** 23, -1, 32) - 4) % 32 == 28",
        (17 * 2**30 * pow(3**23, -1, 32) - 4) % 32 == 28,
    )
    threshold = F(cert["threshold"])
    need(
        "N - 1 > threshold.numerator.bit_length()",
        N - 1 > threshold.numerator.bit_length(),
    )
    rp = Rmod(j, k + 5)
    for row in cert["nodes"]:
        a, b = (F(row["a"]), F(row["b"]))
        den = max(a.denominator, b.denominator)
        an, bn = (int(a * den), int(b * den))
        v = 0
        d = den
        while d % 3 == 0:
            d //= 3
            v += 1
        val = (an * rp + bn) % 3 ** (v + 1)
        need("val % 3 ** v == 0", val % 3**v == 0)
        need(
            "val // 3 ** v * pow(d, -1, 3) % 3 == row['W'] % 3",
            val // 3**v * pow(d, -1, 3) % 3 == row["W"] % 3,
        )
    e, g = initial(13, 1)
    points = []
    for t in range(122):
        if t in (63, 64, 119, 120, 121):
            points.append([t, e, g])
        if t < 121:
            e, g = rel_step(e, g, bits[t])
    need("(e, g) == (0, 0)", (e, g) == (0, 0))
    summary = dict(
        peak=peak,
        nodes=len(cert["nodes"]),
        boundary=len(cert["boundary"]),
        max_inverse_odds=cert["maxodd"],
        guard_exponent=k,
        R_threshold=cert["threshold"],
        ternary_parameter_residue=residue,
        ternary_parameter_modulus=modulus,
        j=j,
        A=A,
        N=N,
        points=points,
        height_bound=f"A < 2^({70 * peak})",
        source_clock=N + 157,
        donor_clock=A + 134,
        price="2^(A+13) < 2^(N-1) < R",
    )
    return summary
