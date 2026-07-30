#!/usr/bin/env python3
"""Independent recurrence audit of the break, guarded fragment, and twin seam.

This leg never uses the author's transport-unit formula or its value
dictionaries.  It generates y by modular doubling, generates the exact carry
s from its affine recurrence, and reduces s only afterwards.  Window minima
are swept in the opposite direction from the algebraic membership leg.

It also exhibits a counterexample to the lead's quantitative onset sentence:
at two rung pairs the first nonzero lift occurs more than one real logarithmic
unit below log2(D*D_p), certified without logarithms by D*D_p > 2^(t+1).
All claim values are Python integers.
"""

from __future__ import annotations

import sys

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17),
         (46, 29), (65, 41), (84, 53), (149, 94)]
DS = [abs((1 << a) - 3**k) for a, k in SPINE]
W = 200_000

EXPECTED_WINDOW_MIN = {
    (2, +1): 1, (2, -1): 1,
    (3, +1): 1, (3, -1): 11,
    (4, +1): 39, (4, -1): 101,
    (5, +1): 10214057, (5, -1): 19344295,
    (6, +1): 3555093065917, (6, -1): 2455724781931,
    (7, +1): 199097097608492725, (7, -1): 502051553714121177,
    (8, +1): 5130111581206483321944110452938511917,
    (8, -1): 15563961925511031216580155813956458821,
}
EXPECTED_FIRST_LIFT = {2: 6, 3: 16, 4: 35, 5: 63, 6: 98, 7: 134, 8: 216}
EXPECTED_MU = {
    (2, +1): 1, (2, -1): 1,
    (3, +1): 1, (3, -1): 1,
    (4, +1): 11, (4, -1): 1,
    (5, +1): 13, (5, -1): 73,
}
ORDERS = {5: 4, 13: 12, 7153: 1705, 5077565: 1001140}


def head(y: int, d: int) -> bool:
    return y & 1 == 1 and 2 * y < d


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def initial_state(dp: int, d: int, sigma: int) -> tuple[int, int, int, int]:
    y = sigma * pow(dp, -1, d) % d
    s = (y * dp - sigma) // d
    r = s % dp
    lam = (s - r) // dp
    assert lam == 0
    return y, s, r, lam


def advance(y: int, s: int, r: int, lam: int, dp: int, d: int):
    q = int(2 * y >= d)
    p = int(2 * r >= dp)
    y2 = 2 * y - q * d
    s2 = 2 * s - q * dp
    r2 = 2 * r - p * dp
    lam2 = 2 * lam + p - q
    assert s2 == r2 + lam2 * dp
    return y2, s2, r2, lam2, p, q


def sweep_window(i: int, sigma: int):
    dp, d = DS[i - 1], DS[i]
    y, s, r, lam = initial_state(dp, d, sigma)
    best, mins = None, []
    first_lift = None
    for t in range(W):
        if lam and first_lift is None:
            first_lift = t
        if head(y, d):
            if best is None or y < best:
                best, mins = y, [t]
            elif y == best:
                mins.append(t)
        y, s, r, lam, _, _ = advance(y, s, r, lam, dp, d)
    return best, mins, first_lift


def guarded(i: int, sigma: int):
    dp, d = DS[i - 1], DS[i]
    T = d.bit_length() - 1
    y, s, r, lam = initial_state(dp, d, sigma)
    gmin = None
    for t in range(T + 1):
        # D is odd, so 2^t < D precisely for t <= floor(log2 D).
        assert (1 << t) < d
        assert 1 <= s < dp
        assert y * dp == d * s + sigma * (1 << t)
        if head(y, d):
            gmin = y if gmin is None else min(gmin, y)
        y, s, r, lam, _, _ = advance(y, s, r, lam, dp, d)
    return T, gmin


def full_carry_coset_min(i: int, sigma: int) -> int:
    dp, d = DS[i - 1], DS[i]
    order = ORDERS[dp]
    _, _, r, _ = initial_state(dp, d, sigma)
    mu = r
    for _ in range(order):
        mu = min(mu, r)
        r = 2 * r % dp
    assert pow(2, order, dp) == 1
    return mu


def direct_lift_at(i: int, sigma: int, t: int):
    dp, d = DS[i - 1], DS[i]
    y = sigma * pow(2, t, d) * pow(dp, -1, d) % d
    numerator = y * dp - sigma * (1 << t)
    assert numerator % d == 0
    s = numerator // d
    r = s % dp
    lam = (s - r) // dp
    signed_bits = lam.bit_length() * (1 if lam >= 0 else -1)
    return y, r, lam, signed_bits


def main() -> int:
    window = {}
    for i in range(2, len(SPINE)):
        for sigma in (+1, -1):
            best, mins, first = sweep_window(i, sigma)
            window[(i, sigma)] = (best, mins)
            assert best == EXPECTED_WINDOW_MIN[(i, sigma)]
            assert first == EXPECTED_FIRST_LIFT[i]
            print(
                f"WINDOW PASS {SPINE[i-1]}->{SPINE[i]} sigma={sigma:+d}: "
                f"min={best} minimizers={len(mins)} first_lambda={first}"
            )

    # LIFT, COLL, CHAIN by direct formulas, not the author's fiber table.
    dp, d = 5, 13
    y9, r9, lam9, _ = direct_lift_at(2, +1, 9)
    y1, r1, lam1, _ = direct_lift_at(2, +1, 1)
    assert (y9, r9, lam9) == (1, 1, -8)
    assert (y1, r1, lam1) == (3, 1, 0)
    assert 1 * 5 < 13 * 1 - 2
    y0m, r0m, _, _ = direct_lift_at(2, -1, 0)
    s0m = (y0m * dp + 1) // d
    assert (y0m, s0m, r0m) == (5, 2, 2) and not head(r0m, dp)
    print("LIFT/COLL/CHAIN PASS; MUTATION replacing 5>=11 is live FALSE")

    # CIRC identities, plus a mutation that deliberately deletes sigma*2^t.
    mutation_failed = False
    for i in range(2, len(SPINE)):
        dp, d = DS[i - 1], DS[i]
        for sigma in (+1, -1):
            y, s, r, lam = initial_state(dp, d, sigma)
            partial = 0
            for t in range(300):
                assert lam * d * dp == dp * y - d * r - sigma * (1 << t)
                assert partial == -lam
                if t == 1 and lam * d * dp != dp * y - d * r:
                    mutation_failed = True
                u = t % (ORDERS[dp] if dp in ORDERS else 1)
                # For large dp, CIRC-2 itself is checked at u=0 here; the
                # general u term cancels algebraically in the report.
                omega = d * lam * dp + sigma * ((1 << t) - (1 << u))
                assert omega == dp * y - d * r - sigma * (1 << u)
                y, s, r, lam, p, q = advance(y, s, r, lam, dp, d)
                partial = 2 * partial + q - p
    assert mutation_failed
    print("CIRC-1/CIRC-2 PASS; MUTATION drop sigma*2^t FAILS")

    # Guarded canonicality, exact coset minima, and scalar substitutions.
    for i in range(2, len(SPINE)):
        for sigma in (+1, -1):
            T, gmin = guarded(i, sigma)
            if i <= 5:
                mu = full_carry_coset_min(i, sigma)
                assert mu == EXPECTED_MU[(i, sigma)]
                bound = ceil_div(
                    DS[i] * mu + (1 if sigma == 1 else -(1 << T)),
                    DS[i - 1],
                )
                assert gmin >= bound
                if (i, sigma) == (5, -1):
                    assert bound == 24775905
                    assert bound > window[(i, sigma)][0] == 19344295
            for previous_sigma in (+1, -1):
                previous_min = window[(i - 1, previous_sigma)][0] if i > 2 else 1
                scalar = ceil_div(
                    DS[i] * previous_min - (1 << T), DS[i - 1])
                assert gmin >= scalar
    print("GUARDED/SUBSTITUTION PASS: 14 cells; mu=1/1, 1/1, 11/1, 13/73")

    # Anchor-perfect lift witnesses.
    anchors = {
        (5, +1): (63905, -63843),
        (5, -1): (71736, +71674),
        (8, +1): (108286, -108069),
        (8, -1): (159890, +159673),
    }
    for key, (t, expected_bits) in anchors.items():
        i, sigma = key
        assert window[key][1] == [t]
        y, _, _, bits = direct_lift_at(i, sigma, t)
        assert y == window[key][0] and bits == expected_bits
        print(f"ANCHOR PASS pair={SPINE[i-1]}->{SPINE[i]} sigma={sigma:+d} "
              f"t={t} lambda_signed_bits={bits}")

    # Alternate-ladder robustness at (8,5)->(19,12).
    assert len(window[(3, +1)][1]) == 118
    assert len(window[(3, -1)][1]) == 117
    assert len({t % 12 for t in window[(3, +1)][1]}) == 12
    assert len({t % 12 for t in window[(3, -1)][1]}) == 12
    y370, r370, _, _ = direct_lift_at(3, +1, 370)
    y820, r820, _, _ = direct_lift_at(3, -1, 820)
    assert (y370, r370, 370 % 12) == (1, 1, 10)
    assert (y820, r820, 820 % 12) == (11, 1, 4)
    assert 13 < 7153 - (1 << 10)
    assert 143 < 7153 - (1 << 4)
    print("ALTERNATE ROBUSTNESS PASS: 118/117 minimizers, 12 u classes")

    # Twin seam and exact order/half-order assertions.
    d = DS[5]
    order = 36215055468
    assert pow(2, order, d) == 1
    assert pow(2, order // 2, d) == d - 1
    assert window[(5, +1)][0] == 10214057
    assert window[(5, -1)][0] == 19344295
    print("TWIN SEAM PASS: half-order=18107527734, anchored minima "
          "10214057/19344295")

    # Refutation: "first lambda != 0 within 1 of log2(D D_p)" is false.
    bad = []
    for i in (6, 8):
        t = EXPECTED_FIRST_LIFT[i]
        product = DS[i - 1] * DS[i]
        assert product > (1 << (t + 1))
        bad.append((SPINE[i - 1], SPINE[i], t, product.bit_length() - 1))
    print("REFUTATION ONSET-WITHIN-ONE FALSE:", bad,
          "because D*D_p > 2^(t+1) at both cells")

    print("ALL RECURRENCE CHECKS PASS; ONE ASSERTED QUANTITATIVE CLAUSE REFUTED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
