"""Complete comparison components and fixed ordinary CRT witnesses."""

from fractions import Fraction as F
from . import quotient as qs
from .transport import power_trace
from .common import need


def orbit(n):
    seen = []
    while n not in seen:
        seen.append(n)
        n = (3 * n + 1) // 2 if n % 2 else n // 2
    need("shadows.py: n in (1, 2) and 1 in seen", n in (1, 2) and 1 in seen)
    return seen


def comparison(R0):
    need("shadows.py: R0 % 96 == 28", R0 % 96 == 28)
    target = (27 * R0 + 12) // 16 - 1
    smaller = {str(m): orbit(m) for m in range(1, R0 - 1, 2) if (m + 1) % 3}
    need(
        "shadows.py: all((target not in path for path in smaller.values()))",
        all((target not in path for path in smaller.values())),
    )
    native = orbit(R0 - 1)
    need(
        "shadows.py: native[4] == target and target > 2",
        native[4] == target and target > 2,
    )
    return dict(R0=R0, target=target, smaller=smaller, source_orbit=native)


def tree(R0, peak):
    stack = [((27 * R0 + 12) // 16, F(27, 16), F(3, 4), 0, "")]
    seen = set()
    rows = []
    boundary = []
    omax = 0
    threshold = F(R0)
    while stack:
        W, a, b, o, word = stack.pop()
        need(
            "shadows.py: W == a * R0 + b and a <= peak and (W >= 2)",
            W == a * R0 + b and a <= peak and (W >= 2),
        )
        need(
            "shadows.py: W not in seen and W <= R0 * peak",
            W not in seen and W <= R0 * peak,
        )
        seen.add(W)
        omax = max(omax, o)
        if len(word) >= 2:
            need("shadows.py: b <= 0", b <= 0)
        if W % 2 == 0 and W % 3:
            need("shadows.py: W >= R0 and a >= 1", W >= R0 and a >= 1)
        rows.append(dict(W=W, a=str(a), b=str(b), o=o, word=word))
        if W % 3 == 1:
            continue
        for bit in (0, 1):
            if bit and W % 3:
                continue
            if bit:
                V, aa, bb, oo = (2 * W // 3, a * F(2, 3), b * F(2, 3), o + 1)
            else:
                V, aa, bb, oo = (2 * W - 1, 2 * a, 2 * b - 1, o)
            new = (V, aa, bb, oo, word + str(bit))
            if aa <= peak:
                stack.append(new)
            else:
                threshold = max(threshold, -bb / (aa - peak))
                boundary.append(dict(W=V, a=str(aa), b=str(bb), o=oo, word=new[-1]))
    need("shadows.py: len(rows) <= R0 * peak", len(rows) <= R0 * peak)
    return dict(
        R0=R0,
        peak=peak,
        nodes=rows,
        boundary=boundary,
        omax=omax,
        guard=omax + 1,
        threshold=str(threshold),
    )


def lift(R0, k):
    j = 0
    for p in range(2, k + 1):
        step = 3 ** (p - 2)
        choices = [
            j + d * step for d in range(3) if qs.Rmod(j + d * step, p) == R0 % 3**p
        ]
        need("shadows.py: len(choices) == 1", len(choices) == 1)
        j = choices[0]
    return (j, 3 ** (k - 1))


def fixed_original(cert):
    R0 = cert["R0"]
    P = cert["peak"]
    k = cert["guard"]
    a, mod = lift(R0, k)
    old = 326211293769454532
    binary = 2**117
    least = a + mod * ((old - a) * pow(mod, -1, binary) % binary)
    j = least + (P + 1) * mod * binary
    A = 121033243190 + 125524238436 * j
    N = 3 * (A - 2) // 2
    need(
        "shadows.py: j % mod == a and (j - old) % binary == 0",
        j % mod == a and (j - old) % binary == 0,
    )
    need("shadows.py: qs.Rmod(j, k) == R0 % 3 ** k", qs.Rmod(j, k) == R0 % 3**k)
    need(
        "shadows.py: (qs.Rmod(j, 2) - 28) % 9 in (3, 6)",
        (qs.Rmod(j, 2) - 28) % 9 in (3, 6),
    )
    thresh = F(cert["threshold"])
    need(
        "shadows.py: N - 1 > abs(thresh.numerator).bit_length() + 1",
        N - 1 > abs(thresh.numerator).bit_length() + 1,
    )
    rp = qs.Rmod(j, k + 2)
    for row in cert["nodes"]:
        aa, bb = (F(row["a"]), F(row["b"]))
        den = max(aa.denominator, bb.denominator)
        an, bn = (int(aa * den), int(bb * den))
        d = den
        o = 0
        while d % 3 == 0:
            d //= 3
            o += 1
        v = (an * rp + bn) % 3 ** (o + 1)
        need("shadows.py: v % 3 ** o == 0", v % 3**o == 0)
        need(
            "shadows.py: v // 3 ** o * pow(d, -1, 3) % 3 == row['W'] % 3",
            v // 3**o * pow(d, -1, 3) % 3 == row["W"] % 3,
        )
        need("shadows.py: R0 % 32 == 28", R0 % 32 == 28)
        if row["W"] % 2 == 0 and row["W"] % 3:
            need(
                "shadows.py: aa >= 1 and aa * R0 + bb >= R0",
                aa >= 1 and aa * R0 + bb >= R0,
            )
    source = power_trace(A, 10, 121)
    donor = power_trace(A + 13, 1, 121)
    need(
        "shadows.py: source[121][0] == 13 + donor[121][0]",
        source[121][0] == 13 + donor[121][0],
    )
    need("shadows.py: source[121][1] == donor[121][1]", source[121][1] == donor[121][1])
    need("shadows.py: A + 13 < N - 1", A + 13 < N - 1)
    return dict(
        R0=R0,
        P=P,
        nodes=len(cert["nodes"]),
        boundary=len(cert["boundary"]),
        omax=cert["omax"],
        guard=k,
        threshold=cert["threshold"],
        j=j,
        A=A,
        N=N,
        parameter_residue=a,
        parameter_modulus=mod,
        v3_R_minus_28=1,
        unit=(R0 - 28) // 3 % 3,
        later_source_clock=N + 157,
        later_head_clock=A + 134,
    )
