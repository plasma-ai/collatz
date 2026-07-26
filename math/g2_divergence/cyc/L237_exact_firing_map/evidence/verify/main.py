#!/usr/bin/env python3
"""V12 independent attack on L237 (exact firing map).

Own log series (Mercator ln 2 / ln(3/2), disjoint from the atanh
route), own CF, own closed form and direct mechanism:

1. Recompute the ENTIRE 50-row table (n_req(m), X_fire(m)) for
   m = 91..140 from my own enclosures and compare against the pinned
   integers copied from the filed _proof.md.
2. My own both-sides battery at every row: DirectFire(X_fire(m), m)
   and not DirectFire(X_fire(m) - 1, m), where DirectFire is my own
   n*-threshold + rung-vs-target evaluation.
3. Untested region beyond the table: m = 141..160 -- closed form
   still yields strictly increasing X_fire with both-sides agreement
   (the lemma covers the whole band; the table stops at 140).
4. Plateau increment law: along an n_req plateau, consecutive
   X_fire increments lie in {floor(s/ln2), ceil(s/ln2)} -- the exact
   integer form of "linear in m along the plateau".
5. Endpoint/cascade: fire sets at X_0 (exactly {91, 92}) and X*
   (exactly {91..97}) via my direct mechanism; stop and first-rung
   ratio brackets; X_fire(92) ~ 2^69.06 bracket 2^69 < X_fire(92) <
   2^70; the never-a-tie sanity (ceil endpoints agree at every row).

Exit 0 iff all pass. Runtime ~5 s.
"""

import sys
from fractions import Fraction

X0 = 2 ** 71 - 1
XSTAR = 17233559145553948757361
BAND = Fraction(14784, 10 ** 4)
FAILURES = []

TABLE = {
    91: (36, 609200610546956684043), 92: (36, 615895122750769394857),
    93: (38, 3682196883689853745429), 94: (38, 3721790398568239269573),
    95: (38, 3761383913446624793718), 96: (39, 6959281685084000397613),
    97: (40, 10872345145840354577094), 98: (41, 18088697898461615511276),
    99: (42, 29369793659148960010704), 100: (43, 48124313239994825980883),
    101: (44, 1157241100859664103129552),
    102: (44, 1168698933541442955635786),
    103: (44, 1180156766223221808142019),
    104: (44, 1191614598905000660648252),
    105: (44, 1203072431586779513154485),
    106: (44, 1214530264268558365660718),
    107: (44, 1225988096950337218166951),
    108: (44, 1237445929632116070673185),
    109: (45, 6115173053636252933425708),
    110: (45, 6171275558715484611714018),
    111: (45, 6227378063794716290002327),
    112: (46, 283122116364863734519878463),
    113: (46, 285649992403835732149520235),
    114: (46, 288177868442807729779162007),
    115: (46, 290705744481779727408803779),
    116: (46, 293233620520751725038445551),
    117: (46, 295761496559723722668087323),
    118: (46, 298289372598695720297729095),
    119: (46, 300817248637667717927370867),
    120: (46, 303345124676639715557012639),
    121: (48, 912181100372271054466985613),
    122: (49, 30874346396635757114204894001),
    123: (49, 31127414809722935451206573460),
    124: (49, 31380483222810113788208252919),
    125: (49, 31633551635897292125209932378),
    126: (49, 31886620048984470462211611837),
    127: (49, 32139688462071648799213291296),
    128: (49, 32392756875158827136214970755),
    129: (49, 32645825288246005473216650214),
    130: (49, 32898893701333183810218329673),
    131: (51, 98799470136194785832505288655),
    132: (52, 165702298601923172949224083966),
    133: (53, 568189055018820846784419535358),
    134: (53, 572461153176857093752723441639),
    135: (53, 576733251334893340721027347920),
    136: (53, 581005349492929587689331254200),
    137: (55, 2823062601547510962150364928010),
    138: (55, 2843668897909171626107666861791),
    139: (55, 2864275194270832290064968795573),
    140: (56, 7458456987647329710941718429413),
}


def check(label, ok):
    print(("[ok] " if ok else "[FAIL] ") + label)
    if not ok:
        FAILURES.append(label)


def ln2_enclosure(terms):
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += Fraction(1, k * 2 ** k)
    return total, total + Fraction(1, (terms + 1) * 2 ** terms)


def ln32_enclosure(terms):
    total = Fraction(0)
    for k in range(1, terms + 1):
        total += Fraction(1, k * 3 ** k)
    return total, total + Fraction(1, 2 * (terms + 1) * 3 ** terms)


def lt(a, b):
    alo, ahi = a if isinstance(a, tuple) else (a, a)
    blo, bhi = b if isinstance(b, tuple) else (b, b)
    if ahi < blo:
        return True
    if bhi < alo:
        return False
    raise ArithmeticError("undecided")


def cf_from_interval(lo, hi, max_terms):
    out = []
    while len(out) < max_terms:
        fl, fh = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if fl != fh:
            break
        out.append(fl)
        lo, hi = 1 / (hi - fh), 1 / (lo - fl)
    return out


def conv(quots):
    ps, qs = [quots[0]], [1]
    pp, qp = 1, 0
    for a in quots[1:]:
        pp, pn = ps[-1], a * ps[-1] + pp
        qp, qn = qs[-1], a * qs[-1] + qp
        ps.append(pn)
        qs.append(qn)
    return ps, qs


ln2 = ln2_enclosure(700)
l32 = ln32_enclosure(450)
delta = ((ln2[0] + l32[0]) / ln2[1], (ln2[1] + l32[1]) / ln2[0])
quots = cf_from_interval(*delta, 130)
ps, qs = conv(quots)
check(f"ladder depth {len(qs)} covers m = 160 pricing", len(qs) >= 70)


def target(m):
    return (BAND * delta[0] ** m, BAND * delta[1] ** m)


def my_n_req(m):
    t = target(m)
    for n, q in enumerate(qs):
        if not lt(Fraction(q), t):
            return n
    raise RuntimeError("ladder exhausted")


def my_x_fire(m):
    nr = my_n_req(m)
    s = qs[nr - 1] + qs[nr]
    lo, hi = Fraction(m * s) / ln2[1], Fraction(m * s) / ln2[0]
    cl = -((-lo.numerator) // lo.denominator)
    ch = -((-hi.numerator) // hi.denominator)
    if cl != ch:
        raise ArithmeticError(f"ceil undecided at m={m}")
    return nr, cl


def my_fire(x, m):
    thr = (Fraction(x) * ln2[0] / m, Fraction(x) * ln2[1] / m)
    for n in range(len(qs) - 1):
        if lt(thr, Fraction(qs[n] + qs[n + 1])):
            return not lt(Fraction(qs[n]), target(m))
    raise RuntimeError("ladder exhausted")


# --- 1 + 2: full table recomputation and both-sides -------------------

mine = {m: my_x_fire(m) for m in range(91, 141)}
check("all 50 pinned rows reproduced (n_req and X_fire) independently",
      all(mine[m] == TABLE[m] for m in TABLE))
check("X_fire strictly increasing over 91..140",
      all(mine[m][1] < mine[m + 1][1] for m in range(91, 140)))
check("both-sides battery (my direct mechanism), all 50 rows",
      all(my_fire(TABLE[m][1], m) and not my_fire(TABLE[m][1] - 1, m)
          for m in TABLE))

# --- 3: beyond the table, m = 141..160 --------------------------------

beyond = {m: my_x_fire(m) for m in range(141, 161)}
seq = [mine[140][1]] + [beyond[m][1] for m in range(141, 161)]
check("beyond-table m = 141..160: X_fire strictly increasing",
      all(a < b for a, b in zip(seq, seq[1:])))
check("beyond-table both-sides agreement, 20 rows",
      all(my_fire(beyond[m][1], m) and not my_fire(beyond[m][1] - 1, m)
          for m in range(141, 161)))
check("beyond-table n_req >= 2 everywhere",
      all(beyond[m][0] >= 2 for m in beyond))

# --- 4: plateau increment law -----------------------------------------

ok_plateau = True
for m in range(91, 140):
    if mine[m][0] == mine[m + 1][0]:  # same plateau
        nr = mine[m][0]
        s = qs[nr - 1] + qs[nr]
        lo = Fraction(s) / ln2[1]
        hi = Fraction(s) / ln2[0]
        fl = lo.numerator // lo.denominator
        cl = -((-hi.numerator) // hi.denominator)
        inc = mine[m + 1][1] - mine[m][1]
        ok_plateau &= fl <= inc <= cl
check("plateau increment law: increments = s/ln2 up to rounding",
      ok_plateau)

# --- 5: endpoints, cascade, brackets ----------------------------------

fire_x0 = {m for m in range(91, 141) if my_fire(X0, m)}
check("fire set at X_0 = {91, 92}", fire_x0 == {91, 92})
fire_star = {m for m in range(91, 141) if my_fire(XSTAR, m)}
check("fire set at X* = {91..97}", fire_star == set(range(91, 98)))
check("X_fire(92) in (2^69, 2^70)",
      2 ** 69 < TABLE[92][1] < 2 ** 70)
check("stop ratio X*/X_fire(98) in (0.9526, 0.9528)",
      Fraction(9526, 10 ** 4) < Fraction(XSTAR, TABLE[98][1])
      < Fraction(9528, 10 ** 4))
check("first rung X_fire(93)/X_0 in (1.5594, 1.5596)",
      Fraction(15594, 10 ** 4) < Fraction(TABLE[93][1], X0)
      < Fraction(15596, 10 ** 4))
check("X_fire(92) <= X_0 < X_fire(93)",
      TABLE[92][1] <= X0 < TABLE[93][1])
check("n_req(91) = 36 both sides: q_36 >= target(91) > q_35",
      not lt(Fraction(qs[36]), target(91))
      and lt(Fraction(qs[35]), target(91)))

if FAILURES:
    print(f"FAILURES ({len(FAILURES)}): " + "; ".join(FAILURES))
    sys.exit(1)
print("ALL ATTACK CHECKS PASS -- L237 table and structure survive the "
      "independent route")
sys.exit(0)
