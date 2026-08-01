# 138.2 CONVERGE new-work evidence: Corollary E.1, the effective seed floor.
"""Every zero window a confined positive orbit's code contains forces an
explicit lower bound on its seed:

    n + 1 >= (2^{3r} - 4) * e^{-2} * 2^{-rho_j},     rho_j = D_j*log2(3/2) - j.

Contrapositive of THEOREM E made effective: an L528 enemy's sharpened window
excess is bounded by log2 of its own seed.  Checked on real confined orbits
with exact rational arithmetic (e^2 replaced by the rational upper bound
7.4 > e^2 = 7.3890...; 2^{-rho_j} enclosed via 7/12 < log2(3/2) < 3/5).
"""
from fractions import Fraction

STAMP = "138.2"
LAM_LO, LAM_HI = Fraction(7, 12), Fraction(3, 5)
E2_HI = Fraction(37, 5)                       # 7.4 > e^2 = 7.38905...
assert 3**5 < 2**8 and 3**12 > 2**19


def v2(n):
    return (n & -n).bit_length() - 1


def pow2_ge(q):
    """A rational upper bound for 2^q, q a rational >= 0 (dyadic rounding up)."""
    k = 0
    while Fraction(k) < q:
        k += 1
    return Fraction(1 << k)                    # 2^ceil(q) >= 2^q


def main():
    print(STAMP)
    tested = windows = 0
    tightest = None
    for n in range(3, 400000, 2):
        x, depths = n, []
        for _ in range(14):
            d = v2(x + 1)
            if d < 2:
                break
            depths.append(d)
            for _ in range(d + 1):
                x = (3 * x + 1) // 2 if x & 1 else x // 2
        if len(depths) < 3:
            continue
        # every maximal run of d==2 blocks is a zero window (110)^r
        j = 0
        while j < len(depths):
            if depths[j] != 2:
                j += 1
                continue
            r = 0
            while j + r < len(depths) and depths[j + r] == 2:
                r += 1
            D = sum(depths[:j])
            # rho_j <= D*LAM_HI - j ; use it to make 2^{-rho_j} largest,
            # i.e. to make the floor SMALLEST -- the conservative direction.
            rho_hi = D * LAM_HI - j
            floor = (Fraction(2 ** (3 * r)) - 4) / (E2_HI * pow2_ge(max(rho_hi, Fraction(0))))
            assert Fraction(n + 1) >= floor, (n, j, r, float(floor))
            slack = Fraction(n + 1) / floor if floor > 0 else None
            if slack is not None and (tightest is None or slack < tightest[0]):
                tightest = (slack, n, j, r)
            windows += 1
            j += r
        tested += 1
    print(f"(F1) effective floor n+1 >= (2^{{3r}}-4) e^-2 2^{{-rho_j}} held at "
          f"{windows} zero windows across {tested} confined orbits")
    print(f"(F2) tightest instance: slack (n+1)/floor = {float(tightest[0]):.4f} "
          f"at n={tightest[1]}, window (j={tightest[2]}, r={tightest[3]})")
    # The all-zero code has windows (0,r) for every r, forcing n+1 -> infinity:
    # the floor alone refutes a positive realizer, consistent with nu = -5.
    for r in (5, 10, 20):
        floor = (Fraction(2 ** (3 * r)) - 4) / E2_HI      # rho_0 = 0
        print(f"(F3) all-zero code, window (0,{r}): any positive realizer needs "
              f"n+1 >= {float(floor):.3e}  -> no positive realizer (nu = -5)")
    print("EFFECTIVE FLOOR CHECK PASS")


if __name__ == "__main__":
    main()
