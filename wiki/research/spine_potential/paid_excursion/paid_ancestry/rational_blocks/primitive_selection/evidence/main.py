"""Exact primitive-selection and shadow evidence; no search or success cache.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/main.py

Default and --quick check the same retained assets and algebraic controls.
Arithmetic is integer/Fraction, with python-flint for small exact ranks and
determinants and the existing literal native-path helper. Expected runtime is
under one minute. No optimization, lattice reduction, or asymptotic estimate
is performed. All inputs resolve relative to this file; no output is required.
"""

from fractions import Fraction as F
from itertools import product
import json
from math import floor, gcd, lcm
from pathlib import Path
import sys

from flint import fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "evidence" / "util"))
from hankel_paid import native, replay, words


def need(condition, label):
    if not condition:
        raise RuntimeError(label)


def decode(item):
    if set(item) == {"num", "den"}:
        return F(item["num"], item["den"])
    return item


def asset(name):
    return json.loads((HERE / "assets" / name).read_text(), object_hook=decode)


def residual(c, e, i):
    return sum(x * e[i+j] for j, x in enumerate(c))


def delta(c):
    return max(sum(x for x in c if x > 0), -sum(x for x in c if x < 0))


def suffixes(c, p, q):
    out = [F(0)] * len(c)
    value, weight = F(0), F(1)
    for j in range(len(c)-1, -1, -1):
        value += c[j] * weight
        out[j] = value
        weight *= F(q, p)
    return out


def representation(c, p, q):
    c = list(c)
    while c and not c[-1]:
        c.pop()
    need(c and c[-1] > 0, "positive leading coefficient")
    common = gcd(*c)
    c = [x // common for x in c]
    K = len(c)-1
    U = [0] * (K+1)
    value = 0
    for j in range(K, -1, -1):
        value = p*value+c[j]*q**(K-j)
        U[j] = value
    need(U[0] > 0 and min(U) >= 0, "all native suffix signs")
    C = U[0]
    b = [q**j * U[j+1] for j in range(K)]
    t = gcd(C, *b)
    need(q**K % t == 0, "primitive coefficient divisor divides q-power")
    C, b, g = C//t, [x//t for x in b], q**K//t
    raw = [0] * (K+1)
    raw[0] = C
    for j, value in enumerate(b):
        raw[j] -= p*value
        raw[j+1] += q*value
    need(raw == [g*x for x in c] and gcd(C, *b) == 1,
         "literal primitive representation")
    return dict(c=c, C=C, b=b, primitive_divisor=g)


def paid(e, source, h, p, q, r, c, stored=None):
    need(isinstance(source, int) and source > 0 and h > 0,
         "ordinary positive original and nonempty row interval")
    need(all(isinstance(x, int) and x >= 0 for x in e), "nonnegative integer digits")
    E = max(e)
    need(E >= 1 and h+len(c)-1 <= len(e), "complete admission including terminal digit")
    V = replay(source, e, p, q, r)
    Z = [(p-q)*v+r for v in V]
    need(all(x > 0 for x in Z), "positive native states")
    if E == 1:
        native(source, e, p, q, r)
    cert = representation(c, p, q)
    c, C, b, g = cert["c"], cert["C"], cert["b"], cert["primitive_divisor"]
    need(all(residual(c, e, i) == 0 for i in range(h)), "every original digit row")
    S = sum(x*z for x, z in zip(c, Z))
    a0 = sum(x*e[j] for j, x in enumerate(b))
    ah = sum(x*e[h+j] for j, x in enumerate(b))
    need(S > 0 and S % q**h == 0, "nonzero positive divisible state sum")
    need(g*S == C*Z[0]+(p-q)*a0, "unchanged original and actual initial digit payment")
    phi = sum(F(x)*F(p, q)**j for j, x in enumerate(c))
    need(phi == F(C, g), "primitive rational evaluation")
    need(F(S) == phi*F(q, p)**h*Z[h]+F(p-q, g)*F(q, p)**h*ah,
         "complete endpoint identity")
    price = F(Z[0]+E)*phi/q**h + min(F(E*delta(c)), F((p-q)*ah, g))/p**h
    need(price*q**h >= S >= q**h, "both source and endpoint paid with the actual alphabet")
    if stored is not None:
        need(C == stored["C"] and g == stored.get("primitive_divisor", stored.get("g")),
             "retained primitive numerator and divisor")
        need(ah == stored["endpoint"], "retained complete terminal mass")
        if "b" in stored:
            held = stored["b"]
            need(len(held) >= len(b) and held[:len(b)] == b and not any(held[len(b):]),
                 "retained primitive quotient including zero boundary coefficients")
    return cert, price


def selections():
    rows = asset("integer_selection.json")
    need(len(rows) == 16 and sum(max(x["word"]) == 1 for x in rows) == 13,
         "all direct binary and full-alphabet selections")
    for row in rows:
        _, price = paid(row["word"], row["source"], row["h"], row["p"], row["q"], row["r"], row["c"], row)
        need(price == F(row["paid_num"], row["paid_den"]), "literal stored joint price")
    baselines = asset("linear_width.json")
    need([x["h"] for x in baselines] == [4, 6, 8, 12, 16], "all width baseline inputs")
    for row in baselines:
        e = list(map(int, row["word"])) if isinstance(row["word"], str) else row["word"]
        paid(e, row["source"], row["h"], row["p"], row["q"], row["r"], row["c"], row)
    e, c = [1, 1, 0], [3, -3, 1]
    need(residual(c, e, 0) == 0 and sum(F(x)*F(9, 8)**j for j, x in enumerate(c)) == F(57, 64),
         "positive-evaluation orientation counterexample")
    need(F(-3)+F(9, 8) == F(-15, 8), "the native suffix really is negative")
    native(63, e, 9, 8, 0)
    return True


def rounding_identity(B, a, row, p, q, strong_margin=False):
    J = len(B[0])
    v = [sum(a[i]*B[i][j] for i in range(len(B))) for j in range(J)]
    Lv = suffixes(v, p, q)
    need(min(Lv) > 0, "exact real suffix margin")
    if strong_margin:
        need(min(Lv)/max(map(abs, v)) > F(99, 100), "projective margin exceeds 99/100")
    LB = [suffixes(b, p, q) for b in B]
    E = [sum(abs(L[j]) for L in LB)/2 for j in range(J)]
    T = floor(max(x/y for x, y in zip(E, Lv)))+1
    n = [floor(T*x+F(1, 2)) for x in a]
    c = [sum(n[i]*B[i][j] for i in range(len(B))) for j in range(J)]
    Lc = suffixes(c, p, q)
    need(T == row["T"] and c == row["c"] and n == row["n"], "literal integer rounding")
    need(all(T*y > x and abs(z-T*y) <= x for x, y, z in zip(E, Lv, Lc)),
         "all suffix rounding errors and strict margins")
    radius = F(sum(max(map(abs, b)) for b in B), 2)
    need(max(map(abs, c)) <= T*max(map(abs, v))+radius, "complete coefficient-height bound")
    clear = lcm(*(x.denominator for x in v))
    raw = [int(clear*x) for x in v]
    common = gcd(*raw)
    need(max(abs(x//common) for x in raw) == row["direct_primitive_height"],
         "direct-clearing comparison is recomputed")
    return c


def rounding_and_duals():
    data = asset("rounding.json")
    need(len(data["cases"]) == 7, "all repaired rounding cases")
    for row in data["cases"]:
        B, e, h = row["B"], row["word"], row["h"]
        need(all(all(residual(b, e, i) == 0 for i in range(h)) for b in B),
             "every vector in the selected short span kills every original row")
        need(fmpz_mat(B).rank() == len(B), "selected span dimension")
        c = rounding_identity(B, row["a"], row, row["p"], row["q"], True)
        paid(e, row["source"], h, row["p"], row["q"], row["r"], c, row["cert"])
    for key in ("full_alphabet_dual", "binary_dual"):
        row = data[key]
        p, q = row.get("p", 9), row.get("q", 8)
        B = row["B"] if "B" in row else [row["c"]]
        Z = replay(row["source"], row["word"], p, q, 0)
        need(fmpz_mat(B).rank() == len(B), "independent source-zero directions")
        expected = [F(row["source"])] + [F(p-q, p)*row["word"][j]*F(q, p)**j for j in range(row["J"]-1)]
        need(row["w"] == expected and expected[0] > 0 and min(expected) >= 0,
             "literal positive-source dual weights")
        for b in B:
            need(all(residual(b, row["word"], i) == 0 for i in range(row["h"])), "dual full rows")
            need(sum(x*y for x, y in zip(b, Z)) == 0, "actual zero source evaluation")
            need(sum(x*y for x, y in zip(expected, suffixes(b, p, q))) == 0, "exact dual equation")
    need(len(data["full_alphabet_dual"]["B"]) == 31, "full-alphabet short subspace retained")
    return True


def coordinate_margin():
    rows = asset("coordinate_margin.json")
    need([x["K"] for x in rows] == [7, 15, 31, 63], "all coordinate-box counterexamples")
    need(len({x["source"] for x in rows}) == 1, "one unchanged all-one original")
    for row in rows:
        B, p, q, K = row["B"], row["p"], row["q"], row["K"]
        D = []
        for b in B:
            s, quotient = 0, []
            for x in b[:-1]:
                s -= x
                quotient.append(s)
            need(s == b[-1], "exact integer division by x-1")
            D.append(quotient)
        need(abs(int(fmpz_mat(D).det())) == 1, "complete saturated coefficient basis")
        L = [suffixes(b, p, q) for b in B]
        need(L[0][0] == F(p-q, p**K) and all(x[0] == 0 for x in L[1:]), "coordinate-box upper bound")
        need(max(max(map(abs, b)) for b in B) == 17, "bounded-height stress basis")
        good = [-1]+[0]*(K-1)+[1]
        need(min(suffixes(good, p, q)) == 1-F(q, p)**K, "robust adapted direction")
        c = rounding_identity(B, row["rounded"]["a"], row["rounded"], p, q)
        cert, _ = paid(row["word"], row["source"], row["h"], p, q, 0, c, row["repaired"])
        need(cert["c"] == good and row["rounded"]["T"] == 9, "same-basis repair")
        need(row["rounded"]["direct_primitive_height"] == 10**60+7, "large clearing cost avoided")
        need(sum(-x for x in good) == 0, "negative native fixed point loses the positive sign")
    return True


def complemented_prefixes():
    rows = asset("complemented_prefix.json")
    need(len(rows) == 24, "all complemented-prefix tests")
    originals = {}
    for row in rows:
        p, q, r, D, e = row["p"], row["q"], row["r"], row["D"], row["word"]
        key = (p, q, r)
        originals.setdefault(key, set()).add(row["source"])
        need(row["h"] == D-1 and row["K"] == D+1 and p < q*q, "structured rate domain")
        need(all(e[D+j] == 1-e[j] for j in range(D)), "literal complementary prefix")
        need(min(suffixes(row["c"], p, q)) == 1-F(q, p), "uniform normalized margin")
        cert, _ = paid(e, row["source"], D-1, p, q, r, row["c"], row["cert"])
        need(cert["C"] == (p-q)*(p**D+q**D) and cert["primitive_divisor"] == q**(D+1),
             "closed primitive numerator and divisor")
    need(len(originals) == 4 and all(len(v) == 1 for v in originals.values()), "one original per dictionary")
    return True


def circular_span(points):
    x = sorted(set(a % 1 for a in points))
    gaps = [b-a for a, b in zip(x, x[1:])] + [1+x[0]-x[-1]]
    return 1-max(gaps)


def fractional(G, p, q):
    P = [-G[0]] + [G[j-1]-(G[j] if j < len(G) else 0) for j in range(1, len(G)+1)]
    previous = F(0)
    for j in range(4*len(G)+20):
        value = ((P[j] if j < len(P) else 0)+q*previous)/p
        if value.denominator != 1:
            need((p*value).denominator == 1, "first fractional coefficient lies in p inverse integers")
            return value
        previous = value
    raise RuntimeError("fractional-coefficient test bound exhausted")


def shadows():
    count = special = 0
    for p, q in ((9, 8), (2187, 2048), (243, 128), (25, 8), (3, 2), (4, 3)):
        for G in product(range(-2, 3), repeat=4):
            if not any(G) or sum(F(x)*F(p, q)**j for j, x in enumerate(G)) == 0:
                continue
            a = fractional(G, p, q)
            need(circular_span([F(0), a, -a]) >= F(2, p), "unrestricted torus width lower control")
            count += 1
        for G in ([1], [p], [p*p], [p+1, -q], [-1, 1]):
            a = fractional(G, p, q)
            need(circular_span([F(0), a, -a]) >= F(2, p), "delayed fractional coefficient")
            special += 1
        need(circular_span([F(-1), F(0), F(1)]) == 0, "annihilator real-width counterexample")
    need((count, special) == (3744, 30), "all algebraic shadow cases")
    data = asset("paired_shadow.json")
    e = words(320)["thue_morse"]
    need(data["pair"] == [0, 1] and len(data["rows"]) == 2, "paired original rows")
    intervals = []
    for i in data["pair"]:
        a = F(1, 81)*sum(F(e[i+1+j])*F(8, 9)**j for j in range(80))
        intervals.append((a, a+F(8, 9)**80/9))
    need(intervals[0][0] > intervals[1][1], "exact complete follower crossing enclosure")
    for row in data["rows"]:
        need(row["H"] == 33, "overlap has 33 distinct rows")
        paid(e, row["source"], row["H"], 9, 8, 0, row["c"], row)
    for p, q in ((9, 8), (2187, 2048), (243, 128), (25, 8)):
        a0, a1 = F(1, p+q), F(q, p*(p+q))
        need(a0-a1 == F(p-q, p)*(F(1, p)-a1) > 0, "automatic periodic crossing")
        need(F(1, p)+a0-a1 == F(2, p+q), "periodic real spread")
    z = 1
    digits = []
    for _ in range(80):
        bit = z % 2
        digits.append(bit)
        z = (3*z+bit)//2
    need(digits == data["q2_control"]["digits"] and z == data["q2_control"]["terminal"], "positive q2 control")
    need(F(7, 9) > F(7, 18) and (1-F(9, 8))/2 == F(-1, 16), "centered theorem hypotheses fail")
    need(F(128-106, 243-128) == F(22, 115), "native inverse needs its congruence")
    need([(-1-r) % (p-q) for p, q, r in ((2187, 2048, 0), (243, 128, 106), (25, 8, 12))]
         == [138, 8, 4], "reflection changes the native lattice")
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, operation in (
        ("primitive integer selections and fully admitted width baselines", selections),
        ("short-span rounding and exact source-zero duals", rounding_and_duals),
        ("coordinate-box obstruction and same-basis repair", coordinate_margin),
        ("complemented prefixes with fixed originals and full endpoints", complemented_prefixes),
        ("torus width, native lattices and paired crossing controls", shadows),
    ):
        try:
            checker.check(label, operation())
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
