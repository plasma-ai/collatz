#!/usr/bin/env python3
"""L415 (iii) evidence: the standard-model valuation law.

Checks, with exact integer arithmetic over an exhaustive range:

  C1  v2(3^N + 1) == 2 for every odd N in range.
  C2  v2(3^N + 1) == 1 for every even N in range.
  C3  the mod-8 mechanism: 3^N == 3 (mod 8) for N odd,
      3^N == 1 (mod 8) for N even.

The law bounds v2(3^N + 1) by 2 in the standard model; a model
with these valuations cofinal in its own order (clause (i)'s
deviant-exponential construction) is therefore non-elementary.

Range: N = 1..40000 by default (under a second); --quick reduces it to
N = 1..4000. --full is accepted and runs the default.
Exit 0 iff all checks pass.
"""

import sys


def v2(n):
    return (n & -n).bit_length() - 1


def main():
    top = 4000 if "--quick" in sys.argv[1:] else 40000
    fails = []
    p = 1
    for n in range(1, top + 1):
        p *= 3
        val = v2(p + 1)
        want = 2 if n % 2 else 1
        if val != want:
            fails.append(f"C{1 if n % 2 else 2} law: N={n} v2(3^N+1)={val} != {want}")
        if p % 8 != (3 if n % 2 else 1):
            fails.append(f"C3 mod 8: N={n} 3^N mod 8 = {p % 8}")
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          f": valuation law C1-C3 over N = 1..{top}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
