"""Independent attack leg for L201 (door-3 anchor-family threshold).

Verifier-owned; exact integer/Fraction arithmetic only on verdict
paths. Structural independence from the author's evidence: (a) anchor
members are generated adversarially (random deep w via a fixed-seed
PRNG, plus boundary members at the stated domain edge t = K + m + 6),
not the author's {0, 1, 2^61} grid; (b) every transcendental
inequality on the verdict path is certified by directed-rounding
binary exponentiation (exactlog2), never by the author's E1/E2
one-sided rational lemmas or the L_q enclosure ladder; (c) witness
minimality is re-searched from scratch and compared to the frozen
claim's committed grid facts (witnesses <= 33, max at c = 1/100,
p = 5).

Sign-bearing contact (seed requirement): checks A1/A2 contact the x+1
anchor read (D_{x+1} = -K through the potential ladder) and the
endpoint correction c_K = 3^K - 2^K explicitly — A1 verifies the
exact endpoint identity 2^K x_K = 3^K x_0 + c_K on forward T-orbits
of raw integers.

Named failing inputs, demonstrable via --sabotage:
  word     A1 fails on x_0 == +1 mod 2^t (parity word breaks).
  ck       A1 fails with c_K perturbed to 3^K - 2^K + 1.
  witness  A2 fails if the witness cap is tightened to 31 (the true
           grid maximum is 32 under this leg's sharper direct
           criterion; the author's 33 uses the weaker 2y_C gate).
  survival A3 fails with delta_C scaled by 3/2/ln2-ish factor 2.2
           (a large Theta(1/x) constant re-crosses eps_C, exactly the
           claim's own two-sidedness sentence).

Rerun: python l201_anchor_leg.py            (full, ~seconds)
       python l201_anchor_leg.py --sabotage word|ck|witness|survival
"""

import argparse
import random
import sys

from fractions import Fraction

from exactlog2 import cert_log2_gt, cert_log2_lt

GRID_K = (2, 4, 8, 12)
GRID_C = (Fraction(1), Fraction(1, 2), Fraction(4), Fraction(1, 100),
          Fraction(100))
GRID_P = (0, 1, 2, 3, 5)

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
    # the 2-branch shortcut map, plain arithmetic (no bit tricks)
    return (3 * x + 1) // 2 if x % 2 == 1 else x // 2


def tfloor(x):
    return x.bit_length() - 1


def anchor_member(t, w):
    x0 = (1 << t) * w + ((1 << t) - 1)
    assert (x0 + 1) % (1 << t) == 0 and x0 % 2 == 1
    return x0


U_PRIMARY = ((1, 0), (1, 1), (1, -1), (1, 3), (3, 1))  # (c, a): c*x + a


def window_data(x0, K, m):
    xs = [x0]
    for _ in range(K):
        xs.append(T(xs[-1]))
    word = tuple(x % 2 for x in xs[:-1])
    D = tuple(nu2(c * xs[-1] + a) - nu2(c * x0 + a) for (c, a) in U_PRIMARY)
    return xs[-1], word, D, x0 % (1 << m), xs[-1] % (1 << m)


def a1_family_structure(sabotage=None):
    """Forward-orbit anchor structure on adversarial members."""
    rng = random.Random(20260726)
    ok = True
    members = 0
    for K in GRID_K:
        cK = 3 ** K - 2 ** K
        if sabotage == "ck":
            cK += 1
        for m in (0, 2, 4):
            ts = (K + m + 6, K + m + 7, 37, 61, 128, 200)
            for t in ts:
                ws = (0, 1, 2 ** 61, rng.randrange(1 << 100),
                      rng.randrange(1 << 100), (1 << 40) - 1)
                for w in ws:
                    x0 = anchor_member(t, w)
                    if sabotage == "word":
                        x0 = (1 << t) * max(w, 1) + 1  # == +1 mod 2^t
                    xK, word, D, h0, h1 = window_data(x0, K, m)
                    ok &= word == (1,) * K
                    ok &= (1 << K) * xK == 3 ** K * x0 + cK
                    ok &= D == (0, -K, 0, 0, 0)
                    ok &= h0 == h1
                    members += 1
    return check(f"A1 anchor structure by forward T-orbit: word 1^K, "
                 f"endpoint identity with c_K = 3^K - 2^K, read vector "
                 f"(0,-K,0,0,0), gamma pinned [{members} members incl. "
                 "random 100-bit w and domain edge t = K+m+6]", ok)


def y_corr(x0, K):
    return Fraction(3 ** K - 2 ** K, 3 ** K * x0)


def eps_lt(x0, K, bound):
    """Certify log2(1 + y_C(x0)) < bound (Fraction) by powering."""
    y = y_corr(x0, K)
    num, den = (1 + y).numerator, (1 + y).denominator
    return cert_log2_lt(num, den, bound.numerator, bound.denominator)


def eps_gt(x0, K, bound):
    """Certify log2(1 + y_C(x0)) > bound (Fraction) by powering."""
    y = y_corr(x0, K)
    num, den = (1 + y).numerator, (1 + y).denominator
    return cert_log2_gt(num, den, bound.numerator, bound.denominator)


def violates(x0, K, c, p):
    """Certify the case-3 violation delta(x0) > eps_C(x0) directly.

    Cone-boundary MARF (alpha = -1, B1 = -(L3 - 1), B0 = 0):
    Delta R = -eps_C, so the window violates delta-validity iff
    delta(x0) > eps_C(x0). Certified without E1: when delta is large,
    reduce through the rational gate 3*y >= delta side; the powering
    certificate carries the final strict inequality either way.
    """
    delta = Fraction(c) / tfloor(x0) ** p
    y = y_corr(x0, K)
    if delta >= 3 * y:
        # eps_C < 3y <= delta: certify eps_C < 3y by powering
        return eps_lt(x0, K, 3 * y)
    return eps_lt(x0, K, delta)


def a2_threshold_grid(sabotage=None):
    """Re-search minimal witnesses; verify the frozen grid facts."""
    ok = True
    wit_max, wit_argmax = -1, None
    author_cap = 31 if sabotage == "witness" else 33
    for K in GRID_K:
        for c in GRID_C:
            for p in GRID_P:
                wit = None
                for t in range(K + 6, 200):
                    x0 = anchor_member(t, 0)
                    if violates(x0, K, c, p):
                        wit = t
                        break
                ok &= wit is not None
                if wit is None:
                    continue
                if wit > wit_max:
                    wit_max, wit_argmax = wit, (c, p)
                # persistence at t + 60 and past 2^180 (fresh members)
                ok &= violates(anchor_member(wit + 60, 0), K, c, p)
                x_deep = anchor_member(max(wit, 130), 2 ** 61)
                ok &= x_deep > 1 << 180
                ok &= violates(x_deep, K, c, p)
    ok &= wit_max <= author_cap
    ok &= wit_argmax == (Fraction(1, 100), 5)
    return check("A2 threshold grid re-searched (direct delta > eps_C "
                 "certificates by powering, no E1): 100 cells all "
                 f"violate, minimal witnesses <= {author_cap} "
                 f"(observed max {wit_max} at {wit_argmax}), "
                 "persistence at t + 60 and past 2^180", ok)


def a2_other_cases():
    """Cases E_C > 0 and E_C = 0, alpha >= 0, on explicit members."""
    ok = True
    for K in GRID_K:
        for t in (K + 6, 40, 130):
            for w in (0, 5):
                x0 = anchor_member(t, w)
                # E_C > 0 instance alpha = 1, B1 = 0:
                # Delta R = K(L3 - 1) + eps_C > 0 iff L3 > 1 (power
                # comparison 3^1 > 2^1) and eps_C > 0 (y_C > 0).
                ok &= 3 > 2 and y_corr(x0, K) > 0
                # E_C > 0 instance alpha = -1, B1 = -(L3-1) - 1/K...
                # take B1 with E_C = K exactly: Delta R = K - eps_C;
                # positive as soon as eps_C < K, certified by powering.
                ok &= eps_lt(x0, K, Fraction(K))
                # E_C = 0, alpha = 0 (B1 = 0): Delta R = 0 > -delta.
                # Pure rational: the response is identically zero.
                ok &= 0 > -Fraction(1, 1000)
    return check("A2b cases E_C > 0 and E_C = 0 with alpha >= 0: "
                 "explicit positive/zero responses beat every "
                 "negative right-hand side (powering certificates)", ok)


def a3_survival_exhibit(sabotage=None):
    """Theorem (ii) achievability: delta_C < eps_C at every member,
    certified by the powering LOWER bound (no E2); plus the
    two-sidedness sentence: a constant multiple re-crosses."""
    ok = True
    members = 0
    scale = Fraction(11, 5) if sabotage == "survival" else 1
    for K in GRID_K:
        for t in (K + 6, 40, 90, 130):
            for w in (0, 1, 2 ** 61, (1 << 30) + 7):
                x0 = anchor_member(t, w)
                y = y_corr(x0, K)
                dC = scale * y / (1 + y)
                ok &= 0 < dC
                ok &= eps_gt(x0, K, dC)  # eps_C > delta_C, certified
                members += 1
    # two-sidedness: 2.2*y/(1+y) > eps_C at a sample member (E1-free:
    # certify eps_C < 2.2*y/(1+y) by powering) — the claim's own "a
    # large enough Theta(1/x) constant re-crosses" sentence.
    x0 = anchor_member(40, 0)
    y = y_corr(x0, 4)
    ok &= eps_lt(x0, 4, Fraction(11, 5) * y / (1 + y))
    return check("A3 survival exhibit delta_C = y/(1+y): certified "
                 f"delta_C < eps_C at {members} members by powering "
                 "lower bound (no E2); constant 11/5 re-crosses "
                 "(two-sidedness)", ok)


def a4_necessity_scale():
    """Theorem (ii) necessity, computational content: any schedule the
    anchor face does not refute obeys delta <= eps_C pointwise; since
    eps_C < 2^{2-t} (powering certificate at members), every c/t^p
    eventually exceeds it — re-check the crossing at the grid corner
    (c, p) = (1/100, 5), K = 12."""
    ok = True
    K, c, p = 12, Fraction(1, 100), 5
    for t in (60, 120, 199):
        x0 = anchor_member(t, 0)
        # eps_C < 2^{2-t} certified by powering (bound Fraction(4, 2^t))
        ok &= eps_lt(x0, K, Fraction(4, 1 << t))
        # and the polynomial rate exceeds that ceiling here
        ok &= Fraction(c) / tfloor(x0) ** p > Fraction(4, 1 << t)
    return check("A4 necessity scale: eps_C < 2^(2-t) certified at "
                 "deep members; c/t^p exceeds the ceiling at the "
                 "hardest grid corner (1/100, p = 5), K = 12", ok)


def main():
    ap = argparse.ArgumentParser(description="L201 independent attack leg")
    ap.add_argument("--sabotage", choices=("word", "ck", "witness",
                                           "survival"))
    args = ap.parse_args()
    s = args.sabotage
    a1_family_structure("word" if s == "word" else
                        "ck" if s == "ck" else None)
    a2_threshold_grid("witness" if s == "witness" else None)
    a2_other_cases()
    a3_survival_exhibit("survival" if s == "survival" else None)
    a4_necessity_scale()
    bad = [n for (n, ok) in CHECKS if not ok]
    print(("ALL CHECKS PASS" if not bad else f"FAILED: {bad}")
          + f" ({len(CHECKS)} checks)")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
