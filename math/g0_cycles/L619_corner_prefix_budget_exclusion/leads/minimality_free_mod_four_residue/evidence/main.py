"""Exact checks for the minimality-free corner-window mod-4 residue.

What this checks (exact integer/fraction arithmetic, stdlib only):

1. The cap inequality on the row's literal corner constants:
   2 t_0 > 3 (D + 1), hence (D + 1)/t_0 < 2/3 exactly.
2. Parity mechanics on every odd x < 2^20 under the shortcut map
   T(x) = (3x+1)/2 (x odd), x/2 (x even):
   - odd x == 1 (mod 4): T(x) is even, and the length-2 prefix budget
     B_2 = sum over even times i < 2 of 2^i/3^{f_i} equals exactly 2/3;
   - odd x == 3 (mod 4): T(x) is odd, and B_2 = 0.
3. The contradiction arithmetic as exact fractions:
   B_2 = 2/3 > (D + 1)/t_0.

Exit 0 iff every check passes. Runtime: < 1 s.
"""

from fractions import Fraction

# the row's literal corner constants
T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
D = XSTAR - T0
assert D == 5998557454460927500060


def collatz_t(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def prefix_budget(x, k):
    """B_k = sum_{i<k, x_i even} 2^i / 3^{f_i}, f_i = odd steps before i."""
    total = Fraction(0)
    f = 0
    for i in range(k):
        if x % 2 == 0:
            total += Fraction(2**i, 3**f)
        else:
            f += 1
        x = collatz_t(x)
    return total


def main():
    # 1. the exact cap inequality
    lhs, rhs = 2 * T0, 3 * (D + 1)
    assert lhs == 22470003382186042514602
    assert rhs == 17995672363382782500183
    assert lhs > rhs
    assert Fraction(D + 1, T0) < Fraction(2, 3)
    print(f"CAP_INEQUALITY PASS 2*t0 = {lhs} > {rhs} = 3*(D+1)")

    # 2. parity mechanics on every odd x < 2^20
    n_one, n_three = 0, 0
    for x in range(1, 2**20, 2):
        if x % 4 == 1:
            assert collatz_t(x) % 2 == 0, x
            assert prefix_budget(x, 2) == Fraction(2, 3), x
            n_one += 1
        else:
            assert collatz_t(x) % 2 == 1, x
            assert prefix_budget(x, 2) == 0, x
            n_three += 1
    print(f"PARITY_MECHANICS PASS odd x < 2^20: "
          f"{n_one} with x==1 mod 4 (B_2 = 2/3), "
          f"{n_three} with x==3 mod 4 (B_2 = 0)")

    # 3. the contradiction as exact fractions
    assert Fraction(2, 3) > Fraction(D + 1, T0)
    print("CONTRADICTION PASS B_2 = 2/3 > (D+1)/t0 — an x == 1 (mod 4) "
          "window element cannot close at the cell under clause (i) at k = 2")

    print("RESULT: PASS (3/3 checks)")


if __name__ == "__main__":
    main()
