"""Separate Fraction and modular native replays of retained witnesses.

These are author checks, not independent verification for a tier.
"""

from fractions import Fraction as F
from . import quotient as qs
from .common import need


def T(x, a=3, c=1):
    return (a * x + c) // 2 if x % 2 else x // 2


def rational_step(x):
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def replay_entrance(j, row):
    k, u, v, rem = (row[x] for x in ("k", "u", "v", "remainder"))
    num = 2**u * qs.CNUM + (v * 3**k - rem) * qs.D
    need("replay.py: num == row['num']", num == row["num"])
    R3 = qs.Rmod(j, k + 16)
    need(
        "replay.py: rem == 2 ** u * ((R3 - 1) % 3 ** k) % 3 ** k",
        rem == 2**u * ((R3 - 1) % 3**k) % 3**k,
    )
    center = F(num, 3 ** (k + 23))
    coef = F(2**u, 3**k)
    s = row["landing"]["clock"]
    H = max(s + 2, 256)
    n2 = qs.CNUM * pow(qs.D, -1, 2**H) % 2**H
    m2 = ((2**u * n2 - rem) * pow(3**k, -1, 2**H) + v) % 2**H
    q = (m2 & -m2).bit_length() - 1
    need("replay.py: q == row['q']", q == row["q"])
    m3 = (2**u * (R3 - 1) - rem) // 3**k + v
    z3 = (m3 * pow(2**q, -1, 3**16) + 1) % 3**16
    r = 0
    while z3 % 3 == 0:
        z3 //= 3
        r += 1
    need("replay.py: r == row['r'] and r < 16", r == row["r"] and r < 16)
    hcenter = (center / 2**q + 1) * F(2**r, 3**r) - 1
    hcoef = coef * F(2**r, 2**q * 3**r)
    x = m2
    odds = 0
    word = []
    original_center = center
    original_coef = coef
    for t in range(s):
        bit = center.numerator % 2
        need("replay.py: x % 2 == bit", x % 2 == bit)
        word.append(bit)
        if bit:
            coef *= F(3, 2)
            odds += 1
        else:
            coef /= 2
        center = rational_step(center)
        x = T(x) % 2 ** (H - t - 1)
    need(
        "replay.py: center == row['landing']['value'] and odds == row['landing']['odds']",
        center == row["landing"]["value"] and odds == row["landing"]["odds"],
    )
    head_s = s - q + r
    need("replay.py: head_s >= 0", head_s >= 0)
    for _ in range(head_s):
        bit = hcenter.numerator % 2
        hcoef *= F(3, 2) if bit else F(1, 2)
        hcenter = rational_step(hcenter)
    need(
        "replay.py: (hcoef, hcenter) == (coef, center)",
        (hcoef, hcenter) == (coef, center),
    )
    aa = original_coef * F(2**r, 2**q * 3**r)
    bb = F(2**r * ((v + 2**q) * 3**k - 2**u - rem), 2**q * 3 ** (k + r))
    need("replay.py: 0 < aa < 1", 0 < aa < 1)
    N = 181549864782 + 188286357654 * j
    threshold = max(F(0), bb / (1 - aa), -bb / aa)
    need(
        "strict positive canonical price below unchanged R",
        N - 1 > abs(threshold.numerator).bit_length() + 2,
    )
    return dict(
        k=k,
        u=u,
        v=v,
        q=q,
        r=r,
        price_coefficient=str(aa),
        price_constant=str(bb),
        native_entrance_word="".join(map(str, word)),
        source_clock=row["source_clock"],
        head_clock=row["head_clock"],
        germ_d=row["d"],
        germ_c=row["c"],
        relative_meeting=row["meet"],
    )


def pair(j, d, c, t):
    A = 121033243190 + 125524238436 * j
    H = t + 3
    mod = 2**H
    x = (pow(3, A, mod) - 10) % mod
    y = (pow(3, A + d, mod) - c) % mod
    C = -10
    D = -c
    o = b = 0
    for i in range(t):
        xb = x % 2
        yb = y % 2
        if xb:
            o += 1
            C = 3 * C + 2**i
        if yb:
            b += 1
            D = 3 * D + 2**i
        x = T(x) % 2 ** (H - i - 1)
        y = T(y) % 2 ** (H - i - 1)
    need("replay.py: A + o == A + d + b and C == D", A + o == A + d + b and C == D)
    return dict(source_odds=o, donor_odds=b, common_carry=C)


def controls():
    out = []
    for a, c in ((3, -1), (5, 1)):
        bank = set()
        for m in range(1, 5):
            x = m
            seen = set()
            while x not in seen:
                seen.add(x)
                bank.add(x)
                x = T(x, a, c)
        x = 5
        seen = set()
        while x not in seen:
            need("replay.py: x not in bank", x not in bank)
            seen.add(x)
            x = T(x, a, c)
        out.append(dict(a=a, c=c, original=5, smaller_bank=sorted(bank)))
    return out
