"""Independent exact recomputation of the 'Size of the condition' table of L13486.

Route: exact integer comparison (no logarithms, no ball arithmetic) plus a
concavity argument, instead of evaluating every degree in ball arithmetic.

Section 7 of the proof reduces (A) at N = 2m+1, for a plateau of M = 2^(d-6)
blocks with Delta = 1, rho = 1/2 and entering value below 2^B, B = 3M + 2, to

    d log2(3) m > B + g (2m+1) + 1 + 1/100 + ht(m) + 1/100,
    g = d log2 3 - a - 1/2,  ht(m) = 1 + (m/2) log2 m + (m+1).

Expanding, margin(m) = (a + 1/2)(2m+1) - B - m - 151/50 - d (m+1) log2 3
- (m/2) log2 m, and margin(m) > 0 exactly when

    3^(100 d (m+1)) * m^(50 m) < 2^X,
    X = 50 (2a+1)(2m+1) - 100 B - 100 m - 302   (an integer),

which is decided by a bit length. margin is concave in m (second derivative
-1/(2 m ln 2) < 0), so its positive set is an interval of degrees. Hence
'holds at every degree from m0 up to top = floor((M-1)/2), fails at m0 - 1'
follows from exact decisions at m0 - 1, m0 and top alone; for d <= 16 every
degree is also decided exactly, as a cross-check of the concavity shortcut.
"""

from flint import fmpz

CARD = {10: None, 11: 10, 12: 16, 13: 31, 14: 52, 15: 104, 16: 183, 20: 2376}


def depth_params(d):
    """Return a = floor(d log2 3) - 2, decided exactly from 3^d."""
    return (3**d).bit_length() - 1 - 2


def holds(d, m):
    """Decide exactly whether margin(m) > 0 (it is never 0)."""
    a = depth_params(d)
    big_m = 1 << (d - 6)
    big_b = 3 * big_m + 2
    x = 50 * (2 * a + 1) * (2 * m + 1) - 100 * big_b - 100 * m - 302
    if x <= 0:
        return False
    y = fmpz(3) ** (100 * d * (m + 1)) * fmpz(m) ** (50 * m)
    # y is never a power of 2 (it has the factor 3), so y < 2^x iff bits <= x
    return y.bit_length() <= x


def least_degree_bruteforce(d):
    """Least m with 2m+3 <= M such that every degree m..top holds, or None."""
    big_m = 1 << (d - 6)
    top = (big_m - 1) // 2
    status = {m: holds(d, m) for m in range(1, top + 1)}
    best = None
    for m in range(top - 1, 0, -1):  # 2m + 3 <= M  <=>  m <= top - 1 for even M
        if all(status[j] for j in range(m, top + 1)):
            best = m
        else:
            break
    return best, status


def main():
    bad = 0
    for d, card in CARD.items():
        big_m = 1 << (d - 6)
        top = (big_m - 1) // 2
        if card is None:
            # 'none': the degree top - 1 (the largest allowed start) already fails
            # or the top fails; either way no admissible start exists
            verdict = (not holds(d, top - 1)) or (not holds(d, top))
            shortcut = None if verdict else "?"
            print(f"d={d} M={big_m} top={top}: margin(top-1)>0? {holds(d, top - 1)}, "
                  f"margin(top)>0? {holds(d, top)} -> least degree {shortcut}")
            ok = verdict
        else:
            m0 = card
            h_below, h_m0, h_top = holds(d, m0 - 1), holds(d, m0), holds(d, top)
            admissible = 2 * m0 + 3 <= big_m
            ok = admissible and (not h_below) and h_m0 and h_top
            print(f"d={d} M={big_m} top={top}: card {m0}; 2m0+3<=M {admissible}; "
                  f"holds(m0-1)={h_below} holds(m0)={h_m0} holds(top)={h_top}")
        if d <= 16:
            brute, status = least_degree_bruteforce(d)
            positive = [m for m, s in status.items() if s]
            interval = positive == list(range(positive[0], positive[-1] + 1)) if positive else True
            print(f"    brute force over all {top} degrees: least degree {brute}; "
                  f"positive set is an interval: {interval}")
            ok = ok and brute == card and interval
        print(f"    agrees with the card: {ok}")
        bad += not ok
    print("TABLE AGREES" if bad == 0 else f"TABLE DISAGREES in {bad} rows")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
