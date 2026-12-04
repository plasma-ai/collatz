"""Local and closed rational counterexamples to insufficient residue inputs."""

from .checks import require


def run():
    from fractions import Fraction as F
    from math import gcd

    P = (1, 2, 1, 2, 2)
    Q = (1, 2, 1, 2, 1, 2, 2)
    U = P * 2 + Q
    V = P + Q

    def af(w):
        a, b = (F(1), F(0))
        for e in w:
            a, b = (3 * a / 2**e, (3 * b + 1) / 2**e)
        return (a, b)

    def native(x, w):
        for e in w:
            z = 3 * x + 1
            require(x > 0 and x % 2 == 1, "x > 0 and x % 2 == 1")
            require((z & -z).bit_length() - 1 == e, "(z & -z).bit_length() - 1 == e")
            x = z >> e
        return x

    K = 263357891
    out = U * 2 + V
    n, E = (len(out), sum(out))
    _, off = af(out)
    N = int(off * 2**E)
    mod2 = 2 ** (E + 1)
    x2 = (2**E - N) * pow(3**n, -1, mod2) % mod2
    mod3 = 3**12
    x3 = 1662005 * pow(2**19, -1, mod3) % mod3
    x = x2 + mod2 * ((x3 - x2) * pow(mod2, -1, mod3) % mod3)
    mod = mod2 * mod3
    res = (1 - 1662005) * pow(7153, -1, K) % K
    x += mod * ((res - x) * pow(mod, -1, K) % K)
    pred = F(2**19 * x - 1662005, 3**12)
    require(pred.denominator == 1 and pred > 0, "pred.denominator == 1 and pred > 0")
    require(native(int(pred), V) == x, "native(int(pred), V) == x")
    native(x, out)
    require((7153 * x + 1662005) % K == 1, "(7153 * x + 1662005) % K == 1")
    H = (F(138999121542547, 139959180950931), -F(2**27 * 1662005, 3**12 * K))
    y = H[0] * x + H[1]
    require(y.denominator == K, "y.denominator == K")
    require(
        x == 1732526460116190126840254913383376763,
        "x == 1732526460116190126840254913383376763",
    )
    require(
        pred == 1709207292477240350708401436900697979,
        "pred == 1709207292477240350708401436900697979",
    )
    require((n, E) == (46, 73), "(n, E) == (46, 73)")
    a = F(129140163, 134217728)
    b = F(531441, 524288)
    e = F(3**18, 2**12)
    require(a * b * b < 1, "a * b * b < 1")
    for p, u, v in ((3607, 304, 601), (73013, 36508, 73012)):
        mod = p * p
        aa = a.numerator * pow(a.denominator, -1, mod) % mod
        bb = b.numerator * pow(b.denominator, -1, mod) % mod
        A = (pow(aa, u, mod) - 1) % mod
        B = (pow(bb, v, mod) - 1) % mod
        require(A % p == 0 and B % p == 0, "A % p == 0 and B % p == 0")
        A //= p
        B //= p
        require(A % p != 0 and (A + B) % p != 0, "A % p != 0 and (A + B) % p != 0")
        require(v <= 2 * u, "v <= 2 * u")
        em = e.numerator * pow(e.denominator, -1, p) % p
        residue = em * pow((1 - aa) % p, -1, p) * A * pow((A + B) % p, -1, p) % p
        require(
            (A, B, residue)
            == ((265, 1454, 1947) if p == 3607 else (58437, 15912, 31287)),
            "(A, B, residue) == ((265, 1454, 1947) if p == 3607 else (58437, 15912, 31287))",
        )
        pu = 129140163**u
        qu = 134217728**u
        pv = 531441**v
        qv = 524288**v
        yy = F(pv * (qu - pu), qu * qv - pu * pv) * e / (1 - a)
        xx = (yy - 1662005) / 7153
        require(
            xx > 0 and yy.denominator % p != 0, "xx > 0 and yy.denominator % p != 0"
        )
        require(
            yy.numerator * pow(yy.denominator, -1, p) % p == residue,
            "yy.numerator * pow(yy.denominator, -1, p) % p == residue",
        )
