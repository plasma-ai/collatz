"""Unique numerator decoding and source-derived native cycle construction."""

from fractions import Fraction as F
from math import gcd

from .checks import require
from .ring import orbit
from .words import numerator


def decode(S, p, k):
    bits = []
    rem = S
    count = k
    for _ in range(p):
        if rem % 2:
            if count <= 0:
                return None
            rem = (rem - 3 ** (count - 1)) // 2
            count -= 1
            bits.append("1")
        else:
            rem //= 2
            bits.append("0")
        if rem < 0:
            return None
    return "".join(bits) if rem == 0 and count == 0 else None


def model(es, a=59, b=39, d=32):
    u = "1101" * 3
    C = numerator(u)
    A = 3**9
    source = "".join((u + "0" * e for e in es))
    target = []
    for e in es:
        Q = 2 ** (12 + e)
        S = F(a * C + b * (Q - A), d)
        if S.denominator != 1:
            return None
        v = decode(int(S), 12 + e, 9)
        if v is None:
            return None
        target.append(v)
    target = "".join(target)
    D, src = orbit(source)
    Dt, dst = orbit(target)
    require(D == Dt, "D == Dt")
    require(d * dst[0] == a * src[0] + b * D, "full edited numerator identity")
    if D <= 0:
        return None
    s = D // gcd(D, src[0])
    xs = [F(s * x, D) for x in src]
    ys = [F(s * y, D) for y in dst]
    require(
        all((x.denominator == 1 for x in xs)), "all((x.denominator == 1 for x in xs))"
    )
    require(
        all((y.denominator == 1 for y in ys)), "all((y.denominator == 1 for y in ys))"
    )
    for w, values in ((source, xs), (target, ys)):
        for i, (bit, value) in enumerate(zip(w, values, strict=True)):
            require(int(value) % 2 == int(bit), "every literal native parity")
            next_value = (3 * value + s) / 2 if bit == "1" else value / 2
            require(
                next_value == values[(i + 1) % len(values)], "every closed native step"
            )
    j = 0
    for e in es:
        require(ys[j] == F(a * xs[j] + b * s, d), "ys[j] == F(a * xs[j] + b * s, d)")
        j += 12 + e
    return {
        "es": es,
        "source": source,
        "target": target,
        "D": D,
        "s": s,
        "source_start": str(xs[0]),
        "target_start": str(ys[0]),
        "source_min": str(min(xs)),
        "target_min": str(min(ys)),
        "source_max": str(max(xs)),
        "target_max": str(max(ys)),
        "descent": max(ys) < max(xs),
    }
