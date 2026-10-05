#!/usr/bin/env python3
"""Independent exact verifier for subject 4 (DIV* density law, dimension ceiling,
THEOREM D formulas).

This file imports none of the author's evidence code.  R1's sharpness on w_FE
is decided by exact integer power comparisons (not float density tables), the
covering bound is re-proved as a two-step exact Fraction chain on an own grid,
the scheme admissibility criterion is reduced to the exact integer comparison
3^(3c+2l) < 2^(5l), and every printed constant is recomputed to 50 digits.

Baseline:
    python3 verify_density_law.py

Firing input (must exit nonzero):
    python3 verify_density_law.py --criterion-shift=1
"""

from __future__ import annotations

import argparse
from decimal import Decimal, getcontext
from fractions import Fraction
import math
import random


SEED = 44_527_106


def last_true(predicate) -> int:
    if not predicate(0):
        raise AssertionError("defining inequality already false at zero")
    lo, hi = 0, 1
    while predicate(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid
    return lo


def build_w_fe(max_q: int):
    """Own rebuild of w_FE from the pinned prose (all controls enumerating u)."""

    word: list[int] = []
    ends: list[int] = []
    n = 0
    power3 = 1
    for q in range(1, max_q + 1):
        d = 6 * q + 24
        for rank in range(1 << q):
            anchored = power3 * pow(3, d)
            base_exponent = n + d + 1

            def admissible(m: int) -> bool:
                return (anchored * pow(3, m)).bit_length() > base_exponent + 3 * m

            m = last_true(admissible)
            u = [(rank >> (q - 1 - j)) & 1 for j in range(q)]
            word.extend([1] * d)
            word.append(0)
            for bit in u + [0] * (m - q):
                word.extend((0, 1, 0) if bit else (1, 0, 0))
            n = len(word)
            power3 = anchored * pow(3, m)
            ends.append(n)
    return tuple(word), tuple(ends)


def r1_sharpness_check(max_q: int):
    """liminf O_N/N = log3 2 on w_FE, by exact integer comparisons only:
    3^{O_N} >= 2^N at every N (floor), 3^{O_N+1} < 2^{N+3} at block ends
    (upper contact), so O_N/N is >= log3 2 everywhere and < log3 2 + 3/N
    at infinitely many N."""

    word, ends = build_w_fe(max_q)
    power3, ones = 1, 0
    end_set = set(ends)
    contacts = 0
    for pos, letter in enumerate(word):
        if letter:
            power3 *= 3
            ones += 1
        if power3.bit_length() <= pos + 1:          # 3^{O} < 2^{N}: floor broken
            raise AssertionError(("floor-broken", pos))
        if pos + 1 in end_set:
            if 3 * power3 >= (1 << (pos + 4)):      # P >= 8/3 at a block end
                raise AssertionError(("band-top-broken", pos + 1))
            contacts += 1
    return len(word), contacts


def h_identity_check(trials: int, length: int):
    """H = P(1+S) equals the orbit recursion exactly (Fractions, own seeds)."""

    rng = random.Random(SEED)
    for trial in range(trials):
        w = [rng.randrange(2) for _ in range(length)]
        h = Fraction(1)
        power3, carry = 1, 0
        for pos, letter in enumerate(w):
            h = (3 * h + 1) / 2 if letter else h / 2
            if letter:
                carry = 3 * carry + (1 << pos)
                power3 *= 3
            n = pos + 1
            p = Fraction(power3, 1 << n)
            s = Fraction(carry, power3)
            if h != p * (1 + s):
                raise AssertionError(("height-forms", trial, pos))
            if h < p:                       # H >= P: the equality remark's step
                raise AssertionError(("H-below-P", trial, pos))
    return trials


def covering_bound_check():
    """Sum_{j>=m} C(N,j) <= rho^{-m} (1-rho)^{-(N-m)} as the exact two-step
    chain: bound each retained term's weight below by the smallest one, then
    close with the binomial identity.  Own grid, own rationals."""

    grid_n = (50, 137, 400, 803)
    rhos = (Fraction(16, 25), Fraction(7, 11), Fraction(458, 729), Fraction(13, 20))
    getcontext().prec = 60
    for rho in rhos:
        if not Fraction(1, 2) < rho < 1:
            raise AssertionError(("rho-fence", rho))
        for n in grid_n:
            m = -((-n * rho.numerator) // rho.denominator)  # ceil(rho*N)
            tail = sum(math.comb(n, j) for j in range(m, n + 1))
            weight_min = rho**m * (1 - rho) ** (n - m)
            # step 1: each retained term's weight is >= the smallest one
            total = sum(
                math.comb(n, j) * rho**j * (1 - rho) ** (n - j)
                for j in range(m, n + 1)
            )
            if not tail * weight_min <= total:
                raise AssertionError(("minorise", rho, n))
            # step 2: the full binomial identity caps the weighted sum by 1
            if not total <= 1:
                raise AssertionError(("binomial-cap", rho, n))
            if not tail <= 1 / weight_min:
                raise AssertionError(("covering-bound", rho, n))
            # per-letter rate stays below H(rho) + o(1), and approaches it
            rate = Decimal(tail).ln() / (n * Decimal(2).ln())
            rd = Decimal(rho.numerator) / Decimal(rho.denominator)
            h_rho = -(rd * rd.ln() + (1 - rd) * (1 - rd).ln()) / Decimal(2).ln()
            if not rate < h_rho + Decimal("0.02"):
                raise AssertionError(("rate", rho, n, rate, h_rho))
    return len(grid_n) * len(rhos)


def rounds_to(got: Decimal, printed: str) -> bool:
    places = len(printed.split(".")[1])
    return str(got.quantize(Decimal(1).scaleb(-places))) == printed


def constants_check():
    """Every printed constant recomputed to 50+ digits, plus exact algebra."""

    getcontext().prec = 60
    x = Decimal(3).ln() / Decimal(2).ln()
    lam = x - 1
    rho0 = 1 / x

    def h(p: Decimal) -> Decimal:
        return -(p * p.ln() + (1 - p) * (1 - p).ln()) / Decimal(2).ln()

    values = {
        "rho0": (rho0, "0.6309297535714574"),
        "H(rho0)": (h(rho0), "0.9499555271883306348"),
        "dimF": (lam / (2 * x), "0.184535123"),
        "rho*": ((5 - 2 * x) / (3 * x), "0.3848829"),
        "H(rho*)": (h((5 - 2 * x) / (3 * x)), "0.961418"),
        "dim-limit": (3 * h((5 - 2 * x) / (3 * x)) / 5, "0.576851"),
    }
    for name, (got, printed) in values.items():
        if not rounds_to(got, printed):
            raise AssertionError((name, str(got)[: len(printed) + 4], printed))
    # exact algebra: 1 - rho* x = 2 lam / 3, so the scheme dim limit is
    # lam H / (lam + 2 lam/3) = (3/5) H, and the anchor fraction is
    # (2 lam/3) / (2 lam/3 + lam) = 2/5.
    rho_star = (5 - 2 * x) / (3 * x)
    if abs((1 - rho_star * x) - 2 * lam / 3) > Decimal(10) ** -50:
        raise AssertionError("gamma-identity")
    if not h(rho0) < 1:
        raise AssertionError("ceiling-not-below-1")
    return len(values)


def theorem_d_sweep(criterion_shift: int):
    """Admissibility rho < rho* decided exactly: 3^(3c+2l) < 2^(5l).  Cross-
    checked against the 50-digit inequality; the named table rows verified."""

    getcontext().prec = 60
    x = Decimal(3).ln() / Decimal(2).ln()
    lam = x - 1
    rho_star = (5 - 2 * x) / (3 * x)
    admissible = {}
    for ell in range(3, 61):
        for c in range(1, ell):
            exact = 3 ** (3 * c + 2 * ell) < 1 << (5 * ell + criterion_shift)
            fifty_digit = Decimal(c) / Decimal(ell) < rho_star
            if exact != fifty_digit:
                raise AssertionError(("criterion-mismatch", ell, c, exact, fifty_digit))
            admissible[(ell, c)] = exact

    if not (admissible[(3, 1)] and admissible[(8, 3)] and admissible[(60, 23)]):
        raise AssertionError("table-row-inadmissible")
    if admissible.get((5, 2)):
        raise AssertionError(("near-miss-admitted", (5, 2)))

    rows = {}
    for ell, c in ((3, 1), (8, 3), (60, 23)):
        a_count = math.comb(ell - 1, c)
        gamma = ell - c * x
        floor_e = Decimal(a_count).ln() / (ell * Decimal(2).ln())
        dim = lam * (Decimal(a_count).ln() / Decimal(2).ln()) / (gamma + lam * ell)
        coeff = 3 - 2 * lam * ell / gamma
        if coeff <= 0:
            raise AssertionError(("coeff-negative", ell, c))
        bound = Decimal(5 * ell - 3) / coeff
        least_d = int(bound) + 1
        rows[(ell, c)] = (a_count, floor_e, dim, least_d)

    expected = {
        (3, 1): (2, "0.333333", "0.184535", 24),
        (8, 3): (35, "0.641160", "0.378613", 320),
        (60, 23): (math.comb(59, 23), "0.894650", "0.535441", 15819),
    }
    for key, (a_count, fl, dm, dd) in expected.items():
        got = rows[key]
        if got[0] != a_count or not rounds_to(got[1], fl) or not rounds_to(got[2], dm) or got[3] != dd:
            raise AssertionError(("table-row", key, got, (a_count, fl, dm, dd)))
    # the page displays |A(60,23)| as 1.44e16: check the rounding is faithful
    if round(math.comb(59, 23) / 10**14) != 144:
        raise AssertionError(("A-display", math.comb(59, 23)))
    return len(admissible), {k: (v[0], str(v[1])[:8], str(v[2])[:8], v[3]) for k, v in rows.items()}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--criterion-shift", type=int, default=0)
    args = parser.parse_args()
    word_len, contacts = r1_sharpness_check(9)
    trials = h_identity_check(30, 120)
    covering = covering_bound_check()
    constants = constants_check()
    pairs, rows = theorem_d_sweep(args.criterion_shift)
    print(
        "PASS density_law_disjoint "
        f"seed={SEED} wFE_length={word_len} band_contacts={contacts} "
        f"height_identity_trials={trials} covering_cells={covering} "
        f"constants={constants} sweep_pairs={pairs}"
    )
    print(f"TABLE_ROWS={rows}")
    print("CHECKS=5 FAILURES=0")


if __name__ == "__main__":
    main()
