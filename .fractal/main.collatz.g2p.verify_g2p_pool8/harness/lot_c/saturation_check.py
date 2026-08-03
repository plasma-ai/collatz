#!/usr/bin/env python3
"""Exact all-j saturation scan and audit of Finding (D)'s inference."""


def theta(j: int) -> int:
    return (100000 * j + 150658 - 1) // 150658


def first_saturated_gap(j: int) -> int:
    lo, hi = 0, j
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if 3**mid >= (1 << j):
            hi = mid
        else:
            lo = mid
    return hi


def main() -> None:
    # This single integer inequality proves 1.50658 < log_2(3).
    assert 3**100000 > 2**150658

    power3 = 1
    old_g = 0
    for j in range(2, 100001):
        g = theta(j)
        while old_g < g:
            power3 *= 3
            old_g += 1
        assert power3 >= (1 << j)
    print("saturation_scan=PASS j=2..100000 (integer recurrence, no logarithms)")

    for j, th, e_minus_j, filed_crossing in (
        (1000, 664, 52, 631),
        (10000, 6638, 520, 6310),
        (100000, 66376, 5203, 63094),
    ):
        assert theta(j) == th
        e = (3**th).bit_length() - 1
        assert e - j == e_minus_j
        crossing = first_saturated_gap(j)
        assert 3 ** (crossing - 1) < (1 << j) <= 3**crossing
        if crossing == filed_crossing:
            disposition = "PASS"
        else:
            disposition = f"FILED_CELL_REFUTED({filed_crossing}->{crossing})"
        print(f"j={j} theta={th} E0-j={e-j} crossing={crossing}:{disposition}")

    # Saturation makes the exits-per-word factor constant 2.  It says nothing
    # about monotonicity of the admissible-word count A(g).  This explicit
    # admissible nonnegative count profile makes 2*A(g) decrease.
    A = {10: 7, 11: 3, 12: 0}
    assert 2 * A[10] > 2 * A[11] > 2 * A[12]
    print("logical_negative_control: constant exit cap does NOT imply a nondecreasing word census")
    print("SATURATION FACT SURVIVES; UNIVERSAL ANY-WORD-CENSUS CONCLUSION UNPROVED")


if __name__ == "__main__":
    main()
