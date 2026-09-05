#!/usr/bin/env python3
"""Evidence for L25 (reaching-one equivalence across C, T, Syr).

What this checks
----------------
1. Step-fusing identities, exhaustively for n <= BOUND:
   T(n) = C(n) for even n; T(n) = C(C(n)) for odd n;
   T^i(n) = (3n+1)/2^i for odd n and 1 <= i <= v(n) (even for
   i < v(n), odd at i = v(n)); Syr(n) = T^{v(n)}(n) for odd n;
   odd(n) = T^{v2(n)}(n).
2. The (ii)=>(iii) induction micro-claim, for odd n <= BOUND:
   (3n+1)/2^i != 1 for every i < v(n).
3. Three-way reach-1 witness for n <= BOUND: every n reaches 1 under
   each of C, T, and Syr (on odd(n)) within the horizon. A verdict is
   True or UNKNOWN (horizon exhaustion), never False, so pointwise
   agreement is exactly the absence of UNKNOWNs, and any UNKNOWN
   fails the check honestly.

Exact integer arithmetic only. Deterministic. Exit 0 iff all pass.
BOUND = 200000 (default = full), 20000 (--quick).

Runtime: ~4 s (full), ~0.4 s (--quick).
"""

import sys


def v2(n):
    """Exact 2-adic valuation of n >= 1."""
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def syr(n):
    """Syracuse step on odd n: ((3n+1)/2^v, v)."""
    m = 3 * n + 1
    v = v2(m)
    return m >> v, v


def odd_part(n):
    return n >> v2(n)


def reaches_one(n, step, horizon):
    """True/False/None(=UNKNOWN) for '1 on the orbit of n'."""
    x = n
    for _ in range(horizon):
        if x == 1:
            return True
        x = step(x)
    return True if x == 1 else None


def check_fusing(bound):
    for n in range(1, bound + 1):
        if n % 2 == 0:
            if T(n) != C(n):
                print(f"fusing: T != C at even {n}")
                return False
        else:
            if T(n) != C(C(n)):
                print(f"fusing: T != C.C at odd {n}")
                return False
            m, v = syr(n)
            x = n
            for i in range(1, v + 1):
                x = T(x)
                if x != (3 * n + 1) >> i:
                    print(f"fusing: T^{i} != (3n+1)/2^{i} at odd {n}")
                    return False
                if (x % 2 == 0) != (i < v):
                    print(f"fusing: parity of (3n+1)/2^{i} wrong at {n}")
                    return False
            if x != m:
                print(f"fusing: Syr != T^v at odd {n}")
                return False
        x, w = n, v2(n)
        for _ in range(w):
            x = T(x)
        if x != odd_part(n):
            print(f"fusing: odd(n) != T^v2(n) at {n}")
            return False
    print(f"fusing identities: OK for all n <= {bound}")
    return True


def check_microclaim(bound):
    for n in range(1, bound + 1, 2):
        m = 3 * n + 1
        v = v2(m)
        for i in range(v):
            if m >> i == 1:
                print(f"micro-claim: (3n+1)/2^{i} = 1 at odd {n}, i < v")
                return False
    print(f"(ii)=>(iii) micro-claim: OK for odd n <= {bound}")
    return True


def check_agreement(bound, horizon=5000):
    # a verdict is True or None (UNKNOWN), never False, so pointwise
    # agreement of the three verdicts is exactly: no UNKNOWN anywhere
    unknown = 0
    for n in range(1, bound + 1):
        a = reaches_one(n, C, horizon)
        b = reaches_one(n, T, horizon)
        c = reaches_one(odd_part(n), lambda x: syr(x)[0], horizon)
        if None in (a, b, c):
            unknown += 1
    if unknown:
        print(f"reach-1 witness: {unknown} UNKNOWN horizon cases -- "
              f"inconclusive")
        return False
    print(f"reach-1 witness: all three maps reach 1 for n <= {bound} "
          f"(UNKNOWN cases: 0)")
    return True


def main():
    bound = 20000 if "--quick" in sys.argv else 200000
    ok = check_fusing(bound)
    ok = check_microclaim(bound) and ok
    ok = check_agreement(bound) and ok
    print("L25 evidence:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
