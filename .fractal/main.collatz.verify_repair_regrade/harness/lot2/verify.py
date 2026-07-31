#!/usr/bin/env python3
"""Structurally disjoint exact verification for dual_completion_demand_law.

The frozen driver builds affine data forward, solves residues by modular
inverse, and lifts the filed greedy word by an endpoint recurrence.  This file
instead uses:

* the closed positional sum for affine words plus exhaustive residue search;
* a direct local-valuation filter for every cylinder lift;
* a suffix-sum expression for the anchor carry, never its forward recurrence.

The already-survived fourth-lane section is deliberately not re-audited.
"""

from __future__ import annotations

from itertools import product


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def affine_closed(bits: tuple[int, ...]) -> tuple[int, int, int]:
    """Return P,Q,C from the positional sum Q*x_n=P*x_0+C."""

    ones = sum(bits)
    p = 3**ones
    q = 1 << len(bits)
    c = 0
    for i, bit in enumerate(bits):
        if bit:
            later = sum(bits[i + 1 :])
            c += (1 << i) * 3**later
    return p, q, c


def affine_square_exhaustive(max_len: int = 10) -> dict[str, int]:
    cases = 0
    lift_checks = 0
    for length in range(1, max_len + 1):
        for bits in product((0, 1), repeat=length):
            if not any(bits):
                continue
            p, q, c = affine_closed(bits)
            delta = q - p
            assert delta != 0 and delta % 2
            for sigma in (1, -1):
                # Exhaustive search, not a modular inverse.
                seeds = [
                    r for r in range(q) if (p * r + sigma * c) % q == 0
                ]
                assert len(seeds) == 1
                r = seeds[0]
                s = (p * r + sigma * c) // q
                assert sigma * c == q * (s - r) + delta * r
                modulus = abs(delta)
                assert (c % modulus == 0) == ((s - r) % modulus == 0)
                for lift in (-5, -2, 1, 4):
                    assert (
                        (s + lift * p) - (r + lift * q) - (s - r)
                    ) % modulus == 0
                    lift_checks += 1
                cases += 1

    # Firing input from the page: replacing +delta*r by -delta*r fails.
    assert 5 != 4 * (8 - 3) - (4 - 9) * 3
    return {
        "affine_cases": cases,
        "lift_invariance_checks": lift_checks,
        "reversed_delta_sign_rejected": 1,
    }


def realizes_gap_one(
    m0: int, depths: list[int], carry_sign: int = 1
) -> bool:
    m = m0
    for j in range(len(depths) - 1):
        a = 3 ** depths[j] * m
        if v2(a - 1) != 1:
            return False
        z = a + carry_sign
        shift = 1 + depths[j + 1]
        if z <= 0 or v2(z) != shift:
            return False
        m = z >> shift
        if m % 2 == 0:
            return False
    return True


def lift_by_local_filter(depths: list[int]) -> tuple[int, int]:
    """Find the unique cylinder by testing every new bit block locally."""

    residue, modulus = 1, 2
    for j in range(len(depths) - 1):
        extra = 1 + depths[j + 1]
        candidates = [
            residue + t * modulus
            for t in range(1 << extra)
            if realizes_gap_one(
                residue + t * modulus, depths[: j + 2]
            )
        ]
        assert len(candidates) == 1
        residue = candidates[0]
        modulus <<= extra
    return residue, modulus


def anchor_closed(depths: list[int], n: int) -> tuple[int, int, int]:
    """Closed suffix sum for Q_N*m_N=P_N*m_0+C_N."""

    p = 3 ** sum(depths[:n])
    h_prefix = [0]
    for j in range(n):
        h_prefix.append(h_prefix[-1] + 1 + depths[j + 1])
    q = 1 << h_prefix[n]
    c = 0
    for k in range(n):
        suffix_depth = sum(depths[k + 1 : n])
        c += (1 << h_prefix[k]) * 3**suffix_depth
    return p, q, c


def greedy_depths(count: int) -> list[int]:
    out: list[int] = []
    depth_sum = 0
    for j in range(count):
        if j < 74:
            depth = 2
        else:
            below = (
                3**depth_sum
                < (1 << (depth_sum + j)) * (j + 2) ** 2
            )
            depth = 2 if below else 1
        out.append(depth)
        depth_sum += depth
    return out


def carry_corner_checks(max_n: int = 160) -> dict[str, int]:
    depths = greedy_depths(max_n + 1)
    residues: dict[int, int] = {}
    rbars: dict[int, int] = {}
    allones: list[int] = []
    generic = 0
    sandwich_checks = 0
    parity_checks = 0

    for n in range(1, max_n + 1):
        r, modulus = lift_by_local_filter(depths[: n + 1])
        p, q, c = anchor_closed(depths, n)
        assert modulus == 2 * q
        assert (p * r + c) % q == 0
        endpoint = (p * r + c) // q
        assert endpoint % 2 == 1
        residues[n] = r

        delta = p - q
        assert delta > 0
        rbar = r % q
        rbars[n] = rbar
        assert (delta * rbar + c) % q == 0
        a = (delta * rbar + c) // q
        z = a % delta
        assert (q * z - c) % delta == 0
        assert 0 < a < 2 * delta
        assert (a >= delta) == (c >= delta * (q - rbar))
        if rbar == q - 1:
            allones.append(n)

        low_lift = r == rbar
        assert low_lift == ((a + rbar) % 2 == 1)
        parity_checks += 1

        if n >= 75:
            assert c < 2 * delta
            assert rbar != q - 1
            assert a < delta and z == a
            square = (n + 2) ** 2
            # (1/2 - 1/square) rbar <= z/square
            assert 2 * square * z >= (square - 2) * rbar
            # z/square <= 4(rbar + C/P)
            assert z * p <= 4 * square * (rbar * p + c)
            binds = endpoint < p
            assert binds == low_lift
            if binds:
                assert (endpoint * q - c) % p == 0
            generic += 1
            sandwich_checks += 2

    assert allones == list(range(1, 75))
    assert all(rbars[n] >= rbars[n - 1] for n in range(2, max_n + 1))

    # Endpoint parity is load-bearing: the two Q-lifts have opposite parity.
    n = 100
    p, q, c = anchor_closed(depths, n)
    rbar = rbars[n]
    endpoint_parities = [
        ((p * (rbar + k * q) + c) // q) % 2 for k in (0, 1)
    ]
    assert sorted(endpoint_parities) == [0, 1]

    # Plus/twin circular metric collapses at the exact seam.
    p74, q74, c74 = anchor_closed(depths, 74)
    d74 = p74 - q74
    a74 = (d74 * rbars[74] + c74) // q74
    z74 = a74 % d74
    twin74 = (-z74) % d74
    assert twin74 == 1 and min(z74, twin74) == 1

    # Firing sign mutation: the plus residue must reject the -carry word.
    flipped = sum(
        not realizes_gap_one(
            residues[n], depths[: n + 1], carry_sign=-1
        )
        for n in range(1, max_n + 1)
    )
    assert flipped == max_n
    return {
        "prefixes": max_n,
        "generic_indices": generic,
        "sandwich_checks": sandwich_checks,
        "parity_checks": parity_checks,
        "allones_first": allones[0],
        "allones_last": allones[-1],
        "endpoint_parity_0": endpoint_parities[0],
        "endpoint_parity_1": endpoint_parities[1],
        "seam_twin_residue": twin74,
        "flipped_carries_rejected": flipped,
        "r160_bits": residues[max_n].bit_length(),
    }


def finite_word_inventory(hops: int = 6) -> dict[str, int]:
    checked = 0
    for ds in product((1, 2), repeat=hops + 1):
        depths = list(ds)
        r, modulus = lift_by_local_filter(depths)
        p, q, c = anchor_closed(depths, hops)
        assert modulus == 2 * q
        assert (p * r + c) % q == 0
        assert ((p * r + c) // q) % 2 == 1
        checked += 1
    return {"words": checked, "hops": hops}


def raw_t_controls() -> dict[str, int]:
    own_seeds = [13, 29, 61, 125, 253]
    checks = 0
    for seed in own_seeds:
        x = seed
        bits: list[int] = []
        for _ in range(10):
            bit = x & 1
            bits.append(bit)
            x = (3 * x + 1) // 2 if bit else x // 2
        p, q, c = affine_closed(tuple(bits))
        assert q * x == p * seed + c
        checks += 1
    return {"own_seeds": len(own_seeds), "raw_affine_checks": checks}


def fence_controls() -> dict[str, int]:
    # All-depth-one anchor word: exact seed floor 1 at every finite depth.
    trivial_depths = [1] * 129
    trivial, _ = lift_by_local_filter(trivial_depths)
    assert trivial == 1

    # 3n-1 17-cycle: raw orbit closes and its conductor residue is zero.
    x = 17
    bits: list[int] = []
    for _ in range(11):
        bit = x & 1
        bits.append(bit)
        x = (3 * x - 1) // 2 if bit else x // 2
    assert x == 17
    p, q, c = affine_closed(tuple(bits))
    delta = q - p
    assert (p, q, delta, c) == (3**7, 2**11, -139, 17 * 139)
    assert (-c) % abs(delta) == 0
    return {
        "trivial_floor": trivial,
        "twin_seed": 17,
        "twin_conductor": abs(delta),
        "twin_zero_residue": 1,
    }


def main() -> int:
    affine = affine_square_exhaustive()
    carry = carry_corner_checks()
    inventory = finite_word_inventory()
    raw = raw_t_controls()
    fences = fence_controls()
    print("LOT2 INDEPENDENT EXACT HARNESS")
    print(
        "AFFINE_EXHAUSTIVE "
        f"cases={affine['affine_cases']} "
        f"lift_checks={affine['lift_invariance_checks']} "
        f"reversed_delta_rejected={affine['reversed_delta_sign_rejected']}"
    )
    print(
        "AFFINE_FAILING_INPUT "
        "P=9 Q=4 C=5 r=3 s=8 rejects the reversed delta*r sign"
    )
    print(
        "CARRY_LOCAL_LIFT "
        f"prefixes={carry['prefixes']} generic={carry['generic_indices']} "
        f"sandwich_checks={carry['sandwich_checks']} "
        f"parity_checks={carry['parity_checks']} "
        f"allones={carry['allones_first']}..{carry['allones_last']} "
        f"r160_bits={carry['r160_bits']}"
    )
    print(
        "CARRY_FAILING_INPUT "
        f"endpoint_parities={carry['endpoint_parity_0']},"
        f"{carry['endpoint_parity_1']} "
        f"seam_twin={carry['seam_twin_residue']} "
        f"flipped_carries_rejected={carry['flipped_carries_rejected']}"
    )
    print(
        "WORD_INVENTORY "
        f"words={inventory['words']} hops={inventory['hops']} "
        f"own_seeds={raw['own_seeds']} raw_checks={raw['raw_affine_checks']}"
    )
    print(
        "FENCE_CONTROLS "
        f"trivial_floor={fences['trivial_floor']} "
        f"twin_seed={fences['twin_seed']} "
        f"twin_conductor={fences['twin_conductor']} "
        f"twin_zero_residue={fences['twin_zero_residue']}"
    )
    print(
        "FENCE_FAILING_INPUT "
        "a class-uniform floor fails on the all-depth-one word; a sign-blind "
        "zero-residue exclusion fails on the 17-cycle"
    )
    print("VERDICT NO IN-SCOPE COUNTEREXAMPLE FOUND")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
