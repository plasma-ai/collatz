"""L201 verify leg A — structurally disjoint reproduction + attack.

Verifier-authored, written blind from the frozen claim statement at
commit c4f63274ec2969223b6bda01b5f6321a74d6e370. Exact-arithmetic
discipline: every certified comparison is between Python integers or
`fractions.Fraction`s; no float ever feeds a verdict.

DISJOINTNESS from the author's route (evidence/main.py at the pin):
the author certifies grid cells through the closed-form correction
y_C = c_K/(3^K x_0) (endpoint identity assumed), the paper bound
log2(1+y) < 2y (Lemma E1), and a symbolic Q[L3] enclosure ladder.
This leg never uses any of those primitives: window endpoints come
from DIRECT SIMULATION of T, the correction y is recomputed from the
simulated endpoint as y = (2^K x_K - 3^K x_0)/(3^K x_0) (so a wrong
endpoint identity would surface as a mismatch, not be assumed), nu2
is a divmod loop (not the author's bit-trick), and the decisive
schedule comparison log2(G/H) vs delta is certified by an interval
log2 built on squaring with directed rounding — integer-only digit
extraction with rigorous one-sided invariants, self-tested at run
time against the integer power facts 2^84 < 3^53 < 2^85. A bug in
the author's algebraic route cannot reproduce here.

Checks (each names the input that would make it fail):
  A1  Anchor family structure from direct simulation: parity word
      1^K, D_{x+1} = -K, all bystander reads 0, endpoint residues
      mod 2^m equal, response strictly climbing (2^K x_K > 3^K x_0).
      FAILS IF: any member of the claimed family deviates at any
      grid (K, m), depth t in {K+m+6, 40, 90, 186}, w in {0, 1,
      2^61}.
  A2  Endpoint identity tested from the simulated side:
      2^K x_K - 3^K x_0 == 3^K - 2^K exactly.
      FAILS IF: the identity is wrong at any tested member.
  A3  Fence reality (attack exhibit, expected to break BELOW the
      fence): at t < K + 2 the bystander reads deviate — exhibits
      that the t >= K + m + 6 hypothesis is load-bearing, i.e. this
      leg can distinguish family members from near-members.
      FAILS IF: no shallow near-member deviates (which would mean
      this harness could not detect a broken read vector at all —
      the leg's own failing-input control).
  A4  The 100-cell threshold grid, recomputed independently: for
      every (K, c, p), the minimal depth t_wit with
      delta(x_0) >= 2*y(x_0) at the canonical member x_0 = 2^t - 1
      (y from simulation); bookkeeping must reproduce the claim
      (max t_wit = 33, attained at c = 1/100, p = 5); then the
      SEMANTIC violation log2(G/H) < delta(x_0) is certified by
      interval log2 at t_wit, densely at every t in
      [t_wit, t_wit + 80], and at a member exceeding 2^180
      (w = 2^61) — dense persistence is stronger than the author's
      two spot checks.
      FAILS IF: any cell has no witness by depth 4000, any minimal
      witness exceeds 33, the argmax cell differs, any depth in the
      dense band reverses, or any interval-log certification is
      ambiguous at the precision cap (fail-loud, never assumed).
  A5  Theorem (ii) sandwich without E1/E2: at every tested member,
      delta_C = y/(1+y) < log2(1+y) < 3*y/(1+y), both sides by
      interval log2 (lower digit-track for the left, upper for the
      right).
      FAILS IF: the exhibit schedule ever touches or crosses the
      actual correction, or the 3|alpha| re-cross fails.

Rerun: python3 leg_a_disjoint.py        (~0.2 s, exit 0 = green)
"""

import sys

from fractions import Fraction

PIN = "c4f63274ec2969223b6bda01b5f6321a74d6e370"

# ---------------------------------------------------------- primitives


def nu2_divmod(n):
    """2-adic valuation by repeated divmod — deliberately not the
    bit-trick the author's harness uses."""
    assert n != 0
    n = abs(n)
    v = 0
    while True:
        q, r = divmod(n, 2)
        if r:
            return v
        n, v = q, v + 1


def T(x):
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def simulate(x0, K):
    """Direct T-orbit window: returns (parity word, endpoint)."""
    xs = [x0]
    for _ in range(K):
        xs.append(T(xs[-1]))
    return tuple(x % 2 for x in xs[:K]), xs[K]


U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))  # u(x) = c*x + a
POT = 1  # index of x + 1


# Interval log2: rigorous one-sided bounds by squaring with directed
# rounding. Invariants (i digits emitted, e the digit integer):
#   lower track: zl <= z^(2^i) / 2^e and zl >= 1  =>  log2 z >= e/2^i
#   upper track: zh >= z^(2^i) / 2^e and zh < 2   =>  log2 z < (e+1)/2^i
# Truncation down/up to P fractional bits after every squaring keeps
# each invariant; both bounds are rigorous at ANY precision — digits
# only sharpen them.

def _int_part(N, D):
    k = N.bit_length() - D.bit_length()
    if k >= 0 and (D << k) > N:
        k -= 1
    if k < 0:
        raise ValueError("log2 interval expects N/D >= 1")
    return k


def log2_lower(N, D, digits, P):
    """Fraction lo with lo <= log2(N/D); N >= D >= 1."""
    k = _int_part(N, D)
    # zl as integer zi / 2^P, rounded DOWN
    zi = (N << P) // (D << k)
    e = 0
    for _ in range(digits):
        zi = (zi * zi) >> P            # square, round down
        e <<= 1
        if zi >> P >= 2:
            zi >>= 1
            e += 1
    return k + Fraction(e, 1 << digits)


def log2_upper(N, D, digits, P):
    """Fraction hi with log2(N/D) < hi; N >= D >= 1."""
    k = _int_part(N, D)
    num, den = N << P, D << k
    zi = -((-num) // den)              # ceil: round UP
    e = 0
    for _ in range(digits):
        sq = zi * zi
        zi = -((-sq) >> P) if sq % (1 << P) else sq >> P  # round UP
        e <<= 1
        if zi >> P >= 2:
            zi = -((-zi) >> 1) if zi % 2 else zi >> 1     # round UP
            e += 1
    return k + Fraction(e + 1, 1 << digits)


def cert_log2_lt(N, D, bound):
    """Certify log2(N/D) < bound (Fraction). Fail-loud at cap."""
    for digits in (64, 128, 256, 512):
        P = digits + 64
        if log2_upper(N, D, digits, P) <= bound:
            return True
        if log2_lower(N, D, digits, P) >= bound:
            return False
    raise ArithmeticError(
        f"log2 interval cap exhausted deciding log2({N}/{D}) < {bound}")


def cert_log2_gt(N, D, bound):
    """Certify log2(N/D) > bound (Fraction). Fail-loud at cap."""
    for digits in (64, 128, 256, 512):
        P = digits + 64
        if log2_lower(N, D, digits, P) >= bound:
            # lower >= bound gives log2 >= bound; need strict: sharpen
            if log2_lower(N, D, digits, P) > bound:
                return True
        if log2_upper(N, D, digits, P) <= bound:
            return False
    raise ArithmeticError(
        f"log2 interval cap exhausted deciding log2({N}/{D}) > {bound}")


def selftest():
    """The interval log2 must reproduce the integer power facts the
    claim states: 2^84 < 3^53 < 2^85 and 3^306 < 2^485."""
    ok = cert_log2_gt(3, 1, Fraction(84, 53))
    ok &= cert_log2_lt(3, 1, Fraction(85, 53))
    ok &= cert_log2_lt(3, 1, Fraction(485, 306))
    ok &= cert_log2_gt(3 ** 306, 1, Fraction(484))
    ok &= cert_log2_lt(3 ** 306, 1, Fraction(485))
    # sanity on a tiny correction: log2(1 + 2^-40) in (2^-41, 2^-39)
    N = (1 << 40) + 1
    ok &= cert_log2_gt(N, 1 << 40, Fraction(1, 1 << 41))
    ok &= cert_log2_lt(N, 1 << 40, Fraction(1, 1 << 39))
    # integer-power cross-check without logs at all
    ok &= (1 << 84) < 3 ** 53 < (1 << 85)
    ok &= 3 ** 306 < (1 << 485)
    return ok


# ------------------------------------------------------------- checks

GRID_K = (2, 4, 8, 12)
GRID_C = (Fraction(1), Fraction(1, 2), Fraction(4), Fraction(1, 100),
          Fraction(100))
GRID_P = (0, 1, 2, 3, 5)

FAIL = []


def report(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}" +
          (f"  [{detail}]" if detail else ""))
    if not ok:
        FAIL.append(name)


def member(t, w):
    """Anchor member by arithmetic progression, membership verified
    by remainder test (never by the author's inverse constructor)."""
    x0 = (w + 1) * (1 << t) - 1
    assert x0 % (1 << t) == (1 << t) - 1 and x0 % 2 == 1
    return x0


def reads(x0, xK, m):
    D = []
    for (c, a) in U_PRIMARY:
        D.append(nu2_divmod(c * xK + a) - nu2_divmod(c * x0 + a))
    return tuple(D), (x0 % (1 << m) if m else 0,
                      xK % (1 << m) if m else 0)


def a1_a2_structure():
    ok, tested = True, 0
    detail = ""
    for K in GRID_K:
        for m in (0, 2, 4):
            for t in (K + m + 6, 40, 90, 186):
                for w in (0, 1, 1 << 61):
                    x0 = member(t, w)
                    word, xK = simulate(x0, K)
                    D, (h0, h1) = reads(x0, xK, m)
                    ok &= word == (1,) * K
                    ok &= D[POT] == -K
                    ok &= all(D[i] == 0 for i in range(5) if i != POT)
                    ok &= h0 == h1
                    G, H = (1 << K) * xK, (3 ** K) * x0
                    ok &= G > H                       # strict climb
                    ok &= G - H == 3 ** K - (1 << K)  # A2 identity
                    if not ok and not detail:
                        detail = f"first failure at K={K} m={m} t={t} w={w}"
                    tested += 1
    report(f"A1+A2 anchor structure + endpoint identity from direct "
           f"simulation [{tested} members]", ok, detail)


def a3_fence_control():
    """Below-fence near-members must deviate somewhere — the leg's
    own failing-input control."""
    deviated = False
    for K in (4, 8):
        for t in (K, K + 1):
            x0 = member(t, 0)
            word, xK = simulate(x0, K)
            D, _ = reads(x0, xK, 2)
            full = word == (1,) * K and D[POT] == -K and \
                all(D[i] == 0 for i in range(5) if i != POT)
            if not full:
                deviated = True
    report("A3 fence control: shallow near-members deviate (harness "
           "can see a broken read vector)", deviated)


def a4_grid():
    ok = True
    wit_max, wit_argmax = -1, None
    cells = 0
    detail = ""
    for K in GRID_K:
        for c in GRID_C:
            for p in GRID_P:
                # minimal witness by the author's certificate
                # condition delta >= 2y, with y from SIMULATION
                wit = None
                for t in range(K + 6, 4000):
                    x0 = member(t, 0)
                    _, xK = simulate(x0, K)
                    G, H = (1 << K) * xK, (3 ** K) * x0
                    y = Fraction(G - H, H)
                    delta = c / Fraction(x0.bit_length() - 1) ** p
                    if delta >= 2 * y:
                        wit = t
                        break
                if wit is None:
                    ok = False
                    detail = f"no witness K={K} c={c} p={p}"
                    break
                if wit > wit_max:
                    wit_max, wit_argmax = wit, (str(c), p)
                # semantic violation, certified by interval log2,
                # densely on [wit, wit + 80] and at a >2^180 member
                for t in list(range(wit, wit + 81)) + [max(wit, 186)]:
                    w = (1 << 61) if t == max(wit, 186) else 0
                    x0 = member(t, w)
                    _, xK = simulate(x0, K)
                    G, H = (1 << K) * xK, (3 ** K) * x0
                    delta = c / Fraction(x0.bit_length() - 1) ** p
                    if not cert_log2_lt(G, H, delta):
                        ok = False
                        detail = f"reversal K={K} c={c} p={p} t={t}"
                        break
                    if w and not x0 > (1 << 180):
                        ok = False
                        detail = "big member too small"
                cells += 1
    ok &= wit_max <= 33 and wit_argmax == ("1/100", 5)
    report(f"A4 threshold grid recomputed [{cells} cells; minimal "
           f"witnesses max {wit_max} at {wit_argmax}; dense "
           f"persistence over 81 depths per cell + >2^180 member]",
           ok, detail)


def a5_survival_sandwich():
    ok, tested = True, 0
    detail = ""
    for K in GRID_K:
        for t in (K + 6, 40, 90, 186):
            for w in (0, 1, 1 << 20, 1 << 61):
                x0 = member(t, w)
                _, xK = simulate(x0, K)
                G, H = (1 << K) * xK, (3 ** K) * x0
                y = Fraction(G - H, H)
                dC = y / (1 + y)
                ok &= cert_log2_gt(G, H, dC)        # delta_C < eps
                ok &= cert_log2_lt(G, H, 3 * dC)    # 3|a| re-cross
                if not ok and not detail:
                    detail = f"K={K} t={t} w={w}"
                tested += 1
    report(f"A5 survival sandwich delta_C < eps_C < 3*delta_C by "
           f"interval log2, no E1/E2 [{tested} members]", ok, detail)


def main():
    print(f"L201 leg A (disjoint reproduction) — pin {PIN}")
    report("A0 interval-log2 selftest vs integer power facts",
           selftest())
    a1_a2_structure()
    a3_fence_control()
    a4_grid()
    a5_survival_sandwich()
    if FAIL:
        print(f"RESULT: {len(FAIL)} FAILING CHECK(S): {FAIL}")
        return 1
    print("RESULT: all checks pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
