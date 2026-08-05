#!/usr/bin/env python3
"""Finite-prefix machine check for the growing-depth conserved-offset window.

On the deterministic growing-depth schedule d_{j+1} = ceil(3 d_j / 2),
d_0 in {2, 3}, J = 20 blocks, with exact integer/Fraction arithmetic on
every claim-bearing decision (no floats anywhere):

  1. REALIZER  -- the J-block prefix cylinder class
                  z_0 = -B_J 3^{-D_J} (mod 2^{N_J}), least positive
                  representative, is admissible: literal block iteration
                  z -> (3^d z + 2^d)/2^{d+1} has v_2(z_j) = d_j exactly at
                  every block.
  2. WELD      -- the G1 coordinate weld: M = z_0 - 1 is odd, its shortcut
                  T-orbit realizes the parity word 1^{d_0} 0 1^{d_1} 0 ...
                  letter for letter, x_{N_j} = z_j - 1 at every block
                  start, and v_2(x_{N_j} + 1) = d_j (the LOCK window).
  3. LEMMA-S FORM -- z_j = (3^{D_j}/2^{N_j}) (z_0 + S_j) exactly at every
                  block, S_j = sum_{i<j} 2^{N_i + d_i} / 3^{D_{i+1}}.
  4. TAIL      -- S_infinity bracketed exactly (term ratio
                  2 (2/3)^d <= 8/9); Sigma^(j) = 2^{rho_j}(S_inf - S_j)
                  satisfies the schedule-free recursion
                  Sigma^(j) = (2^{d_j+1}/3^{d_j}) (1/2 + Sigma^(j+1))
                  exactly on both bracket endpoints;
                  0 < Sigma^(j) <= 9 (2/3)^{d_j} and Sigma^(j) < 2^{d_j},
                  so Theta_j mod 2^{d_j} = Sigma^(j) is well posed and
                  z_j = Theta_j - Sigma^(j) exactly (both endpoints).
  5. MARGINS   -- the near-integrality margins Sigma^(j) / 2^{d_j} are
                  strictly decreasing over the checked blocks and end
                  below 2^{-40}.
  6. MUTATIONS -- two controls must FAIL: the minus-lane deposit series
                  (deposit signs flipped) breaks the Lemma-S form, and an
                  off-by-one depth at block 1 breaks admissibility.

Finite scope: identities on a 20-block prefix for two seeds. This proves
nothing about any infinite germ, the existence of any infinite realizer,
P5, L527, or L528. Exit 0 = all checks green; prints FAILURES=<n> last.
Expected runtime: under a minute. Stdlib only; no arguments; prints only.
"""

from fractions import Fraction

J = 20          # checked blocks
J2 = J + 5      # schedule extension used for the exact S_infinity bracket

failures = 0


def check(label, ok):
    global failures
    print(f"{'PASS' if ok else 'FAIL'}  {label}")
    if not ok:
        failures += 1


def v2(n):
    return (n & -n).bit_length() - 1


def make_schedule(d0, nblocks):
    ds = [d0]
    while len(ds) < nblocks:
        ds.append((3 * ds[-1] + 1) // 2)  # ceil(3d/2)
    return ds


def prefix_data(ds):
    """N_j, D_j for 0 <= j <= len(ds), and deposits p_i = N_i + d_i."""
    N = [0]
    D = [0]
    for d in ds:
        N.append(N[-1] + d + 1)
        D.append(D[-1] + d)
    p = [N[i] + ds[i] for i in range(len(ds))]
    return N, D, p


def run_family(d0):
    print(f"-- schedule d0={d0}, d_(j+1)=ceil(3 d_j/2), J={J} blocks --")
    ds = make_schedule(d0, J2 + 1)
    N, D, p = prefix_data(ds)

    # cylinder class of the J-block prefix: z0 = -B_J 3^{-D_J} mod 2^{N_J}
    mod = 1 << N[J]
    B = sum(pow(3, D[J] - D[i + 1], mod) * pow(2, p[i], mod)
            for i in range(J)) % mod
    z0 = (-B * pow(pow(3, D[J], mod), -1, mod)) % mod
    check(f"d0={d0} realizer: v_2(z_0) = d_0", v2(z0) == d0)

    # 1. literal block iteration and admissibility
    zs = [z0]
    ok_depth, ok_int = True, True
    for j in range(J):
        z = zs[-1]
        ok_depth &= v2(z) == ds[j]
        num = 3 ** ds[j] * z + 2 ** ds[j]
        den = 2 ** (ds[j] + 1)
        ok_int &= num % den == 0
        zs.append(num // den)
    check(f"d0={d0} realizer: v_2(z_j) = d_j at every block j < {J}", ok_depth)
    check(f"d0={d0} realizer: every block map lands on an integer", ok_int)

    # 2. the G1 coordinate weld: M = z_0 - 1 realizes the parity word
    M = z0 - 1
    check(f"d0={d0} weld: M = z_0 - 1 is odd", M % 2 == 1)
    word = "".join("1" * ds[j] + "0" for j in range(J))
    x = M
    got = []
    xs_at_blocks = {0: x}
    for t in range(N[J]):
        if x % 2 == 1:
            got.append("1")
            x = (3 * x + 1) // 2
        else:
            got.append("0")
            x = x // 2
        if t + 1 in N[: J + 1]:
            xs_at_blocks[t + 1] = x
    check(f"d0={d0} weld: T-orbit parity word is 1^d0 0 1^d1 0 ...",
          "".join(got) == word)
    check(f"d0={d0} weld: x_(N_j) = z_j - 1 at every block start",
          all(xs_at_blocks[N[j]] == zs[j] - 1 for j in range(J + 1)))
    check(f"d0={d0} weld: LOCK v_2(x_(N_j) + 1) = d_j at every block start",
          all(v2(xs_at_blocks[N[j]] + 1) == ds[j] for j in range(J)))

    # 3. the Lemma-S form z_j = 2^{rho_j} (z_0 + S_j)
    S = [Fraction(0)]
    for i in range(J2):
        S.append(S[-1] + Fraction(2 ** p[i], 3 ** D[i + 1]))
    R = [Fraction(3 ** D[j], 2 ** N[j]) for j in range(J2 + 1)]
    check(f"d0={d0} Lemma-S form: z_j = 2^rho_j (z_0 + S_j), all j <= {J}",
          all(Fraction(zs[j]) == R[j] * (z0 + S[j]) for j in range(J + 1)))

    # 4. exact bracket for S_infinity and the tail Sigma^(j)
    t_next = Fraction(2 ** p[J2], 3 ** D[J2 + 1])   # first omitted term
    S_lo = S[J2] + t_next                            # tail >= its first term
    S_hi = S[J2] + 9 * t_next                        # ratio <= 8/9 (d >= 2)
    sig_lo = [R[j] * (S_lo - S[j]) for j in range(J + 1)]
    sig_hi = [R[j] * (S_hi - S[j]) for j in range(J + 1)]
    for name, sig in (("lo", sig_lo), ("hi", sig_hi)):
        check(f"d0={d0} tail recursion Sigma^(j) = (2^(d+1)/3^d)(1/2 + "
              f"Sigma^(j+1)), {name} endpoint, all j < {J}",
              all(sig[j] == Fraction(2 ** (ds[j] + 1), 3 ** ds[j])
                  * (Fraction(1, 2) + sig[j + 1]) for j in range(J)))
        check(f"d0={d0} offset identity z_j = Theta_j - Sigma^(j), {name} "
              f"endpoint, all j <= {J}",
              all(Fraction(zs[j]) == R[j] * (z0 + (S_lo if name == "lo"
                  else S_hi)) - sig[j] for j in range(J + 1)))
    check(f"d0={d0} window bounds: 0 < Sigma^(j) <= 9 (2/3)^d_j, all j <= {J}",
          all(sig_lo[j] > 0 and sig_hi[j] <= 9 * Fraction(2, 3) ** ds[j]
              for j in range(J + 1)))
    check(f"d0={d0} well-posedness: Sigma^(j) < 2^d_j, all j <= {J}",
          all(sig_hi[j] < 2 ** ds[j] for j in range(J + 1)))

    # 5. near-integrality margins
    m_lo = [sig_lo[j] / 2 ** ds[j] for j in range(J + 1)]
    m_hi = [sig_hi[j] / 2 ** ds[j] for j in range(J + 1)]
    check(f"d0={d0} margins strictly decreasing (bracket-safe)",
          all(m_hi[j + 1] < m_lo[j] for j in range(J)))
    check(f"d0={d0} final margin below 2^-40", m_hi[J] < Fraction(1, 2 ** 40))
    approx = f"~2^{{{m_hi[J].numerator.bit_length() - m_hi[J].denominator.bit_length()}}}"
    print(f"      margin at j={J}: {approx} (d_{J} = {ds[J]})")

    # 6. mutation controls (must FAIL the mutated identity)
    S_minus = [Fraction(0)]
    for i in range(J):
        S_minus.append(S_minus[-1] - Fraction(2 ** p[i], 3 ** D[i + 1]))
    check(f"d0={d0} mutation: minus-lane deposits break the Lemma-S form",
          Fraction(zs[J]) != R[J] * (z0 + S_minus[J]))
    check(f"d0={d0} mutation: off-by-one depth at block 1 breaks admissibility",
          v2(zs[1]) != ds[1] + 1)


for d0 in (2, 3):
    run_family(d0)

print(f"FAILURES={failures}")
raise SystemExit(0 if failures == 0 else 1)
