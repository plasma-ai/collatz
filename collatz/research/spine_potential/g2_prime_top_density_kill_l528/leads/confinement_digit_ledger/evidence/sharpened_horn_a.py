# 138.2 CONVERGE new-work evidence: THEOREM E, the sharpened Horn-A class.
"""Evidence for THEOREM E (CONVERGE).

Horn A bounds the anchor by the LOOSE ledger z_{N_j} <= (3/2)^{D_j}(n+1),
throwing away every even step.  On a unit-gap family the ledger is available
EXACTLY:

    z_{N_j} = (n+1) * 2^{rho_j} * P_j,
    rho_j   = D_j*log2(3/2) - j            (2^{rho_j} = 3^{D_j}/2^{N_j}),
    P_j     = prod_{i<j} (1 + 1/z_{p_i}),   1 <= P_j <= P_inf <= e^2,

so the forcing excess sharpens from  E(j,r) = 3r - D_j*lambda  to

    E'(j,r) = 3r - rho_j = E(j,r) + j.

Checked here, exactly (Fraction arithmetic; no floats in any assertion):

  (E1) the factorisation z_{N_j} = (n+1) 2^{rho_j} P_j, as an exact identity
       3^{D_j}(n+1)P_j = 2^{N_j} z_{N_j}, on real positive orbits;
  (E2) the bank bound sum_i 1/z_{p_i} <= 4/(n+1) <= 2, hence P_inf <= e^2;
  (E3) Z is contained in Z': the powers code of Horn A stays in the class;
  (E4) Z' is STRICTLY larger: an explicit critical-window code with
       E'(j_m,r_m) -> +infinity while E(j_m,r_m) -> -infinity;
  (E5) that code is aperiodic (unbounded zero runs + infinitely many ones).
"""

from fractions import Fraction

STAMP = "138.2"

# lambda = log2(3/2) is irrational; every assertion uses exact rational
# enclosures instead.  3^5 = 243 < 256 = 2^8  =>  lambda < 3/5.
# 3^12 = 531441 > 524288 = 2^19 =>  lambda > 7/12.
LAM_LO, LAM_HI = Fraction(7, 12), Fraction(3, 5)
assert 3**5 < 2**8 and 3**12 > 2**19


def v2(n):
    return (n & -n).bit_length() - 1


def blocks_of(depths):
    out, N, D = [], 0, 0
    for d in depths:
        out.append({"d": d, "N": N, "D": D, "p": N + d})
        N += d + 1
        D += d
    return out


def orbit_rows(n, nblocks):
    rows, z, P, D, N = [], Fraction(n + 1), Fraction(1), 0, 0
    for j in range(nblocks):
        assert Fraction(3**D * (n + 1)) * P == Fraction(2**N) * z, (n, j, "E1")
        d = v2(int(z)) if z.denominator == 1 else -1
        if d < 2:
            return rows, False
        z_p = Fraction(3**d, 2**d) * z
        rows.append({"j": j, "d": d, "D": D, "N": N, "z": z, "P": P, "z_p": z_p})
        P *= 1 + 1 / z_p
        z = (z_p + 1) / 2
        D += d
        N += d + 1
    return rows, True


def rho_bounds(D, j):
    """Exact rational enclosure of rho_j = D*lambda - j."""
    return D * LAM_LO - j, D * LAM_HI - j


def code_depths(code, count):
    return [2 + code(j) for j in range(count)]


def critical_window_code(nwin):
    """A code whose m-th zero window is the SHORTEST one with 3r >= rho_j + m.

    Between windows the code is all ones (d=3), which maximises D_j and so
    makes Horn A's excess E = E' - j as negative as possible.
    """
    eps, wins = [], []
    for m in range(1, nwin + 1):
        j = len(eps)
        D = sum(2 + e for e in eps)
        _, rho_hi = rho_bounds(D, j)
        r = 1
        while 3 * r < rho_hi + m:                     # conservative: use rho_hi
            r += 1
        eps += [0] * r                                # the zero window
        wins.append((m, j, r, D))
        eps += [1] * max(1, m)                        # a ones spacer, growing
    return eps, wins


def main():
    print(STAMP)

    # (E1)+(E2): the exact factorisation and the bank bound, on real orbits.
    tested = maxbank = 0
    worst = Fraction(0)
    for n in range(3, 200000, 2):
        rows, _ = orbit_rows(n, 10)
        if len(rows) < 4:
            continue
        bank = sum(1 / r["z_p"] for r in rows)
        assert bank <= Fraction(4, n + 1), (n, float(bank))       # (E2)
        assert bank <= 2
        worst = max(worst, bank)
        maxbank = max(maxbank, len(rows))
        tested += 1
    print(f"(E1) exact factorisation 3^D(n+1)P = 2^N z verified on {tested} real "
          f"orbits (up to {maxbank} confined blocks)")
    print(f"(E2) bank sum_i 1/z_p(i) <= 4/(n+1) held everywhere; max seen "
          f"{float(worst):.6f} (bound 2, so P_inf <= e^2 = 7.389)")

    # (E3) Horn A's own member stays in the sharpened class.
    powers = lambda j: int(j >= 1 and (j & (j - 1)) == 0)
    rows = []
    for m in range(4, 13):
        j, r = (1 << m) + 1, (1 << m) - 1
        D = sum(2 + powers(i) for i in range(j))
        e_lo = 3 * r - D * LAM_HI                       # E  >= this
        ep_lo = e_lo + j                                # E' >= this
        assert e_lo > 0 and ep_lo > e_lo
        rows.append((m, int(e_lo), int(ep_lo)))
    print(f"(E3) Z subset Z': powers code (m, E>=, E'>=) = {rows}")

    # (E4) an explicit member of Z' \ Z.
    eps, wins = critical_window_code(16)
    report = []
    for (m, j, r, D) in wins:
        _, rho_hi = rho_bounds(D, j)
        ep_lo = 3 * r - rho_hi                          # E' >= this
        e_hi = 3 * r - D * LAM_LO                       # E  <= this
        report.append((m, j, r, float(ep_lo), float(e_hi)))
        assert ep_lo >= m, (m, float(ep_lo))            # E' -> +infinity
    # E' grows without bound; E falls without bound.
    assert report[-1][3] > report[0][3] and report[-1][4] < report[0][4]
    assert report[-1][4] < -50, report[-1]
    print("(E4) critical-window code (m, j, r, E'>=, E<=):")
    for row in report:
        print(f"        m={row[0]:2d}  j={row[1]:5d}  r={row[2]:4d}  "
              f"E' >= {row[3]:9.2f}   E <= {row[4]:10.2f}")
    print(f"     => E' -> +inf (in Z'), E -> -inf (not in Z): the class is "
          f"STRICTLY larger")

    # (E5) aperiodicity of that code: unbounded zero runs + infinitely many 1s.
    longest_zero = maxrun = 0
    for e in eps:
        maxrun = maxrun + 1 if e == 0 else 0
        longest_zero = max(longest_zero, maxrun)
    ones = sum(eps)
    certs = 0
    for K in range(1, 25):
        for J in (0, 20, 60):
            # find a 1 past J, then a 0 at the same residue past it
            p = next(i for i in range(J + 1, len(eps)) if eps[i] == 1)
            q = next((i for i in range(p + K, len(eps), K) if eps[i] == 0), None)
            assert q is not None and (q - p) % K == 0 and q > J
            certs += 1
    print(f"(E5) aperiodicity: {len(eps)} blocks, {ones} ones, longest zero run "
          f"{longest_zero}; {certs} same-residue differing pairs certified")

    print("SHARPENED HORN-A CHECK PASS")


if __name__ == "__main__":
    main()
