"""Self-contained refutation certificate for the Zone-II factor-two counting
conjecture (S2) recorded in the zone_ii_statement lead, at rungs k = 5, 6, 7, 8.

S2 as posed:  for every k in {3,...,8}, every j in J_k, every
1 <= v <= floor(log2 D_k) and every 1 <= W <= rho_k,

    M_{k,j}(v,W) <= min(P_k, ceil(P_k W / 2^v)).

This script exhibits, at each of k = 5,6,7,8, one explicit odd unit x and one
(v, W) inside that domain with M_{k,j}(v,W) >= 2 > 1 = the bound.

The whole certificate needs only:
  * D_k = |2^{A_k} - 3^{K_k}| and its factorization (verified by multiplication
    and Miller-Rabin), hence phi(D_k) and P_k = ord_{D_k}(2) (verified by
    2^{P} = 1 and 2^{P/p} != 1 for every prime p | P);
  * rho_k = ceil(log2(D_k D_{k-1}));
  * the finite anchor-value set  {eta q 3^gamma}  and its mediant translate,
    q in Q_k with gcd(q, D_k) = 1, eta in {+-1}, 0 <= gamma < K_k;
  * three membership tests: x*2^{-1}, x, x*2 are each NOT of the form
    eta q 3^gamma 2^delta (mod D_k) with |delta| <= rho_k.

It needs NO discrete logarithm, NO coset enumeration, and no floating point.
Stdlib only.  Writes nothing.
"""

import sys
from math import gcd

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]

# factorizations of D_5..D_8, each verified below by multiplication + Miller-Rabin
FACTORS = {
    5: {39409: 1, 44110909: 1},
    6: {19: 1, 29: 1, 17021: 1, 44835377399: 1},
    7: {11: 1, 467: 1, 11979433: 1, 657030219467: 1},
    8: {7: 3, 30809: 1, 1765553: 1, 1009273943: 1,
        353617911534038093791: 1},
}

# the witness at each rung: the smallest odd unit that is off the anchor lattice
WITNESS = {5: 7, 6: 7, 7: 7, 8: 11}


def is_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor_int(n):
    """Trial-division factorization, for the small integer phi-cofactors."""
    fs, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            fs[d] = fs.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        fs[n] = fs.get(n, 0) + 1
    return fs


def conductor(k):
    a, c = SPINE[k]
    return abs(2 ** a - 3 ** c)


def primitive_constants(k):
    q = {1}
    for i in range(1, k):
        if conductor(i) > 1:
            q.add(conductor(i))
    for i in range(1, k + 1):
        e = abs(2 ** (SPINE[i][0] - SPINE[i - 1][0])
                - 3 ** (SPINE[i][1] - SPINE[i - 1][1]))
        if e > 1:
            q.add(e)
    return sorted(q)


def check_rung(k):
    A, K = SPINE[k]
    D = conductor(k)
    x = WITNESS[k]
    ok = True
    print("=" * 74)
    print(f"RUNG k={k}:  (A,K) = ({A},{K})")
    print(f"  D_k = |2^{A} - 3^{K}| = {D}   ({D.bit_length()} bits)")

    # --- 1. factorization, phi, and the exact multiplicative order of 2
    fs = FACTORS[k]
    prod = 1
    for p, e in fs.items():
        prod *= p ** e
    print(f"  claimed factorization {fs}")
    print(f"    product equals D_k: {prod == D}")
    ok &= prod == D
    allprime = all(is_prime(p) for p in fs)
    print(f"    every claimed factor is prime (Miller-Rabin): {allprime}")
    ok &= allprime
    phi = 1
    for p, e in fs.items():
        phi *= (p - 1) * p ** (e - 1)
    P = phi
    for p in factor_int(phi):
        while P % p == 0 and pow(2, P // p, D) == 1:
            P //= p
    print(f"  phi(D_k) = {phi}")
    print(f"  P_k = ord_{{D_k}}(2) = {P}")
    print(f"    2^P_k = 1 mod D_k: {pow(2, P, D) == 1}")
    minimal = all(pow(2, P // p, D) != 1 for p in factor_int(P))
    print(f"    minimal (2^(P/p) != 1 for every prime p | P_k): {minimal}")
    ok &= pow(2, P, D) == 1 and minimal
    print(f"    unit-quotient index [phi : P] = {phi // P}")

    # --- 2. rho_k, exactly as STATEMENT.md defines it
    r, target = 0, D * conductor(k - 1)
    while (1 << r) < target:
        r += 1
    print(f"  rho_k = ceil(log2(D_k D_(k-1))) = {r}"
          f"   [2^{r - 1} < D_k D_(k-1) <= 2^{r}:"
          f" {(1 << (r - 1)) < target <= (1 << r)}]")
    ok &= (1 << (r - 1)) < target <= (1 << r)

    # --- 3. the anchor value set, including the mediant translate
    Q = primitive_constants(k)
    Qu = [q for q in Q if gcd(q, D) == 1]
    step = (A - SPINE[k - 1][0], K - SPINE[k - 1][1])
    translate = step in SPINE[:k]
    anchors = set()
    for q in Qu:
        for eta in (1, -1):
            for gam in range(K):
                anchors.add((eta * q * pow(3, gam, D)) % D)
    print(f"  Q_k = {Q};  units {Qu};  nonunit exclusions"
          f" {[q for q in Q if gcd(q, D) != 1]}")
    print(f"  step vector {step} is an earlier spine rung: {translate}"
          f"  -> mediant translate {'INCLUDED' if translate else 'absent'}")
    if translate:
        shift = pow(pow(2, SPINE[k - 1][0], D), -1, D)      # offset - A_{k-1}
        anchors |= {(a * shift) % D for a in set(anchors)}
    print(f"  anchor residues: {len(anchors)}")

    # --- 4. Zone-I cover: anchor * 2^delta for |delta| <= rho_k
    inv2 = pow(2, -1, D)
    covered = set()
    for a in anchors:
        y = a
        for _ in range(r + 1):
            covered.add(y)
            y = (2 * y) % D
        y = a
        for _ in range(r + 1):
            covered.add(y)
            y = (y * inv2) % D
    print(f"  Zone-I residues (anchor * 2^delta, |delta| <= rho_k):"
          f" {len(covered)}")

    # --- 5. the witness is a v-bad chain head at the deepest possible v
    print(f"  WITNESS x = {x}")
    print(f"    x is odd: {x % 2 == 1};  gcd(x, D_k) = {gcd(x, D)}")
    ok &= x % 2 == 1 and gcd(x, D) == 1
    v = 0
    while x * (1 << (v + 1)) < D:
        v += 1
    vmax = D.bit_length() - 1
    print(f"    deepest threshold with 2^v x < D_k:  v = {v}"
          f"   [2^{v}*{x} = {x * (1 << v)} < D_k = {D}:"
          f" {x * (1 << v) < D}; 2^{v + 1}*{x} >= D_k:"
          f" {x * (1 << (v + 1)) >= D}]")
    print(f"    v is inside the stated range 1 <= v <= floor(log2 D_k)"
          f" = {vmax}: {1 <= v <= vmax}")
    ok &= x * (1 << v) < D and 1 <= v <= vmax

    # --- 6. three consecutive Zone-II offsets around the witness
    left, here, right = (x * inv2) % D, x % D, (2 * x) % D
    tests = [("x * 2^-1", left), ("x", here), ("x * 2", right)]
    for label, y in tests:
        print(f"    {label:<9} = {y}   in Zone-I cover:"
              f" {y in covered}")
        ok &= y not in covered
    all_zone2 = all(y not in covered for _, y in tests)
    print(f"    => offsets  l(x)-1, l(x), l(x)+1  are all Zone II:"
          f" {all_zone2}")

    # --- 7. the violated cell
    W = 2
    bound = min(P, -(-P * W // (1 << v)))
    print(f"  CELL (k={k}, v={v}, W={W}):   W is inside 1 <= W <= rho_k"
          f" = {r}: {1 <= W <= r}")
    print(f"    the two length-{W} windows containing l(x) are"
          f" [l(x)-1, l(x)] and [l(x), l(x)+1];")
    print(f"    both lie wholly in Zone II, and both contain the"
          f" {v}-bad chain head x, so")
    print(f"      M_{{{k},j}}({v},{W})  >=  {W}")
    print(f"    S2's bound  min(P_k, ceil(P_k*{W}/2^{v}))"
          f" = min({P}, ceil({P * W}/{1 << v})) = {bound}")
    verdict = W > bound and all_zone2 and ok
    print(f"    ==> S2 REFUTED at this cell: {W} > {bound} is {W > bound}")
    print(f"  CERTIFICATE VALID: {verdict}")
    return verdict


def main():
    print("Refutation certificate for S2 (the zone_ii_statement lead), stdlib only")
    print("S2 domain: 3 <= k <= 8, j in J_k, 1 <= v <= floor(log2 D_k),"
          " 1 <= W <= rho_k")
    print()
    results = {k: check_rung(k) for k in (5, 6, 7, 8)}
    print("=" * 74)
    print("SUMMARY")
    for k, v in results.items():
        print(f"  rung k={k}: certificate valid = {v}")
    print()
    if all(results.values()):
        print("S2 IS FALSE AS POSED.  It fails at every spine rung it quantifies")
        print("over beyond the two that were enumerated (k = 5, 6, 7, 8).")
    else:
        print("at least one certificate did not validate -- see above")
    return 0 if all(results.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
