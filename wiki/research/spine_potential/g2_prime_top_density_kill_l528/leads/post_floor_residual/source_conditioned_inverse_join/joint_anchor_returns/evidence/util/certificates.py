"""Finite anchor certificates and guarded unequal-count joining heads.

These checks do not exhaust all possible sources or all heads.
"""

from fractions import Fraction as F

from .arithmetic import clear_anchor, coeff, need, orbit, rational_step


N0 = 16199998659579
T0 = 44
XX, OO = orbit(N0, T0)
YY, PP = orbit(N0 + 4, T0)
A0 = F(3 ** OO[-1], 2**T0)
G0 = 27
K0 = 28


def valuation2(x):
    need(x != 0, "valuation of zero")
    x = abs(x)
    return (x & -x).bit_length() - 1


def joint_certificate(c, cap=2000):
    """Return the first of the four stated, exact pruning certificates."""
    rho, neg = F(K0 - c, G0), F(-c)
    ra = rb = F(1)
    oa = ob = 0
    wa = wb = ""
    for h in range(1, cap + 1):
        ba, bb = rho.numerator % 2, neg.numerator % 2
        wa += str(ba)
        wb += str(bb)
        rho, neg = rational_step(rho), rational_step(neg)
        oa, ob = oa + ba, ob + bb
        ra, rb = F(3**oa, 2**h), F(3**ob, 2**h)
        sr = c + neg / rb
        event = None
        if A0 * ra < 1:
            event = "original_coefficient_dip"
        elif G0 * A0 * rb < 1:
            event = "side_prefix_not_attaining"
        elif sr >= K0:
            event = "side_L_barrier"
        elif sr + 1 / rb >= K0 + G0:
            event = "side_J_barrier"
        if event is None:
            continue
        modulus = 2**h
        j = (-(YY[-1] + c) * pow(3 ** PP[-1], -1, modulus)) % modulus
        n = N0 + 2**T0 * j
        xs, os = orbit(n, T0 + h)
        ys, ps = orbit(n + 4, T0 + h)
        need("".join(str(x % 2) for x in xs[T0:-1]) == wa,
             "actual original word does not match anchor")
        need("".join(str(y % 2) for y in ys[T0:-1]) == wb,
             "actual side word does not match negative anchor")
        need(xs[T0] - F(K0 - c, G0) == F(ys[T0] + c, G0),
             "initial joint relation")
        if event == "original_coefficient_dip":
            need(xs[-1] < n, "coefficient dip failed to give source descent")
            need(3 ** os[-1] < 2 ** (T0 + h), "cylinder slope")
        elif event == "side_prefix_not_attaining":
            need(F(3 ** ps[-1], 2 ** (T0 + h)) < 1,
                 "side prefix clock did not dip")
        else:
            L = F(xs[T0] * 2**T0, 3 ** os[T0])
            J = F((xs[T0] + 1) * 2**T0, 3 ** os[T0])
            Ly = F(ys[-1] * 2 ** (T0 + h), 3 ** ps[-1])
            Jy = F((ys[-1] + 1) * 2 ** (T0 + h), 3 ** ps[-1])
            need(Ly >= L if event == "side_L_barrier" else Jy >= J,
                 "actual barrier check")
        return dict(c=c, rho=str(F(K0 - c, G0)), h=h, event=event,
                    j=j, original_word=wa, side_word=wb,
                    first_source=n, source_endpoint=xs[-1],
                    original_clock=str(A0 * ra), side_clock=str(G0 * A0 * rb))
    return dict(c=c, open_after=cap)


def cover(cmax):
    certs = [joint_certificate(c) for c in range(1, cmax + 1)]
    need(all("h" in row for row in certs), "one anchor lacks a certificate")
    disjoint = []
    for row in sorted(certs, key=lambda r: (r["h"], r["j"], r["c"])):
        if any(row["j"] % 2 ** old["h"] == old["j"] for old in disjoint):
            continue
        disjoint.append(row)
    mass = sum((F(1, 2 ** row["h"]) for row in disjoint), F(0))
    need(mass < 1, "test expected an incomplete cover")
    j = next(j for j in range(2 ** min(20, max(row["h"] for row in disjoint)))
             if all(j % 2 ** row["h"] != row["j"] for row in disjoint))
    n = N0 + 2**T0 * j
    X, _ = orbit(n, T0)
    Y, _ = orbit(n + 4, T0)
    for row in certs:
        need(valuation2(Y[-1] + row["c"]) < row["h"],
             "uncovered source actually matches a certificate")
    xs, os = orbit(n, 1000)
    first_dip = next(t for t in range(1, len(xs)) if 3**os[t] < 2**t)
    first_descent = next(t for t in range(1, len(xs)) if xs[t] < n)
    # The zero/positive anchor library can be absent even though a later,
    # perfectly ordinary descent exists. This is not a divergent witness.
    return dict(cmax=cmax, count=len(certs), disjoint_count=len(disjoint),
                mass=str(mass), uncovered_j=j, uncovered_source=n,
                first_coefficient_dip=first_dip, first_descent=first_descent,
                certificates=certs, disjoint_cover=disjoint)


def clearing_selector(X, Y, d):
    g, K = 3**d, 3**d * X - Y
    need(K > 1 and d > 0, "positive anchor pool required")
    x, count, h, word = X, 0, 0, ""
    while count < d:
        b = x % 2
        word += str(b)
        x = (3 * x + 1) // 2 if b else x // 2
        count += b
        h += 1
    _, _, C = coeff(word)
    p = (g * X) % 2**h
    if p == 0:
        p = 2**h
    success = p < K
    need(success or 2**h >= K, "sufficient selection condition failed")
    m = (p + C) // 2**h
    need(p + C == m * 2**h, "cleared terminal integer")
    if success:
        c, z = K - p, F(p, g)
        y = Y
        for b in word:
            need(z.numerator % 2 == int(b), "selected shadow parity")
            z = rational_step(z)
            y = (3 * y + 1) // 2 if y % 2 else y // 2
        need(z == m, "selected anchor did not clear")
        need((Y + c) % 2**h == 0, "selected binary guard")
    return dict(X=X, Y=Y, d=d, K=K, h=h, word=word,
                p=p, selected=success, cleared_integer=m,
                relative_clock=str(F(g, 2**h)))


def selector_tests():
    rows = []
    # Use actual first crossings and the 44-step relation.
    for n, t in ((16199998659579, 37), (16199998659579, 44),
                 (1065252552699, 39)):
        xs, os = orbit(n, t)
        ys, ps = orbit(n + 4, t)
        rows.append(clearing_selector(xs[-1], ys[-1], ps[-1] - os[-1]))
    count = 0
    for d in range(1, 5):
        for X in range(1, 80):
            for K in range(2, min(3**d * X, 3**d // 2 + 2)):
                clearing_selector(X, 3**d * X - K, d)
                count += 1
    return dict(actual=rows, small_checks=count)


def unequal_head(k, lift):
    need(k >= 4 and lift >= 0, "family domain")
    r = 2**k * (1 if k % 2 == 0 else 3) - 1
    j0 = (-r * pow(2 ** (k + 2), -1, 9)) % 9
    n = r + 2 ** (k + 2) * (j0 + 9 * lift)
    z = (4 * n - 9) // 9
    w, v = "1" * k + "00", "110" + "1" * (k - 1) + "01"
    N, O, Cw = coeff(w)
    M, P, Cv = coeff(v)
    need(Cw == 3**k - 2**k and Cv == 13 * 3**k - 2 ** (k + 2),
         "symbolic carries")
    xs, os = orbit(n, N)
    ys, ps = orbit(z, M)
    need("".join(str(x % 2) for x in xs[:-1]) == w, "original full word")
    need("".join(str(y % 2) for y in ys[:-1]) == v, "unequal head full word")
    need(xs[-1] == ys[-1], "unequal head does not join")
    need(2**M * xs[-1] - Cv == 3**P * z, "full incoming conductor")
    need(P == O + 2 and M == N + 2, "unequal counts and lengths")
    need(F(3**P, 2**M) / F(3**O, 2**N) == F(9, 4), "weighted gain")
    need(0 < z < n and all(3**o >= 2**i for i, o in enumerate(os))
         and all(3**p >= 2**i for i, p in enumerate(ps)), "positive NC paths")
    need(set(xs) & set(ys) == {xs[-1]}, "earlier meeting of displayed paths")
    # The extra head 110 must be tested at the incoming y=(n-1)/2:
    # its complete modulus is 9, and not every binary lift passes it.
    bad_n = n + 2 ** (k + 2)
    bad_xs, _ = orbit(bad_n, N)
    need((2**M * bad_xs[-1] - Cv) % 3**P != 0, "missing modulus-nine guard")
    # Multiplier five does not preserve even the first part of this guard.
    _, _, cw5 = coeff(w, a=5)
    _, _, cv5 = coeff(v, a=5)
    need(3 * (4 * cw5 - cv5) == -(5 ** (k + 2) + 2 ** (k + 3)),
         "multiplier-five carry identity")
    need((4 * cw5 - cv5) % 5 != 0, "plus-five conductor must fail")
    return dict(k=k, lift=lift, n=n, z=z, endpoint=xs[-1],
                original_clock=str(F(3**O, 2**N)), gain="9/4")


def counterexample_and_zero_repair():
    n, t = 394519010299, 37
    xs, os = orbit(n, 150)
    ys, ps = orbit(n + 4, 150)
    X, Y = xs[t], ys[t]
    need((X, Y, os[t], ps[t]) == (810715000358, 7296435003217, 24, 26),
         "exact first-cross fixture")
    for i in range(t):
        need(xs[i] * 3 ** ps[i] <= (ys[i] + 1) * 3 ** os[i],
             "earlier positive crossing")
    need(9 * X - Y == 5 and all(3 ** os[i] >= 2**i for i in range(41)),
         "first crossing and NC until after failed clearing")
    row = clearing_selector(X, Y, 2)
    need(not row["selected"] and row["p"] == 6 and row["h"] == 3,
         "first-cross clearing counterexample")
    matches = [dict(c=c, match=valuation2(Y + c),
                    clear_time=clear_anchor(F(5 - c, 9))["clear_time"])
               for c in range(1, 5)]
    need(max(r["match"] for r in matches) == 2, "positive anchors stop too soon")
    need(all(r["match"] < r["clear_time"] for r in matches),
         "a smaller-denominator positive anchor already clears")
    # All lifts by 2^40 have this same counterexample, including NC through 40.
    for lift in (1, 2, 7):
        x1, o1 = orbit(n + 2**40 * lift, 40)
        y1, p1 = orbit(n + 2**40 * lift + 4, 40)
        need(9 * x1[t] - y1[t] == 5 and x1[t] % 8 == 6,
             "whole counterexample cylinder")
        need(all(3 ** o1[i] >= 2**i for i in range(41)), "NC lift")
    # A negative anchor that clears to zero repairs a narrower cylinder.
    c, rho, negative = 15, F(-10, 9), F(-15)
    wa, wb = "", ""
    for h in range(5):
        need(xs[t + h] % 2 == rho.numerator % 2, "zero-anchor original shadow")
        need(ys[t + h] % 2 == negative.numerator % 2, "zero-anchor side shadow")
        wa += str(rho.numerator % 2)
        wb += str(negative.numerator % 2)
        rho, negative = rational_step(rho), rational_step(negative)
    need(wa == "01100" and wb == "10100" and rho == 0 and negative == -4,
         "zero-anchor words and endpoints")
    need(valuation2(Y + c) == 5 and xs[42] == 228013593851 < n,
         "matched original descent")
    need(all(3 ** os[i] >= 2**i for i in range(42)) and 3 ** os[42] < 2**42,
         "first descent clock")
    for lift in (1, 2, 7):
        n1 = n + 2**42 * lift
        x1, _ = orbit(n1, 42)
        need(x1[-1] == xs[42] + 3 ** os[42] * lift < n1,
             "negative-anchor all-cylinder descent")
    return dict(n=n, t=t, selector=row, positive_anchor_matches=matches,
                counterexample_modulus=2**40,
                repair=dict(c=c, rho="-10/9", original_word=wa, side_word=wb,
                            first_descent=42, endpoint=xs[42], modulus=2**42,
                            clock=str(F(3 ** os[42], 2**42))))


def transplant_controls():
    # A side word can be reused at a new endpoint only through its full
    # ternary guard. Changing its negative representative cannot repair it.
    donor, word = 17, "1010"
    ys, os = orbit(donor, len(word))
    need("".join(str(y % 2) for y in ys[:-1]) == word, "donor word")
    M, P, C = coeff(word)
    target = 8
    source = F(2**M * target - C, 3**P)
    need(source.denominator != 1, "chosen transplantation should fail")
    cs = []
    for j in (0, 1, 2, 7):
        c = (-donor) % 2**M + 2**M * j
        R = F(3**P * c - C, 2**M)
        need(R.denominator == 1, "negative representative endpoint")
        candidate = F(2**M * (target + R), 3**P) - c
        need(candidate == source and (target + R) % 3**P != 0,
             "anchor translation cannot repair the guard")
        cs.append(dict(c=c, R=int(R), candidate=str(candidate)))
    # A valid, unequal-count example lies outside the bounded-donor policy.
    # Its large donor shares the head with source 27, not with the original 63.
    word = "1101111101"
    M, P, C = coeff(word)
    z, target = 27, 182
    donor = z + 2**M
    path, _ = orbit(donor, M)
    need(2**M * target - C == 3**P * z and path[-1] == target + 3**P,
         "valid large-donor transplant")
    return dict(failed_donor=17, failed_target=8, representations=cs,
                valid=dict(donor=donor, source=z, endpoint=target,
                           donor_endpoint=path[-1], length=M, count=P))


def zero_anchor_controls():
    # On the minus-map cycle the matched zero anchor supplies no contraction.
    xs, os = orbit(5, 3, c=-1)
    _, _, C = coeff("11", c=-1)
    z = -F(C, 9)
    for bit in "110":
        need(z.numerator % 2 == int(bit), "minus zero-root shadow")
        z = rational_step(z, c=-1)
    need(xs == [5, 7, 10, 5] and z == 0 and F(3 ** os[-1], 8) > 1,
         "minus cycle must remain possible")
    # A coefficient contraction alone is not a smaller-source descent.
    # The multiplier-five nontrivial cycle provides the exact control.
    ys, ps = orbit(13, 7, a=5)
    _, _, C5 = coeff("111", a=5)
    z5 = -F(C5, 125)
    for bit in "1110000":
        need(z5.numerator % 2 == int(bit), "plus-five zero-root shadow")
        z5 = rational_step(z5, a=5)
    need(ys == [13, 33, 83, 208, 104, 52, 26, 13] and z5 == 0,
         "plus-five exact cycle")
    need(F(5 ** ps[-1], 128) < 1 and min(ys) == 13,
         "coefficient contraction does not imply actual descent")
    return dict(minus_cycle=xs, minus_clock="9/8",
                plus_five_cycle=ys, plus_five_clock="125/128",
                plus_five_strict_descent=False)
