import sys
from fractions import Fraction

# Is K_C's clause at a cell THE SAME OBJECT as the corner door's closure
# demand?  The weld is definitional: x_w = c_w/Delta is the fixed point of
# the p-step shortcut composition, so "Delta | c_w with seed c_w/Delta"
# (the G0 deposit-dictionary row) and "Delta | c_w over nontrivial
# subcritical words" (K_C, anchor card section 2 = integrality card's K_0)
# quantify one predicate.  This driver verifies the weld exactly on the
# anchor card's own census range (all subcritical words p <= 12), the
# divisor census (exactly the 12 trivial rotations fire, realizers {1,2}),
# and the twin sign control at c = -1 realizing {5, 7, 10}.
# Map convention: shortcut T(x) = (3x+1)/2 for odd x, x/2 for even; the
# parity word records the parity BEFORE each step (L260 conventions).
# Every comparison is exact integer/rational arithmetic; no floats.
# Expected runtime: under five seconds.

P_CAP = 12
EXPECTED_WORDS = 6411     # anchor card section 10's census count
EXPECTED_DIVISORS = 12    # the trivial rotations through p <= 12


def T(x, sign=1):
    return (3 * x + sign) // 2 if x % 2 else x // 2


def carry(w):
    """c_w per the anchor card's eq (4): sum over one-positions i of
    3^{#{t: i<t<p, w_t=1}} 2^i."""
    p = len(w)
    return sum(3 ** sum(w[i + 1:]) * 2 ** i for i in range(p) if w[i])


def compose(w, sign=1):
    """Compose the p shortcut steps (first letter applied first) as an
    affine map x -> a x + b over Q; odd letters use (3x + sign)/2."""
    a, b = Fraction(1), Fraction(0)
    for wi in w:
        if wi:
            a, b = a * Fraction(3, 2), (3 * b + sign) * Fraction(1, 2)
        else:
            a, b = a / 2, b / 2
    return a, b


def trivial(w):
    """Rotations of positive powers of (1,0) are exactly the alternating
    words (p even, two per length)."""
    p = len(w)
    return all(w[i] != w[(i + 1) % p] for i in range(p))


def words(p):
    for m in range(1, 2 ** p):
        yield tuple((m >> i) & 1 for i in range(p))


print("== WELD: composed shortcut map == deposit dictionary on every "
      "subcritical word, p <= %d ==" % P_CAP)
total = 0
firing = []
bad_carry = bad_fix = 0
for p in range(1, P_CAP + 1):
    for w in words(p):
        k = sum(w)
        delta = 2 ** p - 3 ** k
        if delta <= 0:
            continue
        total += 1
        a, b = compose(w)
        c = carry(w)
        # the composite IS A_w(x) = (3^k x + c_w)/2^p
        if a != Fraction(3 ** k, 2 ** p) or b != Fraction(c, 2 ** p):
            bad_carry += 1
        # its unique fixed point IS the deposit-dictionary seed c_w/Delta
        x = Fraction(c, delta)
        if a * x + b != x:
            bad_fix += 1
        if c % delta == 0:
            firing.append((p, k, w, c // delta))
print(f"  subcritical words checked: {total} (expected {EXPECTED_WORDS})")
print(f"  carry mismatches: {bad_carry}   fixed-point failures: {bad_fix}")

print("\n== DIVISOR CENSUS: Delta | c_w fires on exactly the trivial "
      "rotations, realizers {1, 2} ==")
bad_census = 0
if total != EXPECTED_WORDS:
    bad_census += 1
if len(firing) != EXPECTED_DIVISORS:
    bad_census += 1
realizers = set()
for p, k, w, x in firing:
    if not trivial(w):
        bad_census += 1
    realizers.add(x)
    # the seed closes: T^p returns to it along exactly the word w
    y, word_seen = x, []
    for _ in range(p):
        word_seen.append(y % 2)
        y = T(y)
    if y != x or tuple(word_seen) != w:
        bad_census += 1
# and conversely every trivial subcritical word fires
n_trivial = sum(1 for p in range(2, P_CAP + 1, 2) for w in words(p)
                if trivial(w) and 2 ** p > 3 ** sum(w))
if n_trivial != len(firing):
    bad_census += 1
print(f"  firing words: {len(firing)} (expected {EXPECTED_DIVISORS}), "
      f"all trivial, realizer set {sorted(realizers)}")
if realizers != {1, 2}:
    bad_census += 1

print("\n== TWIN SIGN CONTROL: deposit sign c = -1 realizes {5, 7, 10} ==")
bad_twin = 0
twin = set()
for r in range(3):
    w = tuple(((1, 1, 0) * 2)[r:r + 3])
    a, b = compose(w, sign=-1)
    x = b / (1 - a)                       # fixed point of the twin composite
    if x.denominator != 1:
        bad_twin += 1
        continue
    x = x.numerator
    twin.add(x)
    y = x
    for _ in range(3):
        y = T(y, sign=-1)
    if y != x:
        bad_twin += 1
print(f"  twin fixed points of the rotations of (1,1,0): {sorted(twin)}")
if twin != {5, 7, 10}:
    bad_twin += 1

print(f"\nFAIL-CLOSED GATE: carry={bad_carry} fixed_point={bad_fix} "
      f"census={bad_census} twin={bad_twin}")
if bad_carry or bad_fix or bad_census or bad_twin:
    print("KC CORNER WINDOW WELD CHECKS FAIL")
    sys.exit(1)
print("KC CORNER WINDOW WELD CHECKS PASS")
