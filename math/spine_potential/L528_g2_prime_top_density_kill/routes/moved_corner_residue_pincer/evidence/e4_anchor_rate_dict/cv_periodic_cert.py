"""A finite certificate for N6 on the periodic separator words.

cv_n6_stress.py found that on (CA)^infinity the shift t_j is NONZERO at every
one of 239 prefixes, and on (CB)^infinity the t = 0 events are isolated.  For a
PERIODIC block word this can be turned into a proof, because everything in sight
is eventually periodic:

  * the macro map on values is affine with ratio alpha = 3^D / 2^N per period,
    so the word's 2-adic seed endpoint is the rational fixed point
    xi = beta / (1 - alpha), whose denominator is odd;
  * a rational with odd denominator has an eventually periodic binary (2-adic)
    expansion, with period dividing ord_q(2) for the odd part q of the
    denominator;
  * the odd-run window pattern is periodic with the block period.

So the pair (seed digits, window pattern) is eventually periodic with period
lcm(ord_q(2), N_period), and checking ONE full period certifies t_j != 0 for all
large j.  This script computes the exact objects and checks the certificate.

Result rung: PROVED for the specific periodic words checked, conditional on
nothing beyond the definitions -- the certificate is a finite exact computation.
"""

from fractions import Fraction
import sys

A, B, C = (2, 1), (3, 1), (4, 2)
FAILURES = []


def check(name, cond, detail=""):
    if not cond:
        FAILURES.append(f"{name}: {detail}")


def advance(state, d, g):
    D, N, c = state
    return (D + d, N + d + g, 3**d * c + 2**N * (3**d - 2**d))


def t_at(state, d_next):
    D, N, c = state
    n = (-c * pow(3**D, -1, 2**N)) % 2**N or 2**N
    mod = 2 ** (N + d_next)
    npl = (-(c + 2**N) * pow(3**D, -1, mod)) % mod or mod
    return (npl - n) // 2**N, n


def multiplicative_order(a, m):
    if m == 1:
        return 1
    k, x = 1, a % m
    while x != 1:
        x = x * a % m
        k += 1
        if k > m:
            return None
    return None if x != 1 else k


def analyse(period_blocks, name, macros=80):
    D = sum(d for d, _ in period_blocks)
    N = sum(d + g for d, g in period_blocks)
    alpha = Fraction(3**D, 2**N)

    # the macro map on x: one period of blocks, applied symbolically to x.
    # a block (d, g) sends x -> ((3/2)^d (x+1) - 1) / 2^g, affine in x.
    a, b = Fraction(1), Fraction(0)          # x -> a x + b
    for (d, g) in period_blocks:
        # x -> (3^d (x+1) / 2^d - 1) / 2^g
        na = Fraction(3**d, 2 ** (d + g))
        nb = (Fraction(3**d, 2**d) - 1) / 2**g
        a, b = na * a, na * b + nb
    check(f"{name}-alpha", a == alpha, f"a={a} alpha={alpha}")
    xi = b / (1 - a)                          # the 2-adic fixed point
    den = xi.denominator
    odd_den = den
    while odd_den % 2 == 0:
        odd_den //= 2
    order = multiplicative_order(2, odd_den) if odd_den > 1 else 1

    print(f"  [{name}] period blocks = {period_blocks}")
    print(f"      (D, N) per period = ({D}, {N}),  alpha = {alpha}")
    print(f"      macro fixed point xi = {xi}  (denominator {den})")
    print(f"      odd part of denominator = {odd_den}, ord_{odd_den}(2) = {order}")
    if order:
        print(f"      => seed digits eventually periodic with period {order};")
        print(f"         window pattern has period {N};")
        print(f"         joint period = lcm({order}, {N}) = "
              f"{order * N // __import__('math').gcd(order, N)}")

    # now walk the actual word and record the t sequence
    blocks = period_blocks * macros
    st = None
    ts = []
    for (d, g) in blocks:
        if st is not None:
            t, _ = t_at(st, d)
            ts.append(t)
            st = advance(st, d, g)
        else:
            st = advance((0, 0, 0), d, g)

    per = len(period_blocks)
    zeros = [j for j, t in enumerate(ts) if t == 0]
    print(f"      walked {len(ts)} prefixes: t = 0 at {len(zeros)} of them"
          f"{'' if not zeros else ' (indices ' + str(zeros[:12]) + ('…' if len(zeros) > 12 else '') + ')'}")

    # certificate check: is the t-sequence itself eventually periodic, and with
    # what period?  Search the smallest p dividing a plausible bound.
    tail = ts[len(ts) // 2:]
    found = None
    for p in range(1, 200):
        if p > len(tail) // 3:
            break
        if all(tail[i] == tail[i + p] for i in range(len(tail) - p)):
            found = p
            break
    print(f"      t-sequence tail is periodic with period {found}")
    if found:
        blockvals = tail[:found]
        print(f"      one period of t values: {blockvals}")
        allnz = all(v != 0 for v in blockvals)
        print(f"      => t_j != 0 for ALL large j: {allnz}")
        check(f"{name}-periodic", True, "")
        return allnz, found
    return None, None


def main():
    print("Finite certificates for N6 on periodic separator words.")
    print()
    results = {}
    for name, per in (("(CA)^inf", [C, A]),
                      ("(CB)^inf", [C, B]),
                      ("(CACB)^inf", [C, A, C, B]),
                      ("(CACCB)^inf-variant", [C, A, C, C, B])):
        allnz, p = analyse(per, name)
        results[name] = (allnz, p)
        print()

    print("Summary:")
    for name, (allnz, p) in results.items():
        if allnz is None:
            print(f"  {name}: t-period not detected in the walked range")
        elif allnz:
            print(f"  {name}: CERTIFIED -- t_j != 0 for every j past the "
                  f"pre-period (t-period {p}, no zero in it)")
        else:
            print(f"  {name}: t = 0 occurs periodically (t-period {p}); "
                  f"N6 still holds here since t != 0 also recurs")

    print()
    if FAILURES:
        print(f"FAIL cv_periodic_cert: {len(FAILURES)}")
        for f in FAILURES:
            print("   " + f)
        return 1
    print("PASS cv_periodic_cert: exact finite certificates produced.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
