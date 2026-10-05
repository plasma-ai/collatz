#!/usr/bin/env python3
"""Exact verifications for the two-observable survey (steady seam, angle 01).

All arithmetic is exact (int / Fraction). Exit 0 iff every check passes.

Checks:
  A. cylinder machinery on depth-{2,3} germs (least reps, lifts, endpoints):
     A1 (endpoint is its own least positive residue mod 3^{D_j}),
     the WRAP-LIFT identity (cylinder lift = mod-2^{d+1} wrap count of the
     canonical 3-adic representative under the block map),
     the FRAC-CONTRACTION dynamics frac' = (frac + tau + eps)/2^{d+1},
     Phi staircase Phi' = Phi + 2^N (tau + eps), strict increase,
     zero-lift <=> endpoint depth matches the germ letter.
  B. DEMAND-AS-DIGIT-WINDOW: v2(3^{D_j} z0 + B_j) = N_j + d_j for the least
     prefix realizer (the germ is the digit-window stream of the x3-orbit).
  C. SEESAW laws: v3(z+4) += 2 per depth-2 block, resets to 2 after depth-3;
     v3(11z+8) += 3 per depth-3 block, resets to 2 after depth-2.
  D. ROTATION-STEERING exhibit: an exact greedy germ keeping
     frac(D_j log2 3) in [0, 4/5) forever (5000 blocks), both letters used
     infinitely often; decisions by integer power comparisons only.
  E. COSET COLLAPSE: ord(2 mod 3^k) = 2 * 3^(k-1) (2 is a primitive root),
     so <2>-coset structure mod 3^D carries zero information.
  F. OFFSET FREEZING: on zero-lift stretches |Phi_{j+1} - Phi_j| =
     2^{-rho_j}(1 - (2/3)^{d_j}) <= (8/9)^j exactly.
  G. TWIN FIXED POINT: minus-lane depth-2 block map fixes z = 4 (v2 = 2),
     so the twin E-steady automaton has an integer realizer.
  H. STEERING FAMILY recheck: prefix 2^J,3 with J = 2^{3r-1}-1 buys exactly
     r depth-two zero lifts (r = 1, 2 checked through the cylinder machine).
"""

import random
import sys
from fractions import Fraction

FAILURES = []
CHECKS = [0]


def check(cond, msg):
    CHECKS[0] += 1
    if not cond:
        FAILURES.append(msg)
        print("FAIL:", msg)


def v2(n):
    assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def v3(n):
    assert n != 0
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def parity_word(depths):
    w = []
    for d in depths:
        w.extend([1] * d)
        w.append(0)
    return w


def least_rep_stream(depths):
    """Terras walk: returns per-t (R_t) and the block-boundary data."""
    w = parity_word(depths)
    N = len(w)
    R = 0
    y = 0  # endpoint of seed R after t steps
    ones = 0
    Rs = [0]
    for t in range(N):
        if y % 2 != w[t]:
            R += 1 << t
            y += 3**ones
        # step
        if w[t] == 1:
            y = (3 * y + 1) // 2
            ones += 1
        else:
            y = y // 2
        Rs.append(R)
    return Rs


def endpoint(x, steps):
    for _ in range(steps):
        x = T(x)
    return x


def block_boundaries(depths):
    Ns = [0]
    Ds = [0]
    for d in depths:
        Ns.append(Ns[-1] + d + 1)
        Ds.append(Ds[-1] + d)
    return Ns, Ds


def part_A_and_F(depths, tag):
    J = len(depths)
    Ns, Ds = block_boundaries(depths)
    Rs = least_rep_stream(depths)
    # anchor data
    y = []
    tau = []
    for j in range(J + 1):
        Rj = Rs[Ns[j]]
        yj = endpoint(Rj, Ns[j])
        y.append(yj)
    for j in range(J):
        diff = Rs[Ns[j + 1]] - Rs[Ns[j]]
        check(diff % (1 << Ns[j]) == 0, f"{tag}: lift not multiple of 2^N at {j}")
        t = diff >> Ns[j]
        check(0 <= t < (1 << (depths[j] + 1)), f"{tag}: lift range at {j}")
        tau.append(t)
    # A1 (j >= 1), wrap identity, frac dynamics, Phi staircase, zero-lift iff
    prev_phi = None
    for j in range(J):
        d = depths[j]
        if j >= 1:
            check(1 <= y[j] < 3 ** Ds[j], f"{tag}: A1 fails at {j}")
        lhs = (1 << (d + 1)) * y[j + 1]
        rhs = 3**d * y[j] + 3 ** Ds[j + 1] * tau[j] + 3**d - 2**d
        check(lhs == rhs, f"{tag}: wrap-lift identity fails at {j}")
        # wrap congruence form
        m = 1 << (d + 1)
        inv3 = pow(3 ** Ds[j + 1], -1, m)
        kk = (-(3**d * y[j] + 3**d - 2**d) * inv3) % m
        check(kk == tau[j], f"{tag}: wrap congruence != lift at {j}")
        # frac dynamics
        fr_j = Fraction(y[j], 3 ** Ds[j])
        fr_j1 = Fraction(y[j + 1], 3 ** Ds[j + 1])
        eps = Fraction(3**d - 2**d, 3 ** Ds[j + 1])
        check(
            fr_j1 == (fr_j + tau[j] + eps) / 2 ** (d + 1),
            f"{tag}: frac contraction fails at {j}",
        )
        # Phi staircase
        phi_j = Fraction((1 << Ns[j]) * y[j], 3 ** Ds[j])
        phi_j1 = Fraction((1 << Ns[j + 1]) * y[j + 1], 3 ** Ds[j + 1])
        check(
            phi_j1 == phi_j + (1 << Ns[j]) * (tau[j] + eps),
            f"{tag}: Phi staircase fails at {j}",
        )
        if prev_phi is not None:
            check(phi_j > prev_phi, f"{tag}: Phi not strictly increasing at {j}")
        prev_phi = phi_j
        # zero lift iff endpoint depth matches the germ letter
        depth_of_endpoint = v2(y[j] + 1)
        check(
            (tau[j] == 0) == (depth_of_endpoint == d),
            f"{tag}: zero-lift iff depth-match fails at {j} "
            f"(tau={tau[j]}, v2(y+1)={depth_of_endpoint}, d={d})",
        )
        # F: offset freezing size on zero-lift steps
        if tau[j] == 0:
            step = phi_j1 - phi_j
            rho_pow = Fraction(1 << Ns[j], 3 ** Ds[j])  # 2^{-rho_j}
            check(
                step == rho_pow * (1 - Fraction(2**d, 3**d)),
                f"{tag}: frozen-offset step formula fails at {j}",
            )
            # 2^{-rho_j} <= (8/9)^j exactly: 2^{N_j} 9^j <= 3^{D_j} 8^j
            check(
                (1 << Ns[j]) * 9**j <= 3 ** Ds[j] * 8**j,
                f"{tag}: 2^-rho <= (8/9)^j fails at {j}",
            )
    return Rs, Ns, Ds, y, tau


def part_B(depths, tag):
    """demand-as-digit-window on the least prefix realizer."""
    J = len(depths)
    Ns, Ds = block_boundaries(depths)
    Rs = least_rep_stream(depths)
    n = Rs[Ns[J]]
    z0 = n + 1
    # z-coordinate carry: B_{j+1} = 3^{d_j} B_j + 2^{p_j}, p_j = N_j + d_j
    B = 0
    for j in range(J):
        d = depths[j]
        # check demand window BEFORE using block j's data: at anchor j the
        # cylinder forces v2(z_j) = d_j for j = 1..J-1; M_j = 3^{D_j} z0 + B_j
        if 1 <= j <= J - 1:
            M = 3 ** Ds[j] * z0 + B
            check(
                v2(M) == Ns[j] + depths[j],
                f"{tag}: digit-window demand fails at {j}",
            )
        B = 3**d * B + (1 << (Ns[j] + d))
    # also confirm M_j = 2^{N_j} z_j directly on the orbit, with the honest
    # block map z' = (3^d z + 2^d)/2^{d+1}
    z = z0
    B = 0
    for j in range(J):
        d = depths[j]
        M = 3 ** Ds[j] * z0 + B
        check(M == (1 << Ns[j]) * z, f"{tag}: unrolled M identity fails at {j}")
        if 1 <= j <= J - 1:
            check(v2(z) == d, f"{tag}: anchor depth fails at {j}")
        num = 3**d * z + 2**d
        check(num % (1 << (d + 1)) == 0, f"{tag}: block integrality fails at {j}")
        z = num >> (d + 1)
        B = 3**d * B + (1 << (Ns[j] + d))


def part_C(depths, tag):
    """seesaw laws along the least prefix realizer's z-orbit."""
    J = len(depths)
    Ns, Ds = block_boundaries(depths)
    Rs = least_rep_stream(depths)
    z = Rs[Ns[J]] + 1
    for j in range(J - 1):
        d = depths[j]
        w_before = v3(z + 4)
        t_before = v3(11 * z + 8)
        znew = (3**d * z + 2**d) >> (d + 1)
        if j == 0:
            # laws presume z == 2 (mod 3), true at return images (j >= 1)
            check(znew % 3 == 2, f"{tag}: return image congruence fails")
            z = znew
            continue
        if d == 2:
            check(v3(znew + 4) == w_before + 2, f"{tag}: v3(z+4) +2 law fails at {j}")
            check(v3(11 * znew + 8) == 2, f"{tag}: v3(11z+8) reset fails at {j}")
        else:
            check(v3(11 * znew + 8) == t_before + 3, f"{tag}: v3(11z+8) +3 law fails at {j}")
            check(v3(znew + 4) == 2, f"{tag}: v3(z+4) reset fails at {j}")
        z = znew


def frac_lt(m, num, den):
    """exact test frac(m*log2(3)) < num/den via 3^{den*m} < 2^{den*k+num}."""
    k = (3**m).bit_length() - 1  # floor(m log2 3)
    return 3 ** (den * m) < 2 ** (den * k + num)


def part_D():
    D = 0
    twos = threes = 0
    for _ in range(5000):
        if frac_lt(D + 2, 4, 5):
            D += 2
            twos += 1
        else:
            D += 3
            threes += 1
            check(frac_lt(D, 4, 5), f"steering: greedy escape fails at D={D}")
    check(twos > 0 and threes > 0, "steering: degenerate germ")
    print(f"  rotation steering: 5000 blocks, letters (2:{twos}, 3:{threes}), "
          f"frac(D log2 3) in [0,4/5) throughout")


def part_E():
    for k in range(1, 12):
        mod = 3**k
        order = 1
        x = 2 % mod
        while x != 1 % mod:
            x = (x * 2) % mod
            order += 1
        want = 2 * 3 ** (k - 1) if k >= 1 else 1
        if k == 1:
            want = 2
        check(order == want, f"coset collapse: ord(2 mod 3^{k}) = {order} != {want}")


def part_G():
    z = 4
    for _ in range(10):
        check(v2(z) == 2, "twin: depth leaves alphabet")
        num = 9 * z - 4
        check(num % 8 == 0, "twin: block integrality")
        z = num // 8
    check(z == 4, "twin: z=4 not fixed")


def part_H():
    for r in (1, 2):
        J = 2 ** (3 * r - 1) - 1
        depths = [2] * J + [3] + [2] * (r + 1)
        Ns, Ds = block_boundaries(depths)
        Rs = least_rep_stream(depths)
        # terminal of the 2^J,3 prefix
        j0 = J + 1
        n0 = Rs[Ns[j0]]
        zt = endpoint(n0, Ns[j0]) + 1
        check(zt == (9 ** (J + 2) - 25) // 4, f"steering family: terminal formula r={r}")
        check(v2(zt + 4) == 1 + v2(J + 1), f"steering family: v2 law r={r}")
        # lifts: next r depth-2 extensions are zero lifts, the (r+1)-th is not
        taus = []
        for j in range(j0, j0 + r + 1):
            diff = Rs[Ns[j + 1]] - Rs[Ns[j]]
            taus.append(diff >> Ns[j])
        check(all(t == 0 for t in taus[:r]), f"steering family: free lifts r={r}: {taus}")
        check(taus[r] != 0, f"steering family: (r+1)th lift unexpectedly zero r={r}")


def random_germ(J, seed):
    rng = random.Random(seed)
    return [2 + rng.randint(0, 1) for _ in range(J)]


def main():
    germs = {
        "rand42": random_germ(60, 42),
        "rand7": random_germ(60, 7),
        "rand99": random_germ(120, 99),
        "all2": [2] * 60,
        "all3": [3] * 60,
        "alt": [2, 3] * 30,
        "steer4": [2] * 31 + [3] + [2] * 10 + [3] * 5 + [2, 3] * 6,
    }
    for tag, depths in germs.items():
        part_A_and_F(depths, tag)
        part_B(depths, tag)
        part_C(depths, tag)
    part_D()
    part_E()
    part_G()
    part_H()
    print(f"checks run: {CHECKS[0]}, failures: {len(FAILURES)}")
    if FAILURES:
        sys.exit(1)
    print("VERIFY CORE PASS")


if __name__ == "__main__":
    main()
