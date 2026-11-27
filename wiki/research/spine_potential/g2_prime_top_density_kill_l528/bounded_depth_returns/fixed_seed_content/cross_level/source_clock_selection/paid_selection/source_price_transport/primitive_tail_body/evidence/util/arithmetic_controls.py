"""Exact checks for the real-tail, two-place, digit and section attacks.

No infinite ordinary orbit is inferred from these finite checks.
"""
from fractions import Fraction as F
from math import gcd
import json


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def block_residues(n):
    """All 2**n G98 residue classes modulo 8**n, by inverse branches."""
    mod = 8**n
    inv = pow(9, -1, mod)
    points = {0}
    for _ in range(n):
        points = {(8*y-e)*inv % mod for y in points for e in (0, 1)}
    need(len(points) == 2**n, "G98 cylinder count")
    return points


def survive(y, cap=100):
    es = []
    while len(es) < cap and y % 8 in (0, 7):
        e = int(y % 8 == 7)
        es.append(e)
        y = (9*y+e)//8
    return es, y


def digits(y, base):
    ds = []
    while y:
        y, d = divmod(y, base)
        ds.append(d)
    return ds or [0]


out = {}
sections = []
for depth in range(1, 7):
    mod = 8**depth
    points = block_residues(depth)
    sets = []
    for n in range(65):
        unit = pow(pow(9, -1, mod), n, mod)
        sets.append(frozenset(unit*y % mod for y in points))
    count = len(set(sets))
    # Check the exact section identity on all finite residue classes.
    for n in range(1, min(depth, 3)+1):
        bigger = block_residues(depth+n)
        actual = {y//(8**n) for y in bigger if y % (8**n) == 0}
        need(actual == set(sets[n]), "zero-prefix section identity")
    sections.append({"depth": depth, "classes": len(points),
                     "distinct_sections_0_to_64": count})
out["base8_sections"] = sections

# Multiplicative orbit cannot fit inside all G98 cylinders. LTE supplies
# ord_(2**(3L))(9**r) = 2**max(0,3L-3-v2(r)). Verify small exact instances.
orders = []
for r in (1, 2, 3, 4, 8, 16, 24, 32):
    v = (r & -r).bit_length()-1
    depth = (3+v)//2 + 1
    mod = 8**depth
    step = pow(9, r, mod)
    x, seen = 1, set()
    while x not in seen:
        seen.add(x)
        x = x*step % mod
    expected = 2**max(0, 3*depth-3-v)
    need(len(seen) == expected, "multiplicative order formula")
    need(len(seen) > 2**depth, "orbit exceeds allowed cylinder count")
    allowed = block_residues(depth)
    witness = next(-a % mod for a in seen if -a % mod not in allowed)
    orders.append({"r": r, "depth": depth, "order": expected,
                   "allowed_classes": len(allowed), "excluded_residue": witness})
out["section_nonperiodicity_order_tests"] = orders

# Arithmetic digit hypotheses are not supplied by the macro word.
y = 120
ys = [y]
es = []
for _ in range(3):
    need(y % 8 in (0, 7), "valid witness step")
    e = int(y % 8 == 7)
    es.append(e)
    y = (9*y+e)//8
    ys.append(y)
need(es == [0, 1, 0] and ys == [120, 135, 152, 171], "digit witness")
need(digits(120, 8) == [0, 7, 1], "base8 forbidden canonical digit")
need(digits(171, 9) == [0, 1, 2], "base9 carry digit")
out["canonical_digit_counterexample"] = {"states": ys, "labels": es,
                                         "base8_start_lsd_first": digits(120, 8),
                                         "base9_end_lsd_first": digits(171, 9)}

# A real-convergent formal H2 word with unbounded tails at depth-one full pd
# cuts: product over j>=1 of (EEC)**(6*j) C**j. Depth never exceeds two.
word, cuts, extra_starts = [], [], []
for j in range(1, 21):
    for _ in range(6*j):
        word.extend("EEC")
    cuts.append((j, len(word)-2))
    extra_starts.append((j, len(word)))
    word.extend("C"*j)
R = [F(0)]*(len(word)+1)
for t in range(len(word)-1, -1, -1):
    R[t] = F(2, 3)*R[t+1] if word[t] == "E" else 2*R[t+1]+1
tail_rows = []
for j, t in cuts:
    lower = F(2, 3)*(2**(j+1)-1)
    need(R[t] >= lower, "unbounded depth-one tail lower bound")
    need(word[t:t+2] == ["E", "C"], "depth-one cut")
    # Future letters have E-run length <=2. This proves full pd beyond
    # the finite test horizon too, for the specified infinite word.
    tail_rows.append({"j": j, "cut": t, "lower_bound": str(lower),
                      "truncated_tail_floor": R[t].numerator//R[t].denominator})
need(F(2)*F(8, 9)**6 < 1, "summable stage ratio")
out["unbounded_formal_H2_real_tails"] = {
    "horizon": len(word), "stage_reciprocal_ratio": str(F(2)*F(8, 9)**6),
    "cuts": tail_rows}

# General map identities and the two-place window modulus. Native p=5 uses
# shifted z=3*x+1; signed three sources test the algebra without positivity.
checks = {"3": 0, "5": 0, "signed3": 0}
clock_checks = 0
for p, sources, group in ((3, range(1, 301), "3"),
                           (5, range(1, 101), "5"),
                           (3, range(-100, 0), "signed3")):
    for x0 in sources:
        z = (p-2)*x0+1
        zs, w = [z], []
        for t in range(150):
            if z % 2 == 0:
                w.append("E")
                z = p*z//2
            else:
                w.append("C")
                z = (z+1)//2
            zs.append(z)
        for m, j in ((3, 0), (4, 1), (5, 2), (6, 3)):
            seen = {}
            for t in range(len(w)-m+1):
                s, count = t, 0
                while s and count < j:
                    s -= 1
                    count += w[s] == "E"
                if count < j:
                    continue
                key = (tuple(w[s:t]), tuple(w[t:t+m]))
                if key in seen:
                    s0, t0 = seen[key]
                    diff = zs[t]-zs[t0]
                    need(diff % (2**m*p**j) == 0, "two-place modulus")
                    # The past modulus transports back exactly; it is not
                    # a free improvement over the original starting clock.
                    length = t-s
                    d0 = zs[s]-zs[s0]
                    need(2**length*diff == p**j*d0, "clock payment identity")
                    need((diff % (2**m*p**j) == 0) ==
                         (d0 % (2**(m+length)) == 0), "one-sided equivalence")
                    checks[group] += 1
                    clock_checks += 1
                else:
                    seen[key] = (s, t)
out["window_modulus_controls"] = checks
out["paid_clock_identities"] = clock_checks

# Periodic W98 words have the SAME rational two-place value in [-1,0].
# Positive or negative divergent integer realizers are not supplied.
periodic = []
for period in ((0,), (1,), (0, 1), (0, 0, 1), (0, 1, 1, 0)):
    h = len(period)
    b = sum(e*8**i*9**(h-1-i) for i, e in enumerate(period))
    y = -F(b, 9**h-8**h)
    yy = y
    for e in period:
        yy = (9*yy+e)/8
    need(yy == y, "periodic rational value")
    need(-1 <= y <= 0, "signed rational interval")
    mod = 8**12
    finite = sum(e*pow(8, i, mod)*pow(9, -i-1, mod)
                 for i, e in enumerate((period*13)[:12])) % mod
    need(y.numerator*pow(y.denominator, -1, mod) % mod == -finite % mod,
         "same two-place periodic sum")
    periodic.append({"labels": period, "Y": str(y)})
out["periodic_signed_controls"] = periodic

print(json.dumps(out, indent=2))
