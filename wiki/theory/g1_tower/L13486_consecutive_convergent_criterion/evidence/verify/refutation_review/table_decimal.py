"""Grader's check of the table in "Size of the condition" of L13486.

Route: the display of proof Section 7 is transcribed term by term, without
algebraic rearrangement, and evaluated in decimal arithmetic at 80
significant digits (Python's decimal module, correctly rounded ln) at EVERY
degree m = 1..floor((M-1)/2) for all eight tabulated depths, d = 20
included. This differs from the author's route (arb balls at 256 bits,
pairwise (m, m+1) scan) and from the reviewer's (rearranged integer
comparison by bit length, plus a concavity shortcut at d = 20).

    margin(m) = d log2(3) m
                - [ B + g (2m+1) + 1 + 1/100 + ht(m) + 1/100 ],
    B = 3M + 2,  g = d log2 3 - a - 1/2,  ht(m) = 1 + (m/2) log2 m + (m+1).

A row's "least degree" is read as the card defines it: the least m with
2m+3 <= M from which margin > 0 at every degree up to floor((M-1)/2); the
card also says the margin fails at the degree just below. The smallest
|margin| met is printed, to show that 80 digits decide every sign with room.
"""

from decimal import Decimal, getcontext

getcontext().prec = 80
LN2 = Decimal(2).ln()
LOG2_3 = Decimal(3).ln() / LN2
CARD = {10: None, 11: 10, 12: 16, 13: 31, 14: 52, 15: 104, 16: 183, 20: 2376}


def depth_a(d: int) -> int:
    """Return a = floor(d log2 3) - 2, by decimal and checked by integers."""
    a_dec = int((d * LOG2_3).to_integral_value(rounding="ROUND_FLOOR")) - 2
    a_int = (3**d).bit_length() - 1 - 2
    assert a_dec == a_int and 2 ** (a_int + 2) < 3**d < 2 ** (a_int + 3)
    return a_int


def margin(d: int, m: int) -> Decimal:
    """Return the Section 7 margin at degree m, contact 2m + 1."""
    a = depth_a(d)
    big_m = 2 ** (d - 6)
    big_b = 3 * big_m + 2
    g = d * LOG2_3 - a - Decimal(1) / 2
    log_term = Decimal(m) / 2 * (Decimal(m).ln() / LN2)
    ht = 1 + log_term + (m + 1)
    rhs = big_b + g * (2 * m + 1) + 1 + Decimal(1) / 100 + ht + Decimal(1) / 100
    return d * LOG2_3 * m - rhs


def main() -> int:
    bad = 0
    for d, card in CARD.items():
        big_m = 2 ** (d - 6)
        top = (big_m - 1) // 2
        values = {m: margin(d, m) for m in range(1, top + 1)}
        smallest = min(abs(v) for v in values.values())
        least = None
        for m in range(1, top + 1):
            if 2 * m + 3 <= big_m and all(values[j] > 0 for j in range(m, top + 1)):
                least = m
                break
        below_fails = least is None or least == 1 or values[least - 1] < 0
        positive = [m for m, v in values.items() if v > 0]
        interval = not positive or positive == list(range(positive[0], positive[-1] + 1))
        ok = least == card and below_fails
        bad += not ok
        edge = ""
        if least is not None:
            edge = (f"; margin({least - 1}) = {values[least - 1]:.4f}, "
                    f"margin({least}) = {values[least]:.4f}")
        print(f"d={d} M={big_m} a={depth_a(d)} top={top}: least degree {least} "
              f"(card {card}){edge}; margin(top) = {values[top]:.4f}; "
              f"positive degrees {positive[0] if positive else None}..{positive[-1] if positive else None}, "
              f"an interval: {interval}; smallest |margin| {smallest:.3e}; agrees: {ok}")
    print("TABLE AGREES" if bad == 0 else f"TABLE DISAGREES in {bad} rows")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
