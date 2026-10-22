"""Exact width certificate used after the proof reduces to 1 <= K < 8192.

For each K, build 3**K, its first positive binary cell, and its exact
width. The universal assertion is 2**A < 2048*(2**A-3**K). Monotonicity
in A, proved in ../uniform_closure.md, covers every larger positive cell.
No floating point, random input, cached receipt or output file is used.
Run through main.py, or execute this file from the repository root.
"""

from tools import Checker, evidence_parser


def width_certificate(bound):
    """Return the first failing K and the exact maximum over all 8191 cells."""
    three_power = 1
    maximum_num, maximum_den, maximum_k, maximum_a = 0, 1, 0, 0
    failure = None
    for k in range(1, 8192):
        three_power *= 3
        a = three_power.bit_length()
        two_power = 1 << a
        delta = two_power - three_power
        if not ((two_power >> 1) < three_power < two_power):
            raise ArithmeticError(f"first positive cell construction failed: K={k}, A={a}")
        if two_power >= bound * delta and failure is None:
            failure = k
        if two_power * maximum_den > maximum_num * delta:
            maximum_num, maximum_den = two_power, delta
            maximum_k, maximum_a = k, a
    return failure, (maximum_num, maximum_den, maximum_k, maximum_a)


def check_uniform_width(checker):
    """Check the full finite certificate and a false-bound mutation."""
    failure, (num, den, k, a) = width_certificate(2048)
    checker.check("all 8191 first positive cells have width < 2^11", failure is None)
    checker.check("maximum first positive cell is (K,A)=(7621,12079)", (k, a) == (7621, 12079))
    checker.check("maximum width exceeds 2^10", num > 1024 * den)
    checker.check("maximum width is below 2^11", num < 2048 * den)
    mutation, _ = width_certificate(2)
    checker.check("false bound B<2 is rejected by the same routine at K=1", mutation == 1)
    print(f"FINITE WIDTH CERTIFICATE: 8191 cells; maximum at K={k}, A={a}; 2^10 < B < 2^11")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_uniform_width(checker)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
