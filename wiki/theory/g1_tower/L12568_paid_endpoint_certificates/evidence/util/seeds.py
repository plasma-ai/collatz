"""Exact replay of paid seeds, complete corrections and planted literal prefixes."""

import json
import math
from fractions import Fraction as Q
from pathlib import Path

from . import arithmetic as ar
from .arithmetic import CHECK

HERE = Path(__file__).resolve().parents[1] / "assets"
rho = Q(2, 3)
checks = 0


def require(ok, why):
    global checks
    checks += 1
    if not CHECK.check(why, bool(ok)):
        raise ValueError(why)


def conv(a, b, n):
    out = [0] * n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[: max(0, n - i)]):
                out[i + j] += x * y
    return out


def contact(P, c, n):
    powers = [[1], c, conv(c, c, n)]
    terms = [conv(p, f, n) for p, f in zip(P, powers)]
    return [sum(t[k] for t in terms) for k in range(n)]


def image(P, m):
    return [sum(x * 2**a * 3 ** (m - 1 - a) for a, x in enumerate(p)) for p in P]


def norm(P):
    return sum(abs(x) * rho**a for p in P for a, x in enumerate(p))


def value(P, m, C):
    return sum(x * (-C) ** j for j, x in enumerate(image(P, m)))


def integer_series(C, L):
    x = C - 1
    o = e = 0
    c = [0] * L
    while o < L:
        if x % 2:
            x = (3 * x + 1) // 2
            o += 1
        else:
            c[o] += 2**e
            e += 1
            x //= 2
    return c


def seed(r, c, C):
    m, s, P = r["m"], r["surplus"], r["form"]
    n = 2 * m - 2 + s
    require(all(len(p) == m for p in P), "length")
    require(P[1][-1] == P[2][-1] == 0, "native caps")
    require(all(type(x) is int for p in P for x in p), "integral coefficients")
    res = contact(P, c, len(c))
    require(not any(res[:n]), "complete contact")
    require(
        next((i for i, x in enumerate(res) if x), None) == r["exact_contact"],
        "exact first nonzero contact coefficient",
    )
    require(
        res[2 * m - 2 : 2 * m - 1 + s] == r["fresh_jet"], "entire recorded fresh jet"
    )
    require(norm(P) == Q(r["norm"]), "full weighted norm")
    require(
        sum(abs(x) for p in P for x in p) == int(r["unweighted_norm"]),
        "separate unweighted norm",
    )
    require(math.gcd(*(x for p in P for x in p)) == r["complete_content"], "content")
    im = image(P, m)
    require(im == r["image"], "image")
    if r.get("state") is not None:
        p = r["prime"]
        require(
            all(im[j] % p == pow(2, m, p) * r["state"][j] % p for j in range(3)),
            "point class",
        )
        require(
            pow((im[1] ** 2 - 4 * im[0] * im[2]) % p, (p - 1) // 2, p) == p - 1,
            "nonsplit",
        )
    if C is not None:
        I = value(P, m, C)
        require(I != 0 and I % 2**n == 0, "original source integer")
        require(I == int(r["source_value"]), "source value record")
        valuation = (abs(I) & -abs(I)).bit_length() - 1
        require(valuation == r["source_v2"], "exact original-source valuation")
        require(
            abs(I) <= 3 ** (m - 1) * max(1, C * C) * norm(P),
            "complete source upper bound",
        )
    if r.get("scalar_prime"):
        p = r["scalar_prime"]
        require(value(P, m, C) % p == pow(2, m, p), "one scalar character")
    for t in range(s + 1):
        B = [[0] * t + p for p in P]
        mt = m + t
        require(not any(contact(B, c, 2 * mt - 2)), "every transported normal order")
        require(norm(B) == rho**t * norm(P), "transported norm")
        require(image(B, mt) == [2**t * x for x in im], "transported image")


def correction(q, old, new, c, C):
    t = new["m"] - old["m"]
    B = [[0] * t + p for p in old["form"]]
    P = [[a - b for a, b in zip(p, r)] for p, r in zip(new["form"], B)]
    require(P == q["form"], "full correction coefficients")
    require(norm(P) == Q(q["norm"]), "full correction norm")
    n = 2 * new["m"] - 2
    s = new["surplus"]
    res = contact(P, c, n + s)
    ores = contact(B, c, n + s)
    require(not any(res[:n]), "correction normal contact")
    require(res[n:] == [-x for x in ores[n:]], "all fresh jets")
    require(image(P, new["m"]) == q["image"], "correction image")
    if C is not None:
        require(
            value(P, new["m"], C)
            == value(new["form"], new["m"], C) - 2**t * value(old["form"], old["m"], C),
            "unchanged actual source",
        )


def main():
    records = {}
    for name in ("half_clock", "four_block", "x27", "nonliteral3", "unit_scalar"):
        r = json.loads((HERE / f"{name}.json").read_text())
        records[name] = r
        c, C = r["c"], r["C"]
        require(
            [(x["m"], x["surplus"]) for x in r["seeds"]]
            == [(33, 10), (43, 13), (56, 13)],
            "complete seed domain",
        )
        if name == "half_clock":
            require(
                c == ar.half_clock(len(c)) and C is None, "full half-clock formal word"
            )
        if name == "four_block":
            require(
                c == ar.four_block(len(c)) and C is None, "full four-block formal word"
            )
        if name == "nonliteral3":
            require((c, C) == ar.nonliteral(len(c)), "bounded nonliteral control")
        if name == "x27":
            require(C == 28, "specified ordinary x27 source")
        if name == "unit_scalar":
            require(C.bit_length() == 327, "specified fixed unit source size")
        if name in ("x27", "unit_scalar"):
            require(c == integer_series(C, len(c)), "literal fixed-source coefficients")
        for row in r["seeds"]:
            seed(row, c, C)
        for q, old, new in zip(r["corrections"], r["seeds"], r["seeds"][1:]):
            correction(q, old, new, c, C)
    rep = json.loads((HERE / "repairs.json").read_text())
    r = records["four_block"]
    c = r["c"]
    seed(rep["fixed_class_shorter_surplus"], c, None)
    correction(
        rep["correction"], r["seeds"][1], rep["fixed_class_shorter_surplus"], c, None
    )
    ad = rep["adaptive_surplus13"]
    seed(ad, c, None)
    a, b, c0 = ad["normalized_image"]
    p = ad["prime"]
    require(
        pow((b * b - 4 * a * c0) % p, (p - 1) // 2, p) == p - 1,
        "changed normalized adaptive character",
    )
    for r in json.loads((HERE / "profiles.json").read_text()):
        m = r["m"]
        c = r["c"]
        basis = r["reduced_basis"]
        require(
            m == 33 and r["a"] == 16 and r["b"] in (23, 29, 34, 48),
            "planted run domain",
        )
        require(
            c == ar.planted(r["a"], r["b"], len(c)), "full planted literal coefficients"
        )
        ar.check_basis(c, m, 0, basis)
        require(
            all(not any(contact(P, c, 2 * m - 2)) for P in basis),
            "profile full basis contact",
        )
        selected = r["selected_form"]
        im = image(selected, m)
        g = math.gcd(*im)
        a, b, c0 = [x // g for x in im]
        p = r["selected_prime"]
        require(not any(contact(selected, c, 2 * m - 2)), "selected profile contact")
        require(
            pow((b * b - 4 * a * c0) % p, (p - 1) // 2, p) == p - 1,
            "profile nonsplit guard",
        )
        if r["b"] == 48:
            positive = r["positive_guard_form"]
            im = image(positive, m)
            g = math.gcd(*im)
            require(
                [x // g for x in im] == [-180666505, 43046721, 0],
                "positive linear profile image",
            )
            require(
                not any(contact(positive, c, 2 * m - 2)), "positive guard full contact"
            )
            require(
                norm(positive) == Q(14661269979136, 1853020188851841),
                "positive guard exact price",
            )
        if "dual" in r:
            psi = list(map(Q, r["dual"]))
            for i, P in enumerate(basis):
                pair = sum(
                    x * coeff * rho**a
                    for x, (a, coeff) in zip(
                        psi, [(a, v) for p0 in P for a, v in enumerate(p0)]
                    )
                )
                require(pair == int(i == len(basis) - 1), "exact unit dual pairing")
            require(
                1 / max(map(abs, psi)) == Q(r["last_minimum_lower"]),
                "unit dual lower bound",
            )
    require(
        len(json.loads((HERE / "profiles.json").read_text())) == 4,
        "all four planted runs",
    )
    r = json.loads((HERE / "scope_countermodels.json").read_text())
    P = r["periodic_form"]
    c = r["periodic_prefix"]
    m = r["m"]
    N = r["N"]
    require(
        (m, N) == (33, 64)
        and c == [2 ** (k // 3) if k % 3 == 0 else 0 for k in range(len(c))],
        "complete periodic-prefix countermodel",
    )
    require(not any(contact(P, c, N)), "periodic-prefix form")
    require(norm(P) == Q(70, 27), "periodic exact price")
    small = [p0[:4] for p0 in P]
    require(image(small, 4) == [-27, 11, 0], "minimal source denominator")
    floor = Q(2**N - 27, 11)
    require(
        floor == Q(r["abs_integer_realizer_floor"]) and floor > 2**16,
        "false information ceiling",
    )
    T = N + (1 + sum(c[:N])).bit_length() - 1
    require(T == r["T"] == 86, "entire literal precision")
    require(
        -27 * pow(11, -1, 2**T) % 2**T == int(r["least_positive_C"]),
        "least positive compatible source",
    )
    for name, cc, C in [
        ("constant", [1] + [0] * 70, -1),
        ("native", [2**i for i in range(71)], 3),
    ]:
        basis = ar.kernel(cc, 33)
        require(
            all(value(P, 33, C) == 0 for P in basis),
            name + ": entire point-image capture",
        )
    print(json.dumps({"direct_exact_checks": checks, "status": "pass"}))


if __name__ == "__main__":
    main()
