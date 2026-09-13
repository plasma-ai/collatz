---
name: theory/g0_cycles/L724_phase_threshold_coverage_obstructions
desc: |
  A rational 2-adic alpha survivor and a positive-Haar threshold obstruction do not imply occupied finite integer survivors.
tags: []
sources: []
id: L724
statement: |
  For odd units x of Z_2, use T_odd(x)=(3x+1)/2^(v_2(3x+1))
  whenever 3x+1 is nonzero, and the finite defined crossing profiles
  and alpha of _proof.md. (a) At r=5, the rational unit
  x=-8531/8019 has g=3 and exact word
  1^8 2(1 1 2)^infinity; every crossing jump is 1, every later gap
  is 3, and alpha_nu<16/33<1 for every finite nu>=1.
  (b) Fix integers K>r>=0 and d=K-r. Normalize Haar measure on
  the full phase cylinder {x in Z_2 : x=-1 mod 2^(r+1)} to mass
  one. Its subcylinder x=-1 mod 2^K has measure 2^(-(d-1))>0.
  Every finite defined crossing profile in this cylinder fails
  H_nu: (3/2)^d>=(2^D_nu-1)3^E_nu, at every nu>=1.
  Phases lacking such a finite profile cannot supply a firing
  certificate. Thus the union of thresholded alpha firing events
  has measure strictly below 1. Moreover H_nu fails for every
  profile whenever nu>=d. (c) If K>75, this residue class has no
  positive integer below 2^75: its least positive integer is 2^K-1.
  No positive-integer cycle or finite exclusion is inferred from
  the phase counterexamples. [map: odd-to-odd shortcut T on 2-adic units]
status: proved
tier: 0
depends_on: []
created: 2026-09-13T08:08:00Z
updated: 2026-09-13T13:21:26Z
---

# theory/g0_cycles/L724_phase_threshold_coverage_obstructions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L724_phase_threshold_coverage_obstructions/_proof|_proof]]: Author proof of L724, with explicit definitions and premise scope.

[[theory/g0_cycles/L724_phase_threshold_coverage_obstructions/evidence/_index|evidence/]]: Default evidence entry for L724, forwarding to the retained complete checker and exact witnesses.

***

**Standing.** Author-recorded proof, tier 0. No independent whole-statement examination or new tier is supplied.

These are direct counterexamples to two proposed phase implications,
with an exact finite-occupancy qualification. The rational phase is not
a positive integer cycle. The positive-measure cylinder can be empty
in a bounded positive-integer interval. The
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/phase_scope|research comparison]] places the obstructions
beside conditional alpha decay; that probability law is not a premise
of this claim. No theorem about the root conjecture follows.

The [proof](_proof.md) fixes the definitions and implication scope.

## Evidence

The shared exact driver checks the rational initial and periodic word, geometric-sum identity and threshold endpoint examples. The universal cylinder, all-depth and finite-occupancy conclusions follow from the direct proof. Additional fixed-cell checks in that driver are outside this abstract claim and do not create a mathematical dependency.

Run the default complete check from the repository root:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L724_phase_threshold_coverage_obstructions/evidence/main.py
```

## Roadmap

The stated scoped conclusion is proved as recorded. Its method and remaining research questions are linked above; those questions are outside this proposition.
