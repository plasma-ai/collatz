#!/usr/bin/env python3
"""Independent re-derivation of the rational-germ transfer-law claims.

Written from the recorded *statements* only; no code or data is imported
from the probe of record.  Ranges are deliberately DISJOINT from the probe's
(probe: x < 100000 / x < 200000; here: 10**6 .. 10**6+40000 and a separate
Mersenne-scale band), and every table is recomputed from its stated rule rather
than read back from the probe's JSON.

Every check prints its own claim and its own count.  A silent pass is a bug:
the driver prints one line per check and a final tally.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

# --- committed (19,30) constants, recomputed from the cell data -------------
R_ODD, E_LEN = 19, 30
B = 3**R_ODD - 2**E_LEN
A = 21_805_902_836
Q = A - 4 * B

FAILS: list[str] = []


def check(label: str, ok: bool, detail: str = "") -> None:
    print(f"[{'ok ' if ok else 'FAIL'}] {label}{(' :: ' + detail) if detail else ''}")
    if not ok:
        FAILS.append(label)


def v2(n: int) -> int:
    assert n != 0, "v2(0) undefined"
    n = abs(n)
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def T(x: int, c: int = 1) -> int:
    return (3 * x + c) // 2 if x % 2 else x // 2


def G(x, a=A, b=B):
    return 4 * b * x + a


# ===========================================================================
print("== constants ==")
check("B = 3^19 - 2^30 = 88519643", B == 88_519_643, f"B={B}")
check("Q = A - 4B = 8 * 2681478033", Q == 8 * 2_681_478_033, f"Q={Q}")
check("v2(Q) = 3 and Q/8 odd", v2(Q) == 3 and (Q // 8) % 2 == 1)
check("A >= 4B > 0 (CP2 hypothesis holds at the committed germ)", A >= 4 * B > 0)
check("v2(A) = 2", v2(A) == 2)

# ===========================================================================
print("\n== A1(i): one-step laws, eq (1)-(3), disjoint band ==")
LO, HI = 10**6, 10**6 + 40_000
step_bad = val_bad = 0
branches: Counter[str] = Counter()
naive_wrong = 0
for x in range(LO, HI):
    gx, gtx = G(x), G(T(x))
    if x % 2:
        step_bad += int(2 * gtx != 3 * gx + (4 * B - A))
        u, w = 3 * gx, 4 * B - A
    else:
        step_bad += int(2 * gtx != gx + A)
        u, w = gx, A
    hu, hw = v2(u), v2(w)
    if hu < hw:
        pred, br = hu - 1, "left_lower"
    elif hu > hw:
        pred, br = hw - 1, "right_lower"
    else:
        pred, br = hu + v2(u >> hu) + v2(1) * 0 + v2((u >> hu) + (w >> hw)) - 1, "equal"
        pred = hu + v2((u >> hu) + (w >> hw)) - 1
    branches[("odd_" if x % 2 else "even_") + br] += 1
    val_bad += int(pred != v2(gtx))
    if br == "equal":
        naive_wrong += int(min(hu, hw) - 1 != v2(gtx))
check(f"odd/even one-step identity on {HI-LO} states", step_bad == 0, f"bad={step_bad}")
check("three-branch valuation law (2)/(3) exact", val_bad == 0, f"bad={val_bad}")
print(f"       branch census: {dict(sorted(branches.items()))}")
check(
    "min-rule REFUTED in every equality branch (audit hotspot)",
    naive_wrong == branches["odd_equal"] + branches["even_equal"] > 0,
    f"min-rule wrong on {naive_wrong} of {branches['odd_equal'] + branches['even_equal']} equality cases",
)
# s=1 calibration: the integer germ's odd carry vanishes exactly at s=1
check(
    "integer-germ calibration: odd carry 4b(1-s) vanishes iff s=1",
    all((4 * bb - 4 * bb * s == 0) == (s == 1) for bb in (1, 3, B) for s in range(1, 6)),
)

# ===========================================================================
print("\n== A1(ii): one-hop law, eq (4)-(7), disjoint band ==")
hop_bad = tu_bad = hopval_bad = form_bad = 0
hop_branches: Counter[str] = Counter()
deep_read_not3 = 0
exit_not2 = 0
for x in range(LO + 1, HI, 2):
    d = v2(x + 1)
    m = (x + 1) >> d
    exit_v = 3**d * m - 1               # = T^d(x), the first even iterate
    # independent confirmation that T^d really lands there
    y = x
    for _ in range(d):
        y = T(y)
    tu_bad += int(y != exit_v or y % 2 != 0)
    g = v2(exit_v)
    xp = exit_v >> g
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    tu_bad += int(mp * 2 ** (dp + g) != 3**d * m + (2**g - 1))   # THEOREM U
    K1 = 4 * B * (3**d - 2**d) + A * (2 ** (d + g) - 3**d)
    K2 = 4 * B * 2**d * (2**g - 1) + (A - 4 * B) * (2 ** (d + g) - 3**d)
    hop_bad += int(K1 != K2)
    hop_bad += int(2 ** (d + g) * G(xp) != 3**d * G(x) + K1)
    hu, hw = v2(3**d * G(x)), v2(K1)
    if hu < hw:
        pred, br = hu - (d + g), "left_lower"
    elif hu > hw:
        pred, br = hw - (d + g), "right_lower"
    else:
        pred, br = hu + v2((3**d * G(x) >> hu) + (K1 >> hw)) - (d + g), "equal"
    hop_branches[br] += 1
    hopval_bad += int(pred != v2(G(xp)))
    form_bad += int(G(x) != 2 ** (d + 2) * B * m + Q)
    form_bad += int(G(xp) != 2 ** (dp + 2) * B * mp + Q)
    if d >= 2:
        deep_read_not3 += int(v2(G(x)) != 3)
    exit_not2 += int(v2(G(exit_v)) != 2)
check("T^d(x) = 3^d m - 1 and THEOREM U hop identity", tu_bad == 0, f"bad={tu_bad}")
check("hop carry K: two closed forms agree and eq (4) exact", hop_bad == 0, f"bad={hop_bad}")
check("hop valuation law (6) exact incl. equality branch", hopval_bad == 0, f"bad={hopval_bad}")
print(f"       hop branch census: {dict(sorted(hop_branches.items()))}")
check("landing-coordinate form (7) exact", form_bad == 0, f"bad={form_bad}")
check(
    "eq (21) depth>=2 collapse: EVERY d>=2 anchor reads exactly 3",
    deep_read_not3 == 0,
    f"violations={deep_read_not3}",
)
check("eq (22): EVERY even exit reads exactly 2", exit_not2 == 0, f"violations={exit_not2}")

# depth-one congruence ladder, checked as an identity not a histogram
d1_bad = 0
for m in range(1, 40_001, 2):
    x = 2 * m - 1
    d1_bad += int(v2(G(x)) != 3 + v2(B * m + Q // 8))
check("eq (21) d=1 branch: read = 3 + v2(Bm + Q/8) on 20000 mantissas", d1_bad == 0)

# ===========================================================================
print("\n== A1(iii): CP2 analogue, eq (16)-(19) ==")
# the exact witnesses, recomputed by hand-arithmetic
w1 = (8, 3, 1)
g1v = G(w1[2], a=w1[0], b=w1[1])
s1 = 3 * v2(G(T(w1[2]), a=w1[0], b=w1[1])) - 2
check(
    "(a,b,x)=(8,3,1) breaks unrestricted CP2",
    (1 << s1) > g1v**3 and (1 << s1, g1v**3) == (8192, 8000),
    f"G=20, k=1 score={s1}, 2^13={1<<s1} > {g1v**3}",
)
w2 = (4, 3, 3)
g2v = G(w2[2], a=w2[0], b=w2[1])
s2 = 3 * v2(G(T(w2[2]), a=w2[0], b=w2[1])) - 2
check(
    "(a,b,x)=(4,3,3) is a second, independent breach",
    (1 << s2) > g2v**3,
    f"G={g2v}, k=1 score={s2}, 2^{s2}={1<<s2} > {g2v**3}",
)
check("both witnesses violate the repaired hypothesis a >= 4b",
      w1[0] < 4 * w1[1] and w2[0] < 4 * w2[1])

# the one-step domination that carries the repaired proof, on a grid
dom_bad = 0
dom_checks = 0
for a in range(4, 400, 3):
    for b in range(1, 40):
        if a < 4 * b:
            continue
        for x in range(1, 300):
            lhs, rhs = G(T(x), a, b), Fraction(3, 2) * G(x, a, b)
            dom_bad += int(not (lhs <= rhs))
            if x % 2 == 0:
                dom_bad += int(not (lhs <= G(x, a, b)))
            dom_checks += 1
check(
    f"repaired hypothesis => G(Tx) <= (3/2)G(x) (and <= G(x) on even steps), {dom_checks} pairs",
    dom_bad == 0,
    f"bad={dom_bad}",
)
# the certificate that makes the k-coefficient negative
check("integer certificate 3^3 < 2^5 (=> 3 log2 3 - 5 < 0)", 3**3 < 2**5, "27 < 32")

# the full ceiling, evaluated as an exact future-max on a disjoint band
def future_max(x0: int, score, cap: int = 2_000_000) -> int:
    """max_k(score(T^k x) - 2k), exact, by walking to the 1<->2 cycle."""
    s1_, s2_ = score(1), score(2)
    d1_ = max(s1_, s2_ - 2)
    d2_ = max(s2_, d1_ - 2)
    assert d1_ == max(s1_, d2_ - 2)
    cache = {1: d1_, 2: d2_}
    path = []
    cur = x0
    while cur not in cache:
        assert len(path) < cap, "cap"
        path.append(cur)
        cur = T(cur)
    val = cache[cur]
    for y in reversed(path):
        val = max(score(y), val - 2)
        cache[y] = val
    return cache[x0]


ceil_bad = 0
for x in range(LO, LO + 4000):
    dv = future_max(x, lambda y: 3 * v2(G(y)))
    ceil_bad += int((1 << dv) > G(x) ** 3)
check(
    "eq (19) 2^{D3^{(a,b)}(x)} <= (4bx+a)^3 on 4000 disjoint states",
    ceil_bad == 0,
    f"bad={ceil_bad}",
)

# ===========================================================================
print("\n== A1: the exact block recursion, eq (14)-(15) ==")
rec_bad = ord_collapse_bad = ord_bare_display_bad = 0
rec_branches: Counter[str] = Counter()
collapse_wrong = 0     # does R collapse to the ordinary 3d'-2g?  it must not
for x in range(LO + 1, LO + 8001, 2):
    d = v2(x + 1)
    m = (x + 1) >> d
    e0 = 3**d * m - 1
    g = v2(e0)
    xp = e0 >> g
    dp = v2(xp + 1)
    L = g + dp
    ys = [e0]
    for _ in range(L):
        ys.append(T(ys[-1]))
    Rloc = max(3 * v2(G(y)) - 2 * t for t, y in enumerate(ys[:-1]))
    Qr = future_max(e0, lambda y: 3 * v2(G(y)))
    Qrp = future_max(ys[-1], lambda y: 3 * v2(G(y)))
    rec_bad += int(Qr != max(Rloc, Qrp - 2 * L))
    rec_branches["reset" if Rloc > Qrp - 2 * L else ("carry" if Rloc < Qrp - 2 * L else "tie")] += 1
    collapse_wrong += int(Rloc != 3 * dp - 2 * g)
    # the ORDINARY currency collapses to max(0, 3d'-2g): the t=0 even point
    # contributes 0, so the bare display 3d'-2g is only right when it is >= 0.
    Rord = max(3 * v2(y + 1) - 2 * t for t, y in enumerate(ys[:-1]))
    ord_collapse_bad += int(Rord != max(0, 3 * dp - 2 * g))
    ord_bare_display_bad += int(Rord != 3 * dp - 2 * g)
check("eq (14) inclusive block recursion exact (rational currency)", rec_bad == 0, f"bad={rec_bad}")
check(
    "ordinary reset collapses to max(0, 3d'-2g) exactly",
    ord_collapse_bad == 0,
    f"bad={ord_collapse_bad}",
)
check(
    "NOTE: the bare form 3d'-2g is wrong whenever 3d' < 2g (t=0 even point pays 0)",
    ord_bare_display_bad > 0,
    f"bare display wrong on {ord_bare_display_bad} of 4000 blocks",
)
print(f"       branch census: {dict(sorted(rec_branches.items()))}")
check(
    "the rational reset R does NOT collapse to 3d'-2g (L577(C) contrast), while the ordinary one does",
    collapse_wrong > 0,
    f"non-collapse on {collapse_wrong} of 4000 blocks",
)

# ===========================================================================
print("\n== A2: the (19,30) ladder, TG's recorded arrays ==")
# independent construction: the 2-adic root of the germ, times 4 (two even steps)
def ladder_start(mlevel: int, precision_shift: int = 0) -> int:
    """A positive representative of the (19,30) cell core, 2-adically.

    precision_shift=0 reproduces L331's recorded rung r_m == -a b^{-1}
    (mod 2^{mN+1}), whose germ read at the core is mN+1.  precision_shift=2
    takes the root two bits deeper, giving read mN+3.  Both are legitimate
    ladder representatives; the reads differ, which is the point checked below.
    """
    mod = 1 << (E_LEN * mlevel + 1 + precision_shift)
    root = (-(A // 4) * pow(B, -1, mod)) % mod   # 4B*root + A == 0 mod 2^(...)
    assert (4 * B * root + A) % mod == 0
    return 4 * root                              # two even steps land on the root


tg_arrays = []
fs7_arrays = []
tg_deep = []
fs7_deep = []
phase_bad = 0
for mlevel in (2, 3, 4):
    x0 = ladder_start(mlevel, precision_shift=-2)
    xs = [x0]
    for _ in range(E_LEN * mlevel):
        xs.append(T(xs[-1]))
    tg_arrays.append([v2(G(xs[2 + E_LEN * i])) for i in range(mlevel)])
    fs7_arrays.append([v2(xs[2 + E_LEN * i] + 7) for i in range(mlevel)])
    for i in range(mlevel - 1):
        lo_, hi_ = xs[2 + E_LEN * i], xs[2 + E_LEN * (i + 1)]
        odd_letters = sum(z % 2 for z in xs[2 + E_LEN * i: 2 + E_LEN * (i + 1)])
        phase_bad += int(odd_letters != R_ODD)
        phase_bad += int(2**E_LEN * G(hi_) != 3**R_ODD * G(lo_))
check(
    "TG's recorded reads 61/31, 92/62/32, 121/91/61/31 reproduced from the 2-adic root",
    tg_arrays == [[61, 31], [92, 62, 32], [121, 91, 61, 31]],
    f"computed {tg_arrays}",
)
# the same ladder, representative taken two bits deeper
for mlevel in (2, 3, 4):
    x0 = ladder_start(mlevel, precision_shift=0)
    xs = [x0]
    for _ in range(E_LEN * mlevel):
        xs.append(T(xs[-1]))
    tg_deep.append([v2(G(xs[2 + E_LEN * i])) for i in range(mlevel)])
    fs7_deep.append([v2(xs[2 + E_LEN * i] + 7) for i in range(mlevel)])
print(f"       deeper representative: TG reads {tg_deep}")
print(f"       deeper representative: +7 reads {fs7_deep}")
check(
    "the TG countdown still decrements by N=30 per period at the deeper representative",
    all(row[i] - row[i + 1] == E_LEN for row in tg_deep for i in range(len(row) - 1)),
    f"{tg_deep}",
)
check(
    "eq (12) phase-return 2^30 G(T^30 x) = 3^19 G(x), 19 odd letters per period",
    phase_bad == 0,
    f"bad={phase_bad}",
)
print(f"       fixed +7 reads at the same computed cores: {fs7_arrays}")
check(
    "FS's s=7 constant 29 = N-1 holds at the FIRST core of every rung (FS's core_m)",
    all(row[0] == 29 for row in fs7_arrays),
)
# FS's own precision hypothesis: the constant 29 = v2(28b - a) - 2 is pinned at
# a core only where the representative's agreement exceeds it.  At core i of
# rung m the agreement is N(m-i)-1, so FS pins the read iff N(m-i)-1 > 29.
check("FS's constant is v2(28b - a) - 2 = 29 (and 28b - a = -2^31 * 9)",
      v2(28 * B - A) - 2 == 29 and 28 * B - A == -(2**31) * 9)
pred = [[29 if E_LEN * (m - i) - 1 > 29 else None for i in range(m)] for m in (2, 3, 4)]
check(
    "every deviation from 29 sits exactly where FS's precision hypothesis fails",
    all(
        (fs7_arrays[j][i] == 29) if pred[j][i] == 29 else True
        for j in range(3)
        for i in range(len(pred[j]))
    )
    and all(
        fs7_arrays[j][i] == 29 or pred[j][i] is None
        for j in range(3)
        for i in range(len(pred[j]))
    ),
    f"reads {fs7_arrays} vs FS-pinned pattern {pred}",
)
check(
    "at the deeper representative the +7 read is the constant 29 at EVERY core",
    all(r == 29 for row in fs7_deep for r in row),
    f"{fs7_deep}",
)
# eq (9)/(10): the transported centre kills the carry -- Fraction arithmetic
tr_bad = 0
for x in range(LO + 1, LO + 2001, 2):
    d = v2(x + 1)
    m = (x + 1) >> d
    e0 = 3**d * m - 1
    g = v2(e0)
    xp = e0 >> g
    a_fwd = Fraction(3**d * A + 4 * B * (2**d - 3**d), 2 ** (d + g))
    tr_bad += int(2 ** (d + g) * (4 * B * xp + a_fwd) != 3**d * G(x))
check("eq (9)/(10) phase transport kills the carry exactly (Fraction)", tr_bad == 0, f"bad={tr_bad}")

# ===========================================================================
print("\n== A2: the H1 consequence, stated as a conditional ==")
# H1 at V=1 gives a K past which every pd time has depth >= 2.  The content
# checked here is the algebra that turns depth>=2 into read 3, over a band of
# mantissas far outside the probe's range.
h1_bad = 0
for d in range(2, 60):
    for m in (1, 3, 5, 7, 9, 2**40 + 1, 2**61 - 1, 10**12 + 1):
        h1_bad += int(v2(G(2**d * m - 1)) != 3)
check(
    "depth>=2 anchors read exactly 3 for d up to 59 and huge mantissas",
    h1_bad == 0,
    f"bad={h1_bad}",
)
check(
    "and the read at depth 1 can be arbitrarily deep (so the collapse is a d>=2 fact)",
    max(v2(G(2 * m - 1)) for m in range(1, 200_001, 2)) > 10,
    f"max depth-1 read below m=200000: {max(v2(G(2*m-1)) for m in range(1,200_001,2))}",
)

# ===========================================================================
print("\n== A3: affine covariance, exactly ==")
aff_bad = 0
for c in (-1, 3, 5, B, 2**E_LEN - 3**R_ODD):
    for seed in (1, 7, 27, 703, 10**6 + 3):
        x1, xc = seed, c * seed
        for _ in range(60):
            aff_bad += int(xc != c * x1)
            aff_bad += int(v2(G(xc, a=c * A)) != v2(G(x1)))
            x1, xc = T(x1), T(xc, c)
check(
    "T_c(cx) = c T_1(x) and v2(G_{ca,b}(cx)) = v2(G_{a,b}(x)) for odd c incl. c* = 2^30-3^19",
    aff_bad == 0,
    f"bad={aff_bad}",
)
# what does NOT scale: the archimedean side of the pinch
arch = [3 * (G(101, a=c * A, b=B)).bit_length() for c in (1, 3, 5)]
check(
    "the archimedean side of the pinch is NOT covariant (shifts by 3 log2 c)",
    len(set(arch)) == 3,
    f"3*bitlen(G) at c=1,3,5: {arch}",
)

print("\n== tally ==")
print(f"failures: {len(FAILS)}" + (f" -> {FAILS}" if FAILS else ""))
print("VERDICT:", "ALL INDEPENDENT CHECKS PASS" if not FAILS else "FAILURES PRESENT")
