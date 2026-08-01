#!/usr/bin/env python3
"""Closed-form sufficiency check and counterexample to DECAY necessity."""

from fractions import Fraction


def theta(j: int) -> int:
    return (100000 * j + 150658 - 1) // 150658


def geometric_first_moment(x: Fraction, G: int) -> Fraction:
    # sum_{g>=G} g*x^g = x^G * (G-(G-1)x)/(1-x)^2.
    return x**G * (G - (G - 1) * x) / (1 - x) ** 2


def spike_count(j: int) -> int:
    return (1 << j) // j**5


def main() -> None:
    # Exact rational upper bracket: 2^(-7839/100000) < 19/20.
    assert 19**100000 * 2**7839 > 20**100000
    x_upper = Fraction(19, 20)
    for j in (1000, 5000, 20000, 100000):
        G = theta(j) + 1
        upper = geometric_first_moment(x_upper, G)
        assert upper * j**3 < 1
        scaled = upper * j**3
        print(
            f"j={j} closed_form_rational_upper_times_j3<1:PASS "
            f"(binary exponent <= {scaled.numerator.bit_length()-scaled.denominator.bit_length()})"
        )

    # The asserted equivalence is false as a deduction from the target sum.
    # Put all mass at g=j^2: N_j(j^2)=floor(2^j/j^5).  Then
    # sum_g g*N_j(g) <= 2^j/j^3, yet for every c>0, eventually
    # j-c*j^2<0 while N_j(j^2)>=1, contradicting N<=2^(j-cg).
    for denominator in (1, 2, 5, 10, 100, 1000):
        # c=1/denominator; choose an explicit large j with both facts exact.
        j = max(64, denominator + 1)
        while spike_count(j) < 1:
            j += 1
        g = j * j
        n = spike_count(j)
        assert g > theta(j)
        assert g * n <= Fraction(1 << j, j**3)
        assert denominator * j - g < 0  # exponent j-g/denominator < 0
        assert n >= 1
        print(f"countermodel c=1/{denominator}: j={j} g={g} N={n} closes_sum_but_breaks_DECAY")

    # Negative control: moving the spike mass above floor(2^j/j^5) is caught.
    j = 64
    g = j * j
    mutated = spike_count(j) + 1
    assert g * mutated > Fraction(1 << j, j**3)
    print("negative_control=REJECTED (spike count +1 breaks target)")
    print("SUFFICIENCY SURVIVES; CLAIMED NECESSITY/EQUIVALENCE REFUTED")


if __name__ == "__main__":
    main()
