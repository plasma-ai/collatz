#!/usr/bin/env python3
"""Independent exact-arithmetic reproduction and boundary attacks for lot (a)."""

from __future__ import annotations

from fractions import Fraction

BOUND = 343_000_000
HEAD = Fraction(405, 2)
TAIL_START = 29
TAIL_STOP = 5_000  # explicit finite forward recurrence bound


def require(name: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(name)
    print(f"[PASS] {name}")


def exponent_boundary() -> int:
    """Find the first q by successive Fraction multiplication, not pow()."""
    a = Fraction(10**20, 9**9 * 11**11)
    power = Fraction(1)
    first = -1
    for q in range(1, 201):  # exhaustive stated search interval
        power *= a
        if first < 0 and power <= Fraction(1, 2**20):
            first = q
    require("q=139 is the first passing integer in 1..200", first == 139)
    return first


def forward_tail_enclosure(r: Fraction) -> tuple[Fraction, Fraction]:
    """Enclose sum_{j>=29} j(j+1)r^j by recurrence plus ratio remainder."""
    term = Fraction(TAIL_START * (TAIL_START + 1)) * r**TAIL_START
    partial = term
    for j in range(TAIL_START, TAIL_STOP):
        # t_(j+1)/t_j = r (j+2)/j.
        term *= r * Fraction(j + 2, j)
        partial += term
    next_term = term * r * Fraction(TAIL_STOP + 2, TAIL_STOP)
    # Every ratio after next_term is at most this exact q < 1.
    ratio_cap = r * Fraction(TAIL_STOP + 3, TAIL_STOP + 1)
    require(f"ratio cap is < 1 for r={r}", ratio_cap < 1)
    remainder_upper = next_term / (1 - ratio_cap)
    return partial, partial + remainder_upper


def total_enclosure(r: Fraction) -> tuple[Fraction, Fraction]:
    lo, hi = forward_tail_enclosure(r)
    return HEAD + 8 * lo, HEAD + 8 * hi


def decimal_floor(x: Fraction, places: int = 6) -> str:
    scale = 10**places
    digits = x.numerator * scale // x.denominator
    return f"{digits // scale}.{digits % scale:0{places}d}"


def moment_ratio_certificate(m: int) -> None:
    """Check the explicit general ratio certificate at J=279(m+1)."""
    require("moment parameter is nonnegative", m >= 0)
    r = Fraction(277, 278)
    j = 279 * (m + 1)
    ratio = r * Fraction(j + 1, j) ** m * Fraction(j + 2, j + 1)
    require(f"moment m={m} has eventual ratio < 1 at J={j}", ratio < 1)


def main() -> None:
    require("head sum is 405/2", sum(Fraction(j, 2) for j in range(2, 29)) == HEAD)
    exponent_boundary()

    sharp_r = Fraction(277, 278)
    sharp_lo, sharp_hi = total_enclosure(sharp_r)
    require("sharp-route forward upper enclosure is below 343000000", sharp_hi < BOUND)
    print(
        "  sharp enclosure (decimal floors): "
        f"{decimal_floor(sharp_lo)} <= total <= {decimal_floor(sharp_hi)}"
    )

    # A one-notch-looser bracket exhibits that the displayed constant is
    # sensitive to the rational majorant; its finite partial sum already fails.
    loose_lo, _ = total_enclosure(Fraction(278, 279))
    require("looser 278/279 bracket finite lower sum exceeds 343000000", loose_lo > BOUND)

    # The conservative q=140 route was not recomputed in the pinned proof.
    # This independent repair shows that 277/278 remains a valid majorant, so
    # the numerical statement can be salvaged only after adding/restating it.
    require("conservative q=140 also admits 277/278", 2 * 277**140 >= 278**140)
    conservative_lo, conservative_hi = total_enclosure(sharp_r)
    require("recomputed conservative enclosure is below 343000000", conservative_hi < BOUND)
    require("same bracket gives same recomputed enclosure", (conservative_lo, conservative_hi) == (sharp_lo, sharp_hi))

    for m in (0, 1, 2, 5, 100, 10_000):
        moment_ratio_certificate(m)
    print("PASS: independent repeated-power and forward-recurrence audit complete")


if __name__ == "__main__":
    main()
