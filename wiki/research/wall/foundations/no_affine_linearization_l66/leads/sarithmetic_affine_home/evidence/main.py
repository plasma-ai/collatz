"""The S-arithmetic affine home of the +1: exact checks.

Thesis under test (the "horocyclic / Archimedean seat" picture, made exact).  Every Collatz word w = (e_0..e_{k-1}) composes to the affine map

    x |-> a x + b,     a = 3^k / 2^E,   b = rho(w) / 2^E,   E = sum e_i,

an element of Aff(Z[1/6]) = Z[1/6] semidirect {+-2^i 3^j}.  Embed it diagonally
in Aff(R) x Aff(Q_2) x Aff(Q_3).  The archimedean factor Aff(R)^+ IS the
hyperbolic plane H^2 (the ax+b group with its left-invariant metric); Aff(Q_p)
acts on the (p+1)-regular tree T_p with Busemann displacement -v_p(a) log p.

  H1 (horocyclic condition = product formula).  The height triple
     h(w) = (log|a|, -v_2(a) log 2, -v_3(a) log 3) sums to 0 for every word and
     both signs.  So Aff(Z[1/6]) preserves the horocyclic product of
     H^2 x T_2 x T_3 -- the proposed "horocyclic balance" is the product formula.

  H2 (the heights are exactly the b-blind coefficient layer).  h(w) depends on
     the word only through (k, E).  It is IDENTICAL for 3n+1 and 3n-1.  This is
     L48's blindness theorem in geometric coordinates: no invariant built from
     Busemann/height data alone can see the sign.

  H3 (the Archimedean seat is the boundary fixed point).  For a != 1 the
     composed map is a hyperbolic isometry of H^2 with axis from infinity to
     x*(w) = rho/(2^E - 3^k) in the boundary R -- exactly the periodic core of
     L261 Theorem B.  The sign of x* is an ORDER datum on the archimedean
     boundary, invisible to both trees.  Under the twin transport the core
     flips sign, so the sign datum separates the twins on every word.

  H4 (separation on the known cycles).  Compute the four known signed cycles'
     boundary fixed points and check the sign law and the twin flip.

Deterministic, standard library, exact integer/rational arithmetic; the only
floats are the displayed heights.  Exit 0 = every stated check ran and printed.
"""

from fractions import Fraction
import math

FAIL = []


def verdict(tag, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {tag}" + (f" :: {detail}" if detail else ""),
          flush=True)
    if not ok:
        FAIL.append(tag)


def compose(word, sign):
    """(3x+sign)/2^e steps: returns (a, b) with x -> a x + b, exactly."""
    a, b = Fraction(1), Fraction(0)
    for e in word:
        a = 3 * a / 2 ** e
        b = (3 * b + sign) / 2 ** e
    return a, b


def rho_of(word, sign):
    """rho(w) = sum_i 3^{k-1-i} 2^{E_i}, times the sign (the affine numerator)."""
    k, E, tot = len(word), 0, 0
    for i, e in enumerate(word):
        tot += 3 ** (k - 1 - i) * 2 ** E
        E += e
    return sign * tot, E, k


def v_p(fr, p):
    """p-adic valuation of a nonzero rational."""
    n, d, v = fr.numerator, fr.denominator, 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def words(maxlen, letters=(1, 2, 3)):
    cur = [()]
    for _ in range(maxlen):
        nxt = []
        for w in cur:
            for e in letters:
                nxt.append(w + (e,))
        yield from nxt
        cur = nxt


ALL = list(words(8))
print(f"    word family: all letters in 1..3 up to length 8 ({len(ALL)} words)",
      flush=True)

# ------------------------------------------------------- H1 product formula
h1_ok, worst = True, 0.0
for w in ALL:
    for sign in (1, -1):
        a, b = compose(w, sign)
        heights = (math.log(abs(a)), -v_p(a, 2) * math.log(2),
                   -v_p(a, 3) * math.log(3))
        worst = max(worst, abs(sum(heights)))
        # exact form: log|a| = k log3 - E log2, v_2(a) = -E, v_3(a) = k
        rho, E, k = rho_of(w, sign)
        if not (v_p(a, 2) == -E and v_p(a, 3) == k and a == Fraction(3 ** k, 2 ** E)):
            h1_ok = False
verdict("H1 the three Busemann heights sum to zero for every word and both "
        "signs (the horocyclic condition IS the product formula)",
        h1_ok and worst < 1e-9, f"max |sum of heights| = {worst:.2e}")

# ------------------------------------- H2 heights are the b-blind coefficient layer
h2_ok = True
for w in ALL:
    ap, bp = compose(w, 1)
    am, bm = compose(w, -1)
    if ap != am:
        h2_ok = False                      # multiplicative part must be twin-equal
    if bp != -bm or (bp == 0 and w):
        h2_ok = False                      # translation part must flip sign
verdict("H2 the multiplicative/height data is IDENTICAL on 3n+1 and 3n-1, "
        "while the translation coordinate flips sign (L48 blindness in "
        "geometric coordinates)", h2_ok,
        "heights depend on the word only through (k, E)")

# ------------------------------------------------- H3 the boundary fixed point
h3_ok, seat_rows = True, []
for w in ALL[:2000]:
    rho, E, k = rho_of(w, 1)
    if 2 ** E == 3 ** k:
        continue
    a, b = compose(w, 1)
    core = b / (1 - a)                                   # boundary fixed point
    if core != Fraction(rho, 2 ** E - 3 ** k):
        h3_ok = False
    # L261 Theorem B(i): supercritical (3^k > 2^E) cores are negative,
    # subcritical cores are >= 0
    if (3 ** k > 2 ** E) != (core < 0):
        h3_ok = False
    # twin transport: the 3n-1 core is the negative of the 3n+1 core
    am, bm = compose(w, -1)
    if bm / (1 - am) != -core:
        h3_ok = False
verdict("H3 the H^2 boundary fixed point equals rho/(2^E-3^k) = L261's "
        "periodic core; its SIGN is the supercriticality side; the twin "
        "transport flips it", h3_ok,
        "the Archimedean seat is the axis endpoint, an order datum")

# ------------------------------------------------- H4 the four known cycles
def cycle_word(start, sign):
    """exponent word of one period of the (3x+sign)/2^e odd-to-odd cycle."""
    w, x = [], start
    while True:
        y = 3 * x + sign
        e = 0
        while y % 2 == 0:
            y //= 2
            e += 1
        w.append(e)
        x = y
        if x == start:
            return tuple(w)


rows = []
for start, sign, name in ((1, 1, "3n+1 trivial (1)"),
                          (-1, 1, "3n+1 negative (-1)"),
                          (-5, 1, "3n+1 negative (-5)"),
                          (-17, 1, "3n+1 negative (-17)"),
                          (1, -1, "3n-1 trivial (1)"),
                          (5, -1, "3n-1 positive (5)"),
                          (17, -1, "3n-1 positive (17)")):
    w = cycle_word(start, sign)
    a, b = compose(w, sign)
    core = b / (1 - a)
    k, E = len(w), sum(w)
    rows.append((name, w, k, E, "super" if 3 ** k > 2 ** E else "sub", core))
    print(f"    {name:22s} word={w} (k={k},E={E}) "
          f"{'supercritical' if 3**k > 2**E else 'subcritical  '} "
          f"axis endpoint = {core}", flush=True)
h4_ok = all(r[5] == Fraction(r[0].split('(')[1].rstrip(')')) for r in rows)
verdict("H4 every known signed cycle's axis endpoint is exactly its cycle "
        "value, and the twin pairs (-5 vs 5, -17 vs 17, -1 vs 1) are "
        "reflections through 0 on the boundary", h4_ok, str([str(r[5]) for r in rows]))

# height data of the twin pairs: identical (the blindness, on the cycles)
pairs = [((-5, 1), (5, -1)), ((-17, 1), (17, -1)), ((-1, 1), (1, -1))]
p_ok = True
for (s1, g1), (s2, g2) in pairs:
    w1, w2 = cycle_word(s1, g1), cycle_word(s2, g2)
    if w1 != w2:
        p_ok = False
    print(f"    twin pair {s1:>4} ({'+1' if g1>0 else '-1'}) vs {s2:>4} "
          f"({'+1' if g2>0 else '-1'}): words {'EQUAL' if w1 == w2 else 'differ'}"
          f"  heights {'EQUAL' if w1 == w2 else 'differ'}", flush=True)
verdict("H5 twin cycles carry the SAME exponent word (hence identical height "
        "data on all three factors) and differ only in the boundary "
        "coordinate", p_ok)

print()
print("READING: the multiplicative geometry (both trees and the H^2 height) is "
      "exactly the coefficient layer L48 proves blind; the entire +1 content is "
      "the horocycle position / boundary fixed point.  Any instrument in this "
      "picture must read the boundary coordinate to pass the twin test.")
print()
print("SUMMARY:", "ALL CHECKS PASS" if not FAIL else f"FAILURES: {FAIL}")
