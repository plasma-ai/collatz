"""Exact cut and two-arc splice tests; all arithmetic is rational/integer.

These are finite controls, not an ordinary-source coverage theorem.
The public entry point is the adjacent evidence/main.py.
"""

from fractions import Fraction as F


def need(ok, context):
    if not ok:
        raise AssertionError(context)


def carry(w, m):
    c, s = 0, 0
    for i, e in enumerate(w):
        c += m ** (len(w) - 1 - i) * 2**s
        s += e
    return c


def determinant(w, m):
    return 2 ** sum(w) - m ** len(w)


def primitive(w):
    for k in range(1, len(w) + 1):
        if len(w) % k == 0 and w == w[:k] * (len(w) // k):
            return w[:k]
    raise AssertionError(w)


def canon(w):
    v = primitive(w)
    return min(v[i:] + v[:i] for i in range(len(v)))


def phases(w, m, d):
    z = F(d * carry(w, m), determinant(w, m))
    ans, x = [], z
    for e in w:
        need(x.numerator % 2 and x.denominator % 2, ("odd phase", w, x))
        ans.append(x)
        x = (m * x + d) / 2**e
    need(x == z, ("closure", w, ans, x))
    return tuple(ans)


def arc(w, i, n):
    return tuple(w[(i + t) % len(w)] for t in range(n))


def candidate(w, m, d):
    v = canon(w)
    xs = phases(v, m, d)
    return {
        "word": v,
        "period": len(v),
        "total": sum(v),
        "integer": all(x.denominator == 1 for x in xs),
        "positive": min(xs) > 0,
        "nonconstant": len(v) > 1,
        "maximum": str(max(xs)),
        "phases": tuple(map(str, xs)),
        "normalized_conductor": (xs[0] / d).denominator,
    }


controls = [
    ("ordinary_1", 3, 1, (2,)),
    ("minus_5", 3, -1, (1, 2)),
    ("minus_17", 3, -1, (1, 1, 1, 2, 1, 1, 4)),
    ("five_1", 5, 1, (1, 4)),
    ("five_13", 5, 1, (1, 1, 5)),
    ("five_17", 5, 1, (3, 1, 3)),
    ("negative_1", 3, 1, (1,)),
    ("negative_5", 3, 1, (1, 2)),
    ("negative_17", 3, 1, (1, 1, 1, 2, 1, 1, 4)),
    ("forcing5_19", 3, 5, (1, 1, 3)),
    ("forcing5_23", 3, 5, (1, 2, 2)),
    ("prime_native", 3, 13 * 186793, (1,) * 12 + (2, 3, 7)),
    ("prime_normalized", 3, 1, (1,) * 12 + (2, 3, 7)),
]


def main():
    report = {}
    checks = 0
    for name, m, d, w in controls:
        xs = phases(w, m, d)
        source_integer = all(x.denominator == 1 for x in xs)
        k = len(w)
        data = {"source": candidate(w, m, d), "cut_count": 0,
                "splice_count": 0, "cuts": {}, "splices": {}}
        for i in range(k):
            for n in range(1, k):
                u = arc(w, i, n)
                du = determinant(u, m)
                z = F(d * carry(u, m), du)
                delta = xs[(i + n) % k] - xs[i]
                need(z == xs[i] + F(2 ** sum(u), du) * delta,
                     ("cut identity", name, i, n))
                if source_integer:
                    need((z.denominator == 1) == (int(delta) % abs(du) == 0),
                         ("cut divisibility", name, i, n))
                recovered = z * F(du * carry(arc(w, i, k), m),
                                  determinant(w, m) * carry(u, m))
                need(recovered == xs[i], ("decorated inverse", name, i, n))
                checks += 1
                data["cut_count"] += 1
                result = candidate(u, m, d)
                if result["integer"] and result["positive"]:
                    key = str(result["word"])
                    data["cuts"].setdefault(key, dict(result, cuts=[]))
                    data["cuts"][key]["cuts"].append((i, n))
            # Two nonempty disjoint arcs, with both omitted gaps nonempty.
            for a in range(1, k - 2):
                for b in range(1, k - a - 1):
                    for c in range(1, k - a - b):
                        u, v = arc(w, i, a), arc(w, i + a + b, c)
                        duv = determinant(u + v, m)
                        j, h, ell = (i + a) % k, (i + a + b) % k, (i + a + b + c) % k
                        defect = 2 ** sum(v) * (xs[ell] - xs[i]) + m**c * (xs[j] - xs[h])
                        z = F(d * carry(u + v, m), duv)
                        need(z == xs[i] + F(2 ** sum(u), duv) * defect,
                             ("splice identity", name, i, a, b, c))
                        if source_integer:
                            need((z.denominator == 1) == (int(defect) % abs(duv) == 0),
                                 ("splice divisibility", name, i, a, b, c))
                        checks += 1
                        data["splice_count"] += 1
                        result = candidate(u + v, m, d)
                        if result["integer"] and result["positive"]:
                            key = str(result["word"])
                            data["splices"].setdefault(key, dict(result, splices=[]))
                            data["splices"][key]["splices"].append((i, a, b, c))
        report[name] = data
        accepted_cuts = [z for z in data["cuts"].values() if z["nonconstant"]]
        accepted_splices = [z for z in data["splices"].values() if z["nonconstant"]]
        print(name, "source_integer", source_integer,
              "cuts", data["cut_count"], "splices", data["splice_count"],
              "positive_nonconstant_cut_targets", len(accepted_cuts),
              "positive_nonconstant_splice_targets", len(accepted_splices))
        for kind, rows in (("cut", accepted_cuts), ("splice", accepted_splices)):
            for row in rows:
                print(" ", kind, row["word"], "max", row["maximum"],
                      "normalized_conductor", row["normalized_conductor"])
    prime_cuts = report["prime_native"]["cuts"]
    witness = prime_cuts[str((1, 1, 1, 2, 3))]
    need(witness["period"] == 5 and witness["maximum"] == str(797 * 186793), witness)
    need(witness["normalized_conductor"] == 13, witness)
    need((9, 5) in witness["cuts"], witness)
    # Exact single-prime implication counterexample on an integer unit-forcing source.
    w = (1, 1, 5)
    need(determinant(w, 5) == 3 and carry(w, 5) == 39, "source13")
    need(determinant((1, 1), 5) == -21 and carry((1, 1), 5) == 7, "cut13")
    need(carry(w, 5) % 3 == 0 and carry((1, 1), 5) % 3 != 0,
         "closed multiplier is not zero carry")
    # All prime divisors can cancel without their full powers cancelling.
    pp_word = (1, 1, 1, 5)
    need(determinant(pp_word, 3) == 175 and carry(pp_word, 3) == 65, "prime powers")
    need((7 * 65) % 35 == 0 and (7 * 65) % 175 != 0, "radical is insufficient")
    need(phases(pp_word, 3, 7)[0] == F(13, 5), "prime-power witness")
    report["identity_checks"] = checks
    print("identity_checks", checks)
    return report
