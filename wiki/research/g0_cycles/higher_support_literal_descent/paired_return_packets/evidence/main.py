"""Check fixed packet descents, the complete five-chart obstruction and controls.

The default run is the full declared check. No exploratory word search or
cached success output supplies a premise of the descent. The boundary
classification enumerates exactly 5005 B words and 126 C words. Infinite
packet lengths and the infinite obstruction are proved on the claim pages;
their fixed algebraic certificates and thresholds are checked here.
"""

from fractions import Fraction
import json
from math import gcd, lcm
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from words import (after, carry, compositions, cycle, decode, literal, orbit,
                   primitive_period, require, smooth_denominator, valuation_two,
                   value, word_map)
from reflected_checks import reflected_checks


def load(name):
    return json.loads((HERE / "assets" / name).read_text())


def physical_returns(data):
    maps = {}
    for label, row in data.items():
        p, c, q = row["map"]
        f = Fraction(p, q), Fraction(c, q)
        maps[label] = f
        require(after(literal(row["e"]), (Fraction(8), Fraction(1))) == f,
                label + " physical heavy-to-light return")
        require(literal(row["f"]) == after((Fraction(8), Fraction(1)), f),
                label + " physical light-to-heavy return")
        k, a = row["counts"]
        require(len(row["e"]) == len(row["f"]) == k, "physical step count")
        require(sum(row["e"]) == a + 3 and sum(row["f"]) == a - 3,
                "physical exponent counts and swap")
    # C is a genuine ordinary finite paired path, not a closed source.
    x, y = Fraction(1785), Fraction(223)
    for e, f in zip(data["C"]["e"], data["C"]["f"]):
        require(valuation_two(3 * x + 1) == e, "C actual left valuation")
        require(valuation_two(3 * y + 1) == f, "C actual right valuation")
        x, y = (3 * x + 1) / 2**e, (3 * y + 1) / 2**f
        require(x.denominator == y.denominator == 1 and min(x, y) > 0,
                "C ordinary intermediate phases")
    require((x, y) == (53, 425), "C actual exchanged endpoint")
    return maps


def certificate(cert, maps):
    t, s = tuple(map(Fraction, cert["T"])), tuple(map(Fraction, cert["S"]))
    p, h = cert["P"], cert["H"]
    require(all(z > 0 for z in t + s), "positive charts")
    require(all(smooth_denominator(z) for z in t + s), "smooth chart denominators")
    require(s == after(literal(p), t), "entry identity")
    require(after(s, maps["A"]) == after(literal(h), s), "inner A identity")
    require((len(h), sum(h)) == (12, 17), "inner A counts")
    for tail, exit_words in cert["exits"].items():
        f = word_map(tail, maps)
        q, v = exit_words["Q"], exit_words["V"]
        require(after(t, after(f, maps["A"])) == after(literal(q), s),
                tail + " complete A exit identity")
        require(after(t, f) == after(literal(v), t), tail + " singleton identity")
        k, a = (10, 16) if tail == "B" else (5, 10) if tail == "C" else (15, 26)
        require((len(v), sum(v)) == (k, a), "singleton counts")
        require((len(p) + len(q), sum(p) + sum(q)) == (12 + k, 17 + a),
                "entry and exit counts")
        # Check the induction boundary and one composite instance. The fixed
        # identities, not this finite list, prove every nonnegative run length.
        for n in (0, 1, 2, 7):
            w = v if n == 0 else p + h * (n - 1) + q
            fn = word_map("A" * n + tail, maps)
            require(after(t, fn) == after(literal(w), t), "composed packet identity")
            require((len(w), sum(w)) == (12 * n + k, 17 * n + a), "packet counts")


def buffer_libraries(maps):
    libraries = load("buffer_libraries.json")
    require([len(libraries[t]) for t in ("B", "C")] == [21, 4], "fixed library sizes")
    cores = {}
    for tail, library in libraries.items():
        cores[tail] = set()
        for cert in library:
            certificate(cert, maps)
            slope = Fraction(cert["T"][0])
            n, d = slope.numerator, slope.denominator
            for prime in (2, 3):
                while n % prime == 0:
                    n //= prime
                while d % prime == 0:
                    d //= prime
            cores[tail].add(Fraction(n, d))
    require(not cores["B"] & cores["C"], "these libraries cannot join by a power-of-two-and-three slope ratio")


def fixture(cert, case, physical):
    labels, target = [], []
    for n, tail in case["packets"]:
        require(n >= 0 and tail in cert["exits"], "declared packet")
        labels.extend("A" * n + tail)
        q, v = cert["exits"][tail]["Q"], cert["exits"][tail]["V"]
        target.extend(v if n == 0 else cert["P"] + cert["H"] * (n - 1) + q)
    require(len(labels) % 2 == 1, "odd number of physical exchanges")
    left, right = [], []
    for j, label in enumerate(labels):
        e, f = physical[label]["e"], physical[label]["f"]
        if j % 2:
            e, f = f, e
        left.extend(e)
        right.extend(f)
    source = left + right
    sx, tx = cycle(source), cycle(target)
    k, a = len(left), sum(source) // 2
    require(primitive_period(source) == len(source) == len(set(sx)),
            "original source is primitive")
    require(sx[0] == 8 * sx[k] + 1, "actual half-pairing seed")
    t = tuple(map(Fraction, cert["T"]))
    require(value(t, sx[k]) == tx[0], "source pays full target seam")
    require([k, a] == case["half_counts"] == [len(target), sum(target)], "half counts")
    require([primitive_period(source), primitive_period(target)] == case["periods"],
            "retained source and target primitive periods")
    require(primitive_period(target) <= k < primitive_period(source) and a < 2 * k,
            "original lexicographic rank and nontriviality guard")
    b = lcm(*(x.denominator for x in sx))
    tb = lcm(*(x.denominator for x in tx))
    require(b == tb > 1, "native fixture retains its nonunit conductor")
    for word, xs in ((source, sx), (target, tx)):
        ys = cycle(word, b)
        require(ys == [b * x for x in xs], "native homogeneity")
        require(all(y.denominator == 1 for y in ys), "every native phase is integral")
    differences, sums, ds = [], [], []
    for i in range(len(source)):
        d = sum(source[(i + j) % len(source)] for j in range(k)) - a
        ds.append(d)
        z = Fraction(2)**d * sx[(i + k) % len(source)]
        factor = 2 ** max(0, -d)
        differences.append(factor * (z - sx[i]))
        sums.append(factor * (z + sx[i]))
    require(max(map(abs, ds)) == 3, "variable height-three fixture")
    require(all(z.denominator == 1 for z in differences), "difference admission")
    require(any(z.denominator != 1 for z in sums), "ordinary sum admission remains unpaid")


def boundary_classification(rows):
    b_words = [(w, carry(w)) for w in compositions(10, 16)]
    c_words = [(w, carry(w)) for w in compositions(5, 10)]
    require((len(b_words), len(c_words)) == (5005, 126), "complete finite word domains")
    db, dc, cb, cc = 6487, 781, 70025, 83
    determinant = cb * dc - cc * db
    require(determinant == 54151104, "two-map determinant")
    core = determinant
    for prime in (2, 3):
        while core % prime == 0:
            core //= prime
    require(core == 282037, "full nonsmooth divisor")
    found = set()
    for _, b_carry in b_words:
        for _, c_carry in c_words:
            un = dc * b_carry - db * c_carry
            tn = cb * c_carry - cc * b_carry
            if un % core or tn % core:
                continue
            u, t = Fraction(un, determinant), Fraction(tn, determinant)
            require(u != 0, "nonconstant common affine chart")
            require(smooth_denominator(u) and smooth_denominator(t), "both chart normalizers")
            require(u * cb + db * t == b_carry and u * cc + dc * t == c_carry,
                    "both exact transformed carries")
            found.add((u, t))
    expected = {tuple(map(Fraction, row["T"])) for row in rows}
    require(found == expected and len(found) == 5, "complete five-chart classification")


def boundary_exclusions(rows):
    p, c, q = 531441, 607537, 131072
    require(p > q and (p - q) % 2, "expanding A and odd fixed denominator")
    for row in rows:
        u, t = map(Fraction, row["T"])
        fixed = u * Fraction(-c, p - q) + t
        escape = row["escape"]
        z = fixed
        require(z < 0 and valuation_two(z) == 0, "negative odd fixed point")
        for e in escape:
            require(z < 0 and valuation_two(3 * z + 1) == e, "exact escape prefix")
            z = (3 * z + 1) / 2**e
        require(z > 0, "fixed point escapes to positive half-line")
        for tail, r, d, s, k, a in (("B", 59049, 70025, 65536, 10, 16),
                                    ("C", 243, 83, 1024, 5, 10)):
            n0 = row["thresholds"][tail]
            j = (s - r) * c + (p - q) * d
            require(j > 0 and u > 0 and r % 2, "positive monotonicity numerator")
            det = s * q**n0 - r * p**n0
            error = u * j * q**n0 / ((p - q) * det)
            an_carry = c * (p**n0 - q**n0) // (p - q)
            root = Fraction(r * an_carry + d * q**n0, det)
            require(det < 0 and u * root + t == fixed + error, "exact fixed-point difference")
            require(valuation_two(error) >= sum(escape) + 1, "prefix stability at threshold")
            # Odd det for every n makes the valuation formula exactly affine
            # in n; p/q>1 makes the negative real error increase to zero.
            require(valuation_two(error) == valuation_two(u * j / (p - q)) + 17 * n0,
                    "valuation formula for all larger n")
            out = value(literal(escape), fixed + error)
            require(out > 0, "positive threshold endpoint")
            z = fixed + error
            for e in escape:
                require(valuation_two(3 * z + 1) == e, "threshold prefix valuation")
                z = (3 * z + 1) / 2**e
            require(z == out, "threshold endpoint replay")
            for n in range(1, n0):
                pn, qn = p**n, q**n
                cn = c * (pn - qn) // (p - q)
                forced_carry = u * (r * cn + d * qn) + t * (s * qn - r * pn)
                require(decode(forced_carry, 12 * n + k, 17 * n + a) is None,
                        "every finite exception fails literal decoding")


def balanced_shift(multiplier, forcing, xs, es):
    k, total = len(es), sum(es)
    for shift in range(1, k):
        if shift * total % k:
            continue
        a = shift * total // k
        ds = [sum(es[(i + j) % k] for j in range(shift)) - a for i in range(k)]
        ms = [Fraction(2)**ds[i] * xs[(i + shift) % k] - xs[i] for i in range(k)]
        require(all(x != 0 for x in ms) and min(ms) < 0 < max(ms), "primitive crossing")
        crossings = 0
        for i in range(k):
            nxt = (i + 1) % k
            require(2**es[i] * ms[nxt] == multiplier * ms[i] + forcing * (Fraction(2)**ds[i] - 1),
                    "balanced difference row")
            if ms[i] * ms[nxt] < 0:
                crossings += 1
                d = ds[i]
                v = abs(ms[i]) * 2 ** max(0, -d)
                require(d != 0 and v.denominator == 1 and v.numerator % 2,
                        "positive odd crossing gap")
                require(multiplier * v < abs(forcing) * (2**abs(d) - 1),
                        "strict crossing bound")
        require(crossings > 0, "at least one sign-changing row")


def controls_and_crossings():
    for m, b, start in ((3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13),
                         (5, 1, 17), (3, 1, -1), (3, 1, -5), (3, 1, -17), (3, 59, 217)):
        xs, es = orbit(m, b, start)
        for i, x in enumerate(xs):
            require(m * x + b == 2**es[i] * xs[(i + 1) % len(xs)], "closed control edge")
        require(not [(i, j) for i, x in enumerate(xs) for j, y in enumerate(xs)
                     if i != j and x == 8 * y + b], "control lacks actual seed relation")
        if min(xs) > 0:
            balanced_shift(m, b, xs, es)
    for row in load("native_sources.json"):
        xs, es = row["x"], row["e"]
        require(cycle(es, row["b"]) == xs, "retained native source")
        balanced_shift(3, row["b"], xs, es)
        if row["b"] == 125:
            require(es[7:10] == [1, 1, 3] and (xs[7], xs[10]) == (17371, 14731),
                    "actual native125 factor and endpoints")
            target = cycle(es[7:10], 125)
            require(target == [475, 775, 1225] and all(gcd(int(y), 125) == 25 for y in target),
                    "native factor does not supply a target coprime to forcing")
    require(3 * 25 + 1 == 4 * 19 and 3 * 3 + 1 == 2 * 5, "ordinary height-three crossing")
    require(8 * 3 - 25 == -1 and 4 * 5 - 19 == 1, "sharp local crossing signs")
    # A norm projection is not a literal target: the complete native source
    # gives p+q sqrt(2) = 45+40 sqrt(2), 91+60 sqrt(2).
    xs, es = orbit(3, 47, 85)
    require(xs == [85, 151, 125, 211] and es == [1, 2, 1, 3], "quadratic control source")
    require(abs(45**2 - 2 * 40**2) == 1175 and abs(91**2 - 2 * 60**2) == 1081,
            "quadratic absolute norms")
    require((3 * 1175 + 47) // 4 == 893 and (3 * 893 + 47) // 2 == 1363,
            "norm fails both tested literal edges")
    t = Fraction(1313, 108), Fraction(1181, 108)
    require(t[0] * 83 + (1024 - 243) * t[1] == Fraction(85945, 9),
            "first A/B chart fails singleton C integrality")
    forced_cb = t[0] * 76606667 + (67108864 - 14348907) * t[1]
    require(decode(forced_cb, 15, 26) is None, "first A/B chart fails compound CB literal word")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    data = load("certificates.json")
    maps = physical_returns(data["physical"])
    tasks = [("actual paired return identities and ordinary C path", lambda: None)]
    for cert in data["certificates"]:
        tasks.append((cert["name"] + " fixed identities and complete native fixtures",
                      lambda cert=cert: (certificate(cert, maps),
                                         [fixture(cert, f, data["physical"]) for f in cert["fixtures"]])))
    rows = load("boundary_charts.json")
    tasks.extend([
        ("fixed separate buffer libraries and disjoint slope cores", lambda: buffer_libraries(maps)),
        ("complete five-chart classification", lambda: boundary_classification(rows)),
        ("all-length exclusions: escape prefixes, thresholds and finite exceptions",
         lambda: boundary_exclusions(rows)),
        ("ordinary controls, balanced crossing bounds and norm failure", controls_and_crossings),
        ("normalized quotient and all-scale reflected-coefficient checks",
         lambda: reflected_checks(load("native_sources.json"))),
    ])
    for name, task in tasks:
        try:
            task()
        except Exception as error:
            check.check(name, False, str(error))
        else:
            check.check(name, True)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
