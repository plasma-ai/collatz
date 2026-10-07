#!/usr/bin/env python3
"""L125 evidence: exact rung-lattice arithmetic.

Checks, with exact big integers:

  C1  D(k) = min_n |2^n - 3^k| for k = 1..16: the minimum over the
      band of n within 4 of the bit length of 3^k (the two integers
      around k log2 3 plus a guard band), the search the rungs of C2
      use, equals the direct minimization over all n up to twice
      that bit length plus one. The minimizer is not always the nearest
      integer round(k log2 3): at k = 6 it is n = 9, not 10, and at
      k = 1 the values at n = 1 and n = 2 tie; C1 does not test it.
  C2  the three named rungs: n*(971) = 1539 with |2^n* - 3^k| of
      bit-length 1530; n*(15601) = 24727, bit-length 24712;
      n*(190537) = 301994, bit-length 301971.

Runtime seconds (the k = 190537 power is a ~3e5-bit integer).
Exit 0 iff both checks pass.
"""

import sys


def nstar_and_bits(k):
    p3 = 3 ** k
    top = p3.bit_length()
    best = min(range(max(1, top - 4), top + 5),
               key=lambda m: abs((1 << m) - p3))
    return best, abs((1 << best) - p3)


def main():
    fails = []
    for k in range(1, 17):
        p3 = 3 ** k
        best, d = nstar_and_bits(k)
        brute = min(abs((1 << m) - p3) for m in range(1, 2 * p3.bit_length() + 2))
        if d != brute:
            fails.append(f"C1: k={k} band minimum {d} != brute minimum {brute}")
    for k, n_want, bits_want in [(971, 1539, 1530),
                                 (15601, 24727, 24712),
                                 (190537, 301994, 301971)]:
        best, d = nstar_and_bits(k)
        if (best, d.bit_length()) != (n_want, bits_want):
            fails.append(f"C2: k={k} got (n*={best}, bits={d.bit_length()}), "
                         f"want ({n_want}, {bits_want})")
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") + ": rung arithmetic C1-C2")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
