"""Independent attack leg for L301 (horizon non-closure).

Verifier-owned; exact integer/Fraction arithmetic only on verdict
paths. Structural independence from the author's evidence: (a) the
depth-budget bijection (the part-(iii) kernel, L199's law) is verified
by BACKWARD CONSTRUCTIVE SOLVE — for every (word, endpoint-class) pair
the start class mod 2^{k+d} is solved via the affine word composition
and a modular inverse, then forward-checked on a lifted representative
— where the author's evidence counts distinct pairs by forward
enumeration; (b) the alpha = 0 forcing of part (ii) is exercised as a
FALSIFIER: for sample MARFs off the forced cone the leg hunts an
explicit violating window and certifies the violation, transcendental
parts by directed-rounding powering (exactlog2), never the author's
enclosure ladder; (c) LTE closed forms are checked against direct
big-int valuations plus the multiplicative recursion, not re-derived
by the author's formulas.

Sign-bearing contact (seed requirement): B1 contacts the +1 map
through the exact family endpoints (2*3^(t-1) - 1, 4, 2*3^g - 1) and
their LTE/read data (D_{x-1} = nu2(3^(t-1) - 1) etc.), all computed
from forward T-orbits of raw integers.

Named failing inputs, demonstrable via --sabotage:
  lte      B1 fails with the LTE parity flipped (nu2(3^j - 1) claimed
           2 + nu2(j) for j ODD).
  endpoint B1 fails with the anchor endpoint perturbed to
           2*3^(t-1) + 1.
  budget   B4 fails when the bijection is asserted one bit short, at
           modulus 2^{k+d-1} — the failure is the depth-budget law's
           own content (b >= k + d is necessary).
  forcing  B2 fails when the anchor family is asserted to refute the
           exhibited cone point (0, 1, 0, -1, -1) — it does not; its
           anchor responses stay <= -2.

Rerun: python l301_families_leg.py            (full, ~seconds)
       python l301_families_leg.py --sabotage lte|endpoint|budget|forcing
"""

import argparse
import sys

from fractions import Fraction

from exactlog2 import cert_log2_gt, cert_log2_lt

CHECKS = []


def check(name, ok):
    CHECKS.append((name, ok))
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    return ok


def nu2(n):
    assert n != 0
    v = 0
    n = abs(n)
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def T(x):
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def hop_window(x0):
    """Forward-iterate the horizon window; return (word, endpoint)."""
    k0 = x0.bit_length() - 1
    xs = [x0]
    for _ in range(k0):
        xs.append(T(xs[-1]))
    return tuple(x % 2 for x in xs[:-1]), xs[-1]


U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))


def reads(x):
    return tuple(nu2(c * x + a) for (c, a) in U_PRIMARY)


def lte_minus(j):
    return 1 if j % 2 == 1 else 2 + nu2(j)


def lte_plus(j):
    return 2 if j % 2 == 1 else 1


def b1_families(sabotage=None):
    ok = True
    # LTE closed forms vs direct big-int valuation + recursion
    for j in range(1, 401):
        got_m, got_p = nu2(3 ** j - 1), nu2(3 ** j + 1)
        want_m = lte_minus(j)
        if sabotage == "lte":
            want_m = 2 + nu2(j) if j % 2 == 1 else want_m
        ok &= got_m == want_m and got_p == lte_plus(j)
        if j % 2 == 0:
            ok &= got_m == nu2(3 ** (j // 2) - 1) + nu2(3 ** (j // 2) + 1)
    # ANCHOR x0 = 2^t - 1, incl. both ladders and t == 3 mod 4
    anchor_ts = sorted({7, 11, 15, 19, 43, 103, 199} |
                       {1 + 2 ** s for s in range(2, 9)} |
                       {2 ** s for s in range(3, 9)})
    ap_vec = None
    for t in anchor_ts:
        x0 = (1 << t) - 1
        word, e = hop_window(x0)
        want_e = 2 * 3 ** (t - 1) - 1
        if sabotage == "endpoint":
            want_e = 2 * 3 ** (t - 1) + 1
        ok &= word == (1,) * (t - 1)
        ok &= e == want_e
        ok &= nu2(e + 1) == 1
        r0, r1 = reads(x0), reads(e)
        D = tuple(b - a for a, b in zip(r0, r1))
        ok &= D[1] == 1 - t
        ok &= D[2] == lte_minus(t - 1)     # D_{x-1} = nu2(3^(t-1) - 1)
        ok &= D[3] == lte_plus(t - 1)      # D_{x+3} = nu2(3^(t-1) + 1)
        ok &= D[4] == lte_minus(t)         # D_{3x+1} = nu2(3^t - 1)
        if t % 4 == 3:
            # the LTE reads are the constants (3, 1, 1) on t == 3 mod 4;
            # D_{x+1} = 1 - t stays affine (direction -4 per t-step 4)
            ap_vec = ap_vec or D[2:]
            ok &= D[2:] == ap_vec == (3, 1, 1)
    # ladders: non-affine reads 2 + s
    for s in range(2, 9):
        x0 = (1 << (1 + 2 ** s)) - 1
        _, e = hop_window(x0)
        ok &= nu2(e - 1) - nu2(x0 - 1) == 2 + s
        x0 = (1 << (2 ** s)) - 1
        _, e = hop_window(x0)
        ok &= nu2(3 * e + 1) - nu2(3 * x0 + 1) == 2 + s
    # JUMP_X1 x0 = 2(2^t - 1): word 0 1^(t-1), same endpoint, D const
    jvec = None
    for t in (7, 11, 15, 19, 43, 103, 199):
        x0 = 2 * ((1 << t) - 1)
        word, e = hop_window(x0)
        ok &= word == (0,) + (1,) * (t - 1)
        ok &= e == 2 * 3 ** (t - 1) - 1
        D = tuple(b - a for a, b in zip(reads(x0), reads(e)))
        ok &= D[1] == 1                    # absorbed jump direction
        if t % 4 == 3:
            jvec = jvec or D
            ok &= D == jvec                # every read constant on AP
    # JUMP_X x0 = 2z, 3z = 2^(t+1) - 1, t odd: rides to 4
    for t in (5, 9, 13, 41, 101):
        z, rem = divmod((1 << (t + 1)) - 1, 3)
        ok &= rem == 0
        x0 = 2 * z
        word, e = hop_window(x0)
        ok &= e == 4 and len(word) == t
        D = tuple(b - a for a, b in zip(reads(x0), reads(e)))
        ok &= D == (1, 0, 0, 0, 0)
    # DESC x0 = 2^t rides to 1 (x - 1 hits 0: outside read domain)
    for t in (8, 40):
        _, e = hop_window(1 << t)
        ok &= e == 1
    # DESC_CLIMB x0 = 2^t (2^(g+1) - 1): word 0^t 1^g, endpoint
    # 2*3^g - 1, D_x = -t
    for t in (6, 11, 40):
        for g in (3, 11, 16):
            x0 = (1 << t) * ((1 << (g + 1)) - 1)
            word, e = hop_window(x0)
            ok &= word == (0,) * t + (1,) * g
            ok &= e == 2 * 3 ** g - 1
            D = tuple(b - a for a, b in zip(reads(x0), reads(e)))
            ok &= D[0] == -t
    return check("B1 family structure by forward T-orbit: anchor/jumps/"
                 "desc_climb words, exact endpoints, depth-1, LTE reads "
                 "(direct valuation + recursion), ladder reads 2 + s, "
                 "AP-constant vectors", ok)


# ---- B2: the forcing falsifier ---------------------------------------

def cert_alpha_log_gt(alpha, e, x0, bound):
    """Certify alpha * log2(e / x0) > bound (alpha, bound Fractions)."""
    if alpha == 0:
        return 0 > bound
    q = bound / alpha  # compare log2(e/x0) vs q, direction by sign
    num, den = e, x0
    if alpha > 0:
        # need log2(e/x0) > q
        if num > den and q <= 0:
            return True
        if num > den:
            return cert_log2_gt(num, den, q.numerator, q.denominator)
        if num == den:
            return q < 0
        # ratio < 1: log2 = -log2(x0/e); need -log2(x0/e) > q, i.e.
        # log2(x0/e) < -q; requires q < 0
        return q < 0 and cert_log2_lt(den, num, (-q).numerator,
                                      (-q).denominator)
    # alpha < 0: need log2(e/x0) < q
    if num < den and q >= 0:
        return True
    if num < den:
        return cert_log2_gt(den, num, (-q).numerator, (-q).denominator)
    if num == den:
        return q > 0
    return q > 0 and cert_log2_lt(num, den, q.numerator, q.denominator)


def response_violates(marf, x0, delta):
    """Certify R(hop(x0)) - R(x0) > -delta for the given MARF."""
    alpha, betas, gamma, m = marf
    word, e = hop_window(x0)
    S = sum(Fraction(b) * (nu2(c * e + a) - nu2(c * x0 + a))
            for b, (c, a) in zip(betas, U_PRIMARY))
    S += gamma[e % (1 << m)] - gamma[x0 % (1 << m)]
    # violation: alpha*log2(e/x0) + S > -delta
    return cert_alpha_log_gt(Fraction(alpha), e, x0,
                             -Fraction(delta) - S)


def anchor_start(t):
    return (1 << t) - 1


def b2_forcing(sabotage=None):
    """Every sample MARF off the forced cone dies on the named family,
    with an explicit certified violating window."""
    Z4 = [Fraction(0)] * 16
    G4 = [Fraction(i % 5, 7) for i in range(16)]  # nontrivial table
    delta = Fraction(1, 1000)
    samples = [
        # (marf, family generator, label)
        ((Fraction(1), (0, 0, 0, 0, 0), Z4, 4),
         lambda i: 2 * ((1 << (7 + 4 * i)) - 1), "alpha=+1 via JUMP_X1"),
        ((Fraction(1, 7), (0, Fraction(-2), 0, 0, 0), G4, 4),
         lambda i: 2 * ((1 << (7 + 4 * i)) - 1),
         "alpha=+1/7, B1=-2 via JUMP_X1"),
        ((Fraction(-1), (Fraction(1), 0, 0, 0, 0), Z4, 4),
         lambda i: 2 * divmod((1 << (6 + 2 * i)) - 1, 3)[0],
         "alpha=-1 via JUMP_X"),
        ((Fraction(-1, 3), (0, 0, Fraction(-1), 0, 0), G4, 4),
         lambda i: 2 * divmod((1 << (6 + 2 * i)) - 1, 3)[0],
         "alpha=-1/3, beta_{x-1}=-1 via JUMP_X"),
        ((Fraction(0), (0, Fraction(-1, 3), 0, 0, 0), Z4, 4),
         lambda i: anchor_start(7 + 4 * i), "alpha=0, B1<0 via ANCHOR"),
        ((Fraction(0), (Fraction(-2), 0, 0, 0, 0), G4, 4),
         lambda i: (1 << (6 + i)) * ((1 << 12) - 1),
         "alpha=0, B0<0 via DESC_CLIMB"),
        ((Fraction(0), (0, 0, Fraction(1, 2), 0, 0), Z4, 4),
         lambda i: anchor_start(1 + 2 ** (2 + i)),
         "alpha=0, B1=0, beta_{x-1}>0 via ladder t=1+2^s"),
        ((Fraction(0), (0, 0, 0, 0, Fraction(1)), G4, 4),
         lambda i: anchor_start(2 ** (3 + i)),
         "alpha=0, B1=0, beta_{3x+1}>0 via ladder t=2^s"),
    ]
    ok = True
    for marf, gen, _label in samples:
        found = None
        for i in range(12):
            x0 = gen(i)
            # t odd needed for JUMP_X integrality: gen guarantees form
            if response_violates(marf, x0, delta):
                found = x0.bit_length()
                break
        ok &= found is not None
    if sabotage == "forcing":
        # assert the anchor family refutes the exhibited cone point —
        # it does not (responses stay <= -2), so this must FAIL
        cone = (Fraction(0), (0, 0, Fraction(-1), 0, Fraction(-1)),
                Z4, 4)
        found = any(response_violates(cone, anchor_start(7 + 4 * i),
                                      delta) for i in range(12))
        ok &= found
    return check("B2 forcing falsifier: 8 sample MARFs off the forced "
                 "cone (both alpha signs, B1<0, B0<0, conditional "
                 "betas>0) each produce a certified violating window "
                 "on the claimed family (powering certificates)", ok)


def b3_cone():
    """Interior point satisfies every row; conditionality demo."""
    ok = True
    # rows at (alpha, B0, B1, b_{x-1}, b_{3x+1}) = (0, 1, 0, -1, -1)
    alpha, B0, B1, bm1, b31 = (Fraction(0), Fraction(1), Fraction(0),
                               Fraction(-1), Fraction(-1))
    ok &= alpha == 0
    ok &= B1 >= 0 and B0 >= 0
    ok &= (B1 != 0) or (bm1 <= 0 and b31 <= 0)
    # anchor responses at the point stay <= -2 (never a violation)
    point = (alpha, (B0, B1, bm1, 0, b31), [Fraction(0)] * 16, 4)
    for t in (7, 11, 19, 43, 103):
        x0 = anchor_start(t)
        _, e = hop_window(x0)
        S = sum(Fraction(b) * (nu2(c * e + a) - nu2(c * x0 + a))
                for b, (c, a) in zip(point[1], U_PRIMARY))
        ok &= S <= -2
    # conditionality: with B1 = 1 > 0 and beta_{x-1} = +5 the ladder
    # response is exactly (1 - t) + 5(2 + s) = 10 + 5s - 2^s, which
    # recedes once 2^s outruns 5s + 10 (s >= 6): strictly decreasing
    # and below -1 from s = 6 on — no beta bound extracted
    prev = None
    for s in range(6, 12):
        t = 1 + 2 ** s
        x0 = anchor_start(t)
        _, e = hop_window(x0)
        # exact read-based response for (alpha=0, B1=1, b_{x-1}=5):
        r = Fraction(1) * (nu2(e + 1) - nu2(x0 + 1)) + \
            Fraction(5) * (nu2(e - 1) - nu2(x0 - 1))
        ok &= r == 10 + 5 * s - 2 ** s
        ok &= r < -1
        ok &= prev is None or r < prev
        prev = r
    return check("B3 cone point (0,1,0,-1,-1) satisfies every forced "
                 "row incl. the conditional pair; anchor responses at "
                 "the point stay <= -2; B1 > 0 ladder domination "
                 "(strictly receding, no beta forcing)", ok)


def word_of_class(x, k):
    """Parity word of the length-k window starting at class rep x."""
    w = []
    for _ in range(k):
        w.append(x % 2)
        x = T(x)
    return tuple(w)


def b4_depth_budget(sabotage=None):
    """Depth-budget bijection by backward solve + forward check."""
    ok = True
    for (k, d) in ((6, 4), (10, 6), (8, 8)):
        b = k + d - (1 if sabotage == "budget" else 0)
        seen = set()
        solved = 0
        for wbits in range(1 << k):
            w = tuple((wbits >> i) & 1 for i in range(k))
            # affine composition along the word: x_k = (3^o x + C)/2^k
            A, C = 1, 0
            for i, bit in enumerate(w):
                if bit:
                    A, C = 3 * A, 3 * C + (1 << i)
            for e in range(1 << d):
                # solve (A x + C)/2^k == e mod 2^d, x mod 2^b
                rhs = ((e << k) - C) % (1 << b)
                x = (rhs * pow(A, -1, 1 << b)) % (1 << b)
                # forward check on a lifted representative
                rep = x + (1 << b) * 3  # arbitrary lift
                got_w = word_of_class(rep, k)
                xk = rep
                for _ in range(k):
                    xk = T(xk)
                if got_w == w and xk % (1 << d) == e:
                    seen.add(x)
                    solved += 1
        ok &= solved == (1 << (k + d))
        ok &= len(seen) == (1 << (k + d))
    return check(f"B4 depth-budget bijection by backward solve: every "
                 "(word, endpoint class) pair solved to a unique start "
                 "class mod 2^(k+d), forward-checked on lifted reps, "
                 "(k,d) in {(6,4),(10,6),(8,8)}", ok)


def b5_census():
    """n = 16 exhaustive deep-ender census: max endpoint depth 13."""
    n = 16
    maxd = 0
    deep = 0
    for x0 in range(1 << (n - 1), 1 << n):
        _, e = hop_window(x0)
        if e != 1:
            dd = nu2(e + 1)
            maxd = max(maxd, dd)
            deep += dd >= 5
    ok = maxd == 13 and deep > 0
    return check(f"B5 exhaustive n = 16 census: sporadic deep enders "
                 f"exist ({deep} with depth >= 5), max depth {maxd} "
                 "== 13 (author figure reproduced independently)", ok)


def main():
    ap = argparse.ArgumentParser(description="L301 independent attack leg")
    ap.add_argument("--sabotage", choices=("lte", "endpoint", "budget",
                                           "forcing"))
    args = ap.parse_args()
    s = args.sabotage
    b1_families(s if s in ("lte", "endpoint") else None)
    b2_forcing("forcing" if s == "forcing" else None)
    b3_cone()
    b4_depth_budget("budget" if s == "budget" else None)
    b5_census()
    bad = [n for (n, ok) in CHECKS if not ok]
    print(("ALL CHECKS PASS" if not bad else f"FAILED: {bad}")
          + f" ({len(CHECKS)} checks)")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
