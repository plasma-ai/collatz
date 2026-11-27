---
name: theory/g0_cycles/L1107_rotation_magnitude_certificate
title: "Rotation multiplicity permits magnitude certificates"
desc: "A zero-residue count is a multiple of the primitive period, so Fourier magnitudes need not certify a bound below one."
tags: []
sources: []
id: L1107
statement: "Let 0<K<A and Delta=2^A-3^K>0. Let F be a finite set of primitive binary words of length A and weight K, closed under cyclic rotation. For their word numerators rho, let N_0 count those divisible by Delta and E count ordered pairs in F with congruent numerators modulo Delta. Then A divides N_0, and E<A^2 implies N_0=0. The rotation orbit of 11010 has Delta=5, residues (3,2,3,4,1), and E=7<25. Consequently magnitudes, which determine E by Parseval, can exclude zero when this rotation structure is supplied."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T14:06:33Z
---

# Rotation multiplicity permits magnitude certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1107_rotation_magnitude_certificate/_proof|_proof]]: Exact rotation transport, collision counting, and a five-residue counterexample to a broad magnitude-only prohibition.

[[theory/g0_cycles/L1107_rotation_magnitude_certificate/evidence/_index|evidence/]]: Exact finite spacing and residue witnesses, replayed through the shared entry point.

***

## Statement and standing

Author-recorded proof, tier 0, in [_proof.md](_proof.md). This corrects the
scope of a proposed obstruction to absolute-value counting: an upper bound
that cannot fall below one may still fall below the least possible nonzero
count. It supplies no uniform collision estimate for arbitrary words.

## Evidence

The proof is elementary. Its five-word example is also replayed by
`uv run --no-sync python wiki/theory/g0_cycles/L1107_rotation_magnitude_certificate/evidence/main.py`
from the repository root. The exact check takes a few seconds with the
other retained spacing fixtures.

## Roadmap

The stated implication and example are complete. A uniform estimate strong
enough to exclude all integral words remains unproved;
[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|the scope analysis]]
explains why the single-necklace criterion alone does not advance that gap.
