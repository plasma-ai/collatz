#!/usr/bin/env python3
"""Independent exact attacks on floor_forced_word_law.

This verifier does not import the frozen evidence.  It uses three routes:

1. an exact countermodel to the stated general Band lemma, expressed in
   rational multiples of alpha = log_2(9/8);
2. coefficient dynamic programming for the two cylinder-mass identities
   (the author enumerates words);
3. local valuation-filter lifting of cylinder residues (the author uses the
   closed carry plus a modular inverse).

All verdict-bearing comparisons use Python integers or Fraction.
"""

from __future__ import annotations

from fractions import Fraction


STALL_75_76 = (
    50549900000907449615000653288161807513069645792263573402069269217279
)


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def band_lemma_counterexample() -> dict[str, int]:
    """Refute the general lemma's missing initial-error hypothesis.

    Let J0=10 and measure rho and tau in units of alpha.  Set tau_j=0 for
    j<=10 and tau_j=(j-10)alpha/2 afterwards.  Every controlled increment is
    alpha/2, but the first eligible crossing is J=10 with rho_J=10 alpha>1.
    """

    j0 = 10

    def tau_units(j: int) -> Fraction:
        return Fraction(0) if j <= j0 else Fraction(j - j0, 2)

    # The construction is all depth-two before its first eligible crossing,
    # hence rho_j = j alpha.
    first_crossing = next(
        j for j in range(j0, j0 + 4) if Fraction(j) >= tau_units(j)
    )
    assert first_crossing == j0
    assert all(
        tau_units(j + 1) - tau_units(j) == Fraction(1, 2)
        for j in range(j0, j0 + 64)
    )
    # 10 alpha > 1 iff (9/8)^10 > 2.
    lhs = 9**10
    rhs = 2 * 8**10
    assert lhs > rhs
    # The missing repair hypothesis rho_J0 < tau_J0 is false here.
    assert not (Fraction(j0) < tau_units(j0))
    return {
        "J0": j0,
        "first_crossing": first_crossing,
        "nine_pow_10": lhs,
        "two_times_eight_pow_10": rhs,
        "controlled_increment_numerator": 1,
        "controlled_increment_denominator": 2,
        "checked_constant_increments": 64,
    }


def mass_dp(max_n: int = 64) -> dict[str, int]:
    """Prove the mass identities by exponent-distribution convolution.

    No word is generated.  ``dist[s]`` is the multiplicity of tail-depth sum
    s after N choices d_j in {1,2}, j=1,...,N.
    """

    dist = {0: 1}
    checked = 0
    last_seed = Fraction(0)
    for n in range(1, max_n + 1):
        nxt: dict[int, int] = {}
        for exponent, multiplicity in dist.items():
            for depth in (1, 2):
                nxt[exponent + depth] = (
                    nxt.get(exponent + depth, 0) + multiplicity
                )
        dist = nxt
        tail_mass = sum(
            (Fraction(multiplicity, 1 << (n + exponent))
             for exponent, multiplicity in dist.items()),
            Fraction(0),
        )
        # d_0 has two unweighted choices in mantissa coordinates and weights
        # 2^-1,2^-2 in x-seed coordinates.
        mantissa_mass = 2 * tail_mass
        seed_mass = Fraction(3, 4) * tail_mass
        assert mantissa_mass == 2 * Fraction(3, 8) ** n
        assert seed_mass == Fraction(3, 4) * Fraction(3, 8) ** n
        last_seed = seed_mass
        checked += 1

    # Firing input: the coefficient 1/2 in place of 3/4 must be rejected.
    mutated = Fraction(1, 2) * Fraction(3, 8) ** max_n
    assert mutated != last_seed
    return {
        "identities_checked": checked,
        "last_seed_numerator": last_seed.numerator,
        "last_seed_denominator": last_seed.denominator,
        "mutated_half_coefficient_rejected": 1,
    }


def greedy_depths(count: int) -> list[int]:
    depths: list[int] = []
    depth_sum = 0
    for j in range(count):
        below = 3**depth_sum < (1 << (depth_sum + j)) * (j + 2) ** 2
        depth = 2 if below else 1
        depths.append(depth)
        depth_sum += depth
    return depths


def realizes(
    m0: int,
    depths: list[int],
    gaps: list[int],
    carry_sign: int = 1,
) -> bool:
    """Test a word locally, without a composed carry or modular inverse."""

    m = m0
    for j, gap in enumerate(gaps):
        a = 3 ** depths[j] * m
        if v2(a - 1) != gap:
            return False
        z = a + carry_sign * ((1 << gap) - 1)
        if z <= 0 or v2(z) != gap + depths[j + 1]:
            return False
        m = z >> (gap + depths[j + 1])
        if m % 2 == 0:
            return False
    return True


def lift_residue(depths: list[int], gaps: list[int]) -> tuple[int, int]:
    """Intersect local valuation constraints by direct finite lifting."""

    residue, modulus = 1, 2
    for j, gap in enumerate(gaps):
        extra = gap + depths[j + 1]
        candidates = [
            residue + t * modulus
            for t in range(1 << extra)
            if realizes(
                residue + t * modulus,
                depths[: j + 2],
                gaps[: j + 1],
            )
        ]
        assert len(candidates) == 1, (j, len(candidates))
        residue = candidates[0]
        modulus <<= extra
        assert 0 < residue < modulus and residue % 2 == 1
    return residue, modulus


def signature_from_mantissa(
    m0: int, d0: int, hops: int
) -> tuple[list[int], list[int]]:
    depths = [d0]
    gaps: list[int] = []
    m = m0
    d = d0
    for _ in range(hops):
        a = 3**d * m
        gap = v2(a - 1)
        x_next = (a - 1) >> gap
        d_next = v2(x_next + 1)
        m = (x_next + 1) >> d_next
        gaps.append(gap)
        depths.append(d_next)
        d = d_next
    return depths, gaps


def local_lift_checks(max_n: int = 100) -> dict[str, int]:
    depths = greedy_depths(max_n + 1)
    residues = {0: 1}
    residue, modulus = 1, 2
    sign_mutations = 0
    for n in range(1, max_n + 1):
        residue, modulus = lift_residue(depths[: n + 1], [1] * n)
        residues[n] = residue
        if not realizes(residue, depths[: n + 1], [1] * n, carry_sign=-1):
            sign_mutations += 1
    assert residues[75] == residues[76] == STALL_75_76
    assert all(residues[n] >= residues[n - 1] for n in range(1, max_n + 1))
    assert sign_mutations == max_n

    # Own control seeds, absent from the frozen seed-floor driver's list.
    own_seeds = [3, 5, 11, 17, 41, 73]
    controls = 0
    control_sign_mutations = 0
    for m0 in own_seeds:
        ds, gs = signature_from_mantissa(m0, d0=1, hops=4)
        rebuilt, rebuilt_modulus = lift_residue(ds, gs)
        assert rebuilt == m0 % rebuilt_modulus
        if rebuilt_modulus > m0:
            assert rebuilt == m0
        controls += 1
        if not realizes(rebuilt, ds, gs, carry_sign=-1):
            control_sign_mutations += 1
    assert control_sign_mutations == controls
    return {
        "greedy_prefixes_lifted": max_n,
        "r75_equals_r76": 1,
        "stall_value": residues[75],
        "r100_bits": residues[max_n].bit_length(),
        "sign_mutations_rejected": sign_mutations,
        "own_seed_controls": controls,
        "own_seed_sign_mutations_rejected": control_sign_mutations,
    }


def main() -> int:
    band = band_lemma_counterexample()
    mass = mass_dp()
    lift = local_lift_checks()
    print("LOT1 INDEPENDENT EXACT HARNESS")
    print(
        "BAND_COUNTEREXAMPLE "
        f"J0={band['J0']} first_crossing={band['first_crossing']} "
        f"9^10={band['nine_pow_10']} "
        f"2*8^10={band['two_times_eight_pow_10']} "
        "so rho_J>tau_J+1"
    )
    print(
        "BAND_HYPOTHESES "
        f"Delta/alpha={band['controlled_increment_numerator']}/"
        f"{band['controlled_increment_denominator']} "
        f"constant_checks={band['checked_constant_increments']} "
        "sum(alpha-Delta)=infinity"
    )
    print(
        "BAND_FAILING_INPUT "
        "the leg would fail if rho_J0<tau_J0 were imposed; this witness has "
        "rho_J0>=tau_J0"
    )
    print(
        "MASS_DP "
        f"identities={mass['identities_checked']} "
        f"last_seed_mass={mass['last_seed_numerator']}/"
        f"{mass['last_seed_denominator']}"
    )
    print(
        "MASS_FAILING_INPUT "
        f"coefficient_1/2_rejected={mass['mutated_half_coefficient_rejected']}"
    )
    print(
        "LOCAL_LIFT "
        f"prefixes={lift['greedy_prefixes_lifted']} "
        f"r75_eq_r76={lift['r75_equals_r76']} "
        f"stall={lift['stall_value']} r100_bits={lift['r100_bits']}"
    )
    print(
        "LIFT_FAILING_INPUT "
        f"flipped_carry_rejections={lift['sign_mutations_rejected']} "
        f"own_seeds={lift['own_seed_controls']} "
        f"own_seed_flipped_rejections={lift['own_seed_sign_mutations_rejected']}"
    )
    print("VERDICT PAGE BAND LEMMA REFUTED; OTHER REPRODUCTION LEGS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
