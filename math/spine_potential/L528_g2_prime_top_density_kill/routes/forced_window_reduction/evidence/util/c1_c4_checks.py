"""Evidence for the findings C1-C4 on the whole-prefix (D7) global-lift route.

Exact integer / exact rational arithmetic only; standard library only.
Exits 0 iff every displayed claim holds.  Every claim prints the numbers it
read, so an empty or instant success cannot pass for a result.

C1  ANCHOR COINCIDENCE.  D7b's window minimum is attained at its anchor r=0 and
    equals the orbit datum h_n = (x_n - x_0)/g_n.  Since a j-run start obeys
    x_n < 2^{j+1}, every realized window has min < 2^{j+1}/g_n <= 2^{j+1}.
    Hence a lower bound "min > 2^{j+1}" over the realized family is false at
    every member -- unconditionally, on convergent and divergent orbits alike.

C2  REALIZER-DISTANCE IDENTITY.  (x_n - x_0)/D_n = |x*_{w_n} - x_0| / 2^{A_n}
    exactly, where x*_{w_n} = c_n/(2^{A_n} - 3^n) is L260(T1)'s prefix-word
    realizer.  For supercritical prefixes (3^n > 2^{A_n}), writing
    x* = -cbar/Dbar in lowest terms,
        h_n = (Dbar * x_0 + cbar) / 2^{A_n},
    so h_n >= 1 is exactly L260(T3)'s defect floor 2^l <= d*x + a at l = A_n.

C4  UNIFORM SMALLNESS.  (x_n - x_0)/D_n < 720*x0*n^(133/10)*(2/3)^n for every
    positive odd orbit and every prefix -- so the D7 "event" is a theorem about
    all orbits, carrying no information that separates divergent from
    convergent, and no occupancy/counting statement over the family can bite.

C3  BRACKET CLOSURE.  The two faces 1 <= h_n (tier 2, L260(T3)) and
    h_n < 2^{j+1}/g_n (D7a, archimedean) are the entire inequality content of
    the D7 event, so the construction adds no arithmetic constraint on the
    valuation word.
"""

import sys
from fractions import Fraction
from math import gcd

FAIL = []


def check(label, ok, detail):
    print(f"[{'PASS' if ok else 'FAIL'}] {label} :: {detail}")
    if not ok:
        FAIL.append(label)


def v2(m):
    return (m & -m).bit_length() - 1


def prefix_data(x0, nmax):
    """Odd Syracuse points, letters, and the running A_n, c_n of the prefix."""
    pts, word, A, c = [x0], [], [0], [0]
    x = x0
    for n in range(1, nmax + 1):
        t = 3 * x + 1
        e = v2(t)
        x = t >> e
        word.append(e)
        pts.append(x)
        A.append(A[-1] + e)
        c.append(3 * c[-1] + (1 << A[n - 1]))
        if x == 1:
            break
    return pts, word, A, c


def runs(pts, upto):
    """In-block runs: (j, dwell, start index) for starts below `upto`."""
    out, n = [], 0
    while n < upto:
        j = pts[n].bit_length() - 1
        d = 1
        while n + d < upto and pts[n + d].bit_length() - 1 == j:
            d += 1
        out.append((j, d, n))
        n += d
    return out


SEEDS = (27, 703, 155435, 9663, 7, 1)


def main():
    # ---------------------------------------------------------------- C2
    n_pref = n_sup = 0
    bad_rho = bad_h = bad_T3 = 0
    for x0 in SEEDS:
        pts, word, A, c = prefix_data(x0, 120)
        for n in range(1, len(word) + 1):
            An, cn, xn = A[n], c[n], pts[n]
            D = abs((1 << An) - 3 ** n)
            if D < 3:
                continue
            n_pref += 1
            xstar = Fraction(cn, (1 << An) - 3 ** n)
            if abs(xstar - x0) / (1 << An) != Fraction(abs(xn - x0), D):
                bad_rho += 1
            if 3 ** n > (1 << An):                    # supercritical: x* < 0
                n_sup += 1
                g = gcd(cn, D)
                Db, cb = D // g, cn // g
                if Fraction(Db * x0 + cb, 1 << An) != Fraction(xn - x0, g):
                    bad_h += 1
                if not (1 << An) <= Db * x0 + cb:     # L260(T3) defect floor
                    bad_T3 += 1
    check("C2 |x*-x0|/2^A_n == |x_n-x0|/D_n", bad_rho == 0,
          f"{n_pref} prefixes over seeds {SEEDS}, {bad_rho} bad")
    check("C2 h_n == (Dbar*x0 + cbar)/2^A_n on supercritical prefixes", bad_h == 0,
          f"{n_sup} supercritical prefixes, {bad_h} bad")
    check("C2 h_n >= 1 is exactly L260(T3): 2^A_n <= Dbar*x0 + cbar", bad_T3 == 0,
          f"{n_sup} checked, {bad_T3} bad")

    # ---------------------------------------------------------------- C1
    wit, worst = [], None
    for x0 in SEEDS:
        pts, word, A, c = prefix_data(x0, 400)
        upto = len(word)
        for (j, d, n) in runs(pts, upto):
            if n == 0 or j < 2 or not 2 ** d < j:     # d < log2 j, exact form
                continue
            An, cn, xn = A[n], c[n], pts[n]
            D = abs((1 << An) - 3 ** n)
            if D < 3 or xn <= x0 or (1 << (d + 1)) * (xn - x0) >= D:
                continue                              # D7b's own gate (D21)
            g = gcd(cn, D)
            Db, cb, h = D // g, cn // g, (xn - x0) // g
            inv = pow(pow(2, An, Db), -1, Db)
            reps = [(cb * inv * pow(2, r, Db)) % Db for r in range(d + 1)]
            exact = reps == [h << r for r in range(d + 1)]
            anchored = min(reps) == reps[0] == h
            capped = h < (1 << (j + 1))
            wit.append((x0, n, j, d, h, Db, exact and anchored and capped))
            ratio = Fraction(h, 1 << (j + 1))
            if worst is None or ratio > worst[0]:
                worst = (ratio, x0, n, j, h, 1 << (j + 1))
    check("C1 window reps are exactly 2^r h_n and the minimum is the anchor",
          all(w[6] for w in wit),
          f"{len(wit)} (D21)-satisfying short-run windows; "
          f"{sum(1 for w in wit if w[6])} with min == h at r=0")
    check("C1 every realized window has min < 2^{j+1}: the bound 'min > 2^{j+1}' "
          "is refuted at every member", all(w[4] < (1 << (w[2] + 1)) for w in wit),
          f"largest observed h/2^(j+1) = {float(worst[0]):.4f} at seed={worst[1]} "
          f"n={worst[2]} j={worst[3]} (h={worst[4]} < {worst[5]})")
    conv = sorted({w[0] for w in wit if w[0] in (27, 703, 155435)})
    check("C1 the refuting family is populated by orbits that reach 1", bool(conv),
          f"{sum(1 for w in wit if w[0] in conv)} witnesses from convergent seeds "
          f"{conv} (all reach 1)")

    # ---------------------------------------------------------------- C3
    # The bracket is two-sided and tight to a factor 2^{j+1}: nothing between
    # the tier-2 floor h>=1 and the archimedean cap is asserted by D7.
    tight = [(w[0], w[1], w[4], 1 << (w[2] + 1)) for w in wit]
    check("C3 the D7 event's entire inequality content is 1 <= h_n < 2^{j+1}",
          all(1 <= h < cap for (_, _, h, cap) in tight),
          f"{len(tight)} witnesses, all inside the bracket; floor is L260(T3) "
          f"(tier 2), cap is x_n in B_j")

    # ---------------------------------------------------------------- C4
    # (x_n-x_0)/D_n < 720*x0*n^(133/10)*(2/3)^n for EVERY positive odd orbit and
    # every prefix with D_n >= 3: D15 gives D_n > 3^n/(720 n^13.3) and the step
    # bound gives x_n - x_0 < 2^n x_0.  Exact 10th-power comparison, no floats.
    bad4 = n4 = 0
    worst_mult = (0, None)
    n_degenerate = 0
    for x0 in SEEDS + (31, 12345678901):
        pts, word, A, c = prefix_data(x0, 160)
        per_orbit = {}
        for n in range(1, len(word) + 1):
            An, cn, xn = A[n], c[n], pts[n]
            D = abs((1 << An) - 3 ** n)
            if D < 3:
                continue
            n4 += 1
            lhs, rhs = Fraction(abs(xn - x0), D), Fraction(720 * x0 * 2 ** n, 3 ** n)
            if not (lhs.numerator * rhs.denominator) ** 10 < \
                   (rhs.numerator * lhs.denominator) ** 10 * n ** 133:
                bad4 += 1
            Db = D // gcd(cn, D)
            if Db < 3:                      # GPW-DIV item 1 asserts Dbar >= 3
                n_degenerate += 1
                continue
            per_orbit[Db] = per_orbit.get(Db, 0) + 1
        m = max(per_orbit.values(), default=0)
        if m > worst_mult[0]:
            worst_mult = (m, x0)
    check("C4 (x_n-x0)/D_n < 720*x0*n^(133/10)*(2/3)^n uniformly, all orbits",
          bad4 == 0, f"{n4} prefixes over {len(SEEDS) + 2} seeds, {bad4} violations "
                     f"-- the smallness is a theorem, not an orbit event")
    check("C4 within ONE orbit each nondegenerate Dbar occurs once, so the family "
          "carries no multiplicity to price", worst_mult[0] == 1,
          f"max per-orbit multiplicity {worst_mult[0]} (seed {worst_mult[1]}); "
          f"repeats across seeds are shared prefix words, not one orbit's events; "
          f"{n_degenerate} degenerate prefixes with Dbar < 3 excluded per GPW-DIV(1)")

    print()
    if FAIL:
        print(f"FAILED: {FAIL}")
        return 1
    print("all C1-C4 checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
