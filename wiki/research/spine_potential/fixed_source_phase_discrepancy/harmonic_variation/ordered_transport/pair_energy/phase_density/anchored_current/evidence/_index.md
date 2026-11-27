---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence
desc: "Optimization-safe exact checks retain the complete moving masks, fixed counterexamples and original-source controls."
tags: []
sources: []
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T20:19:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence/main.py
```

The entry point uses tools.Checker obligations that remain active under
Python optimization. It requires no scratch file, saved output or external
input. Integer and Fraction arithmetic determine every mask; weights have
outward fourth-root enclosures on a 100-bit dyadic grid. Printed decimals are
diagnostic approximations and never decide a strict inequality. Runtime is
normally a few seconds. Diagnostics are regenerated under ignored output/.

The finite domain is exactly:

- 45056 endpoint/parity/odd-lag cases for the crossing directions.
- Complete moving masks for anchors 27,31,41,47 through time 80, with every
  possible companion retained using theta(j)>=j; 55 memberships change.
- Complete CDF queries at depths 80 and 120 for those four anchors, with
  largest source cutoff 129038. These checks enumerate the complete finite
  mass but do not assert an arbitrary-depth upper bound.
- The three exact block witnesses of L10704 and the source-2, time-21
  entering-source-41 witness of L10703, with strict rational margins.
- The seed failure at (17,2187), including its ordinary 702-step realizer,
  and modular reachability of residue 17 at powers h=3,7,10,20,40. Long
  even suffixes are checked by modular exponentiation, not orbit iteration.
- Original sources 17 through 32 at horizons 22 and 55 using their first
  odd outputs and exact time shifts; the own atom is present in each
  corresponding canonical query.
- Fixed-source translation identities for 27/31 at horizons 120,400,2000;
  the latter two horizons check identities only, not complete companion bounds.
- Moving all-odd sources at horizons 22,55,120 and the minus/five controls.

The algebraic proofs of the current identity and scalar-class impossibility
are on their claim pages; these finite checks are author-recorded support,
not independent verification. The softened-power separation samples do not
replace the general reached-state proof. The root bound L10700 and the
fixed-source estimate remain open.
