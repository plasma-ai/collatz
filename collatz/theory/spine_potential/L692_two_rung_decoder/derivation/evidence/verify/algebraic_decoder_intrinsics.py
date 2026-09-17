#!/usr/bin/env python3
"""Symbolic/closed-form attacks on D2 and D7--D9.

No seed-domain fiber enumeration is used for the decoder.  Fibers are obtained
from the canonical numerator equation x = rho + tD and modular inversion.
All arithmetic is integer modular arithmetic.
"""

from __future__ import annotations

from itertools import product


ANCHOR = (4, 3)
HEIGHTS = (5, 8, 12, 16, 19)
SPINE = ((5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94))


def conductor(a: int, k: int) -> int:
    return abs((1 << a) - 3**k)


def admissible(a: int, k: int) -> bool:
    d = conductor(a, k)
    return k >= 1 and d & 1 == 1 and 1 < d < (1 << a)


def residue(z: int, a: int, k: int) -> int:
    m = 1 << a
    d = conductor(a, k)
    return ((d * (z % m)) % m) % d


def high_candidates(rho: int, a: int) -> tuple[int, ...]:
    """Solve x=rho+t(2^a-3), 0<=x<2^a, then z=x/D mod 2^a."""
    m = 1 << a
    d = m - 3
    assert 0 <= rho < d
    inv = pow(d, -1, m)
    numerators = (rho, rho + d) if rho < 3 else (rho,)
    return tuple((x * inv) % m for x in numerators)


def pair_fiber(rho4: int, rhoa: int, a: int) -> tuple[int, ...]:
    return tuple(sorted(z for z in high_candidates(rhoa, a)
                        if residue(z, *ANCHOR) == rho4))


def symbolic_decoder() -> None:
    for a in HEIGHTS:
        m = 1 << a
        d = m - 3
        special = []
        for rho in (0, 1, 2):
            cands = high_candidates(rho, a)
            anchors = tuple(residue(z, *ANCHOR) for z in cands)
            special.append((rho, cands, anchors))
        # For rho>=3 there is only one numerator.  For rho=1,2 the anchor
        # separates the two candidates.  Only rho=0 leaves {0,1} together.
        assert special[0][1] == (0, 1)
        assert special[0][2] == (0, 0)
        assert special[1][2][0] != special[1][2][1]
        assert special[2][2][0] != special[2][2][1]
        assert all(len(high_candidates(rho, a)) == 1
                   for rho in (3, d // 2, d - 1))
        nonempty_pair_readings = (d - 3) + 2 + 2 + 1
        assert nonempty_pair_readings == m - 1
        print("PASS symbolic_decoder", {
            "A": a,
            "D": d,
            "special": special,
            "nonempty_pair_readings": nonempty_pair_readings,
            "only_double_fiber": (0, 1),
        })

    # Negative control: replacing the anchor by the constant zero reading
    # leaves the rho=1 doubleton unresolved and must be rejected.
    a = 8
    bad = high_candidates(1, a)
    assert len(bad) == 2
    print("NEGATIVE_CONTROL PASS constant_anchor_would_leave_doubleton", bad)


def intrinsic_local_edges() -> None:
    """Attack N2 without enumerating seeds: inspect symbolic fiber transitions."""
    heights = (5, 7, 9)
    readings: dict[int, list[tuple[int, int, tuple[int, ...]]]] = {}
    for a in heights:
        d = (1 << a) - 3
        rows = []
        for rhoa in range(d):
            for rho4 in range(11):
                f = pair_fiber(rho4, rhoa, a)
                if f:
                    rows.append((rho4, rhoa, f))
        assert len(rows) == (1 << a) - 1
        readings[a] = rows

    checked_edges = 0
    accepted_edges = 0
    for a, ap in zip(heights, heights[1:]):
        mask = (1 << a) - 1
        for rho4, _, low in readings[a]:
            for rho4p, _, high in readings[ap]:
                if rho4 != rho4p:
                    continue
                checked_edges += 1
                condition_b = (min(high) & mask) in low
                all_map = all((z & mask) in low for z in high)
                # This is the load-bearing N2 step.  It works only because a
                # high fiber is a singleton or the universal {0,1} fiber.
                assert condition_b == all_map
                if condition_b:
                    accepted_edges += 1
        assert accepted_edges > 0

    # The tempting equality of minima is false at z=2^A+1.
    a, ap = 11, 16
    z = (1 << a) + 1
    low = pair_fiber(residue(z, *ANCHOR), residue(z, a, 1), a)
    high = pair_fiber(residue(z, *ANCHOR), residue(z, ap, 1), ap)
    assert low == (0, 1) and min(high) % (1 << a) == 1
    assert min(low) != min(high) % (1 << a)
    assert min(high) % (1 << a) in low
    print("PASS intrinsic_N2_symbolic_edges", {
        "heights": heights,
        "edges_checked": checked_edges,
        "accepted_edges": accepted_edges,
        "min_equality_counterexample": z,
        "low_fiber": low,
        "high_reduction": min(high) % (1 << a),
    })

    # Negative control: equality-of-minima rejects a genuine coordinate.
    print("NEGATIVE_CONTROL PASS minima_congruence_rejects_real_seed", z)


def n1_definition_attack() -> None:
    # The raw algebraic formula is correct, but under the ruling K>=1 the
    # object (A,0) is not an admissible rung.  This is a statement-level clash,
    # not a numerical failure of the closed form.
    samples = []
    for a in range(2, 13):
        m = 1 << a
        d = m - 1
        assert not admissible(a, 0)
        for z in (0, 1, 2, m // 2, m - 1):
            got = residue(z, a, 0)
            want = 0 if z in (0, 1) else m - z
            assert got == want
        samples.append((a, d, admissible(a, 0)))
    print("FINDING N1_K0_excluded_by_ruling", {
        "official_admissibility_requires": "K>=1",
        "raw_formula_survives": True,
        "samples": samples,
    })
    print("NEGATIVE_CONTROL PASS asserting_K0_admissible_would_fail", (5, 0))


def n3_tight_lossy_boundary() -> None:
    qs = []
    for a, k in SPINE:
        d = conductor(a, k)
        q = (1 << a) // d
        qs.append(q)
        assert q >= 2
        # Every Q>=2 rung maps 0,1,2 to residue zero: 2D<2^A because the
        # remainder is nonzero.  Hence a coordinate made only of lossy rungs
        # can never distinguish seed 2 from the universal {0,1} pair.
        assert residue(0, a, k) == residue(1, a, k) == residue(2, a, k) == 0
    assert min(qs) == 6 and max(qs) == 478
    for a in HEIGHTS:
        assert (1 << a) // conductor(a, 1) == 1
        assert residue(2, a, 1) != 0
    print("PASS N3_tight_lossy_boundary", {
        "spine_Q": qs,
        "range": (min(qs), max(qs)),
        "lossy_universal_collision": (0, 1, 2),
        "tight_rung_separates_2": True,
    })
    print("NEGATIVE_CONTROL PASS claiming_lossy_family_decodes_seed2_fails", 2)


def main() -> int:
    symbolic_decoder()
    intrinsic_local_edges()
    n1_definition_attack()
    n3_tight_lossy_boundary()
    print("PASS algebraic decoder/intrinsics harness")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
