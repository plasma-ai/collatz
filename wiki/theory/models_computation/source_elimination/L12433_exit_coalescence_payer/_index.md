---
name: theory/models_computation/source_elimination/L12433_exit_coalescence_payer
title: "Exit-coalescence payer for the fixed hard original"
desc: "The fixed packet original merges with the cheaper power head 2^(A+63) at post-exit clock 1165, on a guarded family of sources."
tags: []
sources: []
id: L12433
statement: >-
  Let T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. For an integer
  j>=0 put N=181549864782+188286357654*j, A=2N/3+2,
  R=(2^(N+36)-452462283127)/3^23+1 and Q=2^(A+63), and let
  j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855.
  If j=j* modulo 2^1161, then R and Q are canonical ranks (positive, even,
  not divisible by 3), Q<R, and
  T^(N+1201)(R-1)=T^(A+1228)(Q-1)=T^1165(3^A-10)=T^1165(3^(A+63)-1).
status: proved
tier: 0
lean: Collatz.L12433.claim
depends_on: []
created: 2026-10-29T11:45:00Z
updated: 2026-11-24T18:27:42Z
---

# Exit-coalescence payer for the fixed hard original

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|_proof]]: Literal source and donor prefixes, an exact 1165-letter affine identity after the exits, and the original price.

[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence/_index|evidence/]]: Exact recomputation of the exit-coalescence payer, its guard, a bounded center panel, two designed sources and the control cycles.

***

## Conventions and scope

Inverse and forward words are literal parity words of ordinary positive
integers. A canonical rank is a positive even integer not divisible by 3; its
head is the odd integer one below it. The source R-1 is the fixed ordinary
original of
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642]]
at j=j*, and the statement also covers its guard class modulo 2^1161.
The exact shared input is
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/assets/fixed_source.json`.

The merger has unequal clocks, N+1201 for the source and A+1228 for the
donor. The common value is reached 1165 steps after each track's exit:
y=3^A-10 for the source and 3^(A+63)-1 for the donor. The donor Q=2^(A+63)
is far below R, since A+63<=N-2 and R>2^(N-1).

This pays one source for canonical merger induction. It does not supply the
universal merger, a pillar, a keystone or a Collatz conclusion. The
incoming-language exclusions
[[theory/models_computation/source_elimination/L11641_signed_shadow_backtracking/_index|L11641]],
[[theory/models_computation/source_elimination/L12340_centered_inverse_template_limits/_index|L12340]],
[[theory/models_computation/source_elimination/L12341_positive_center_preimage_limit/_index|L12341]] and
[[theory/models_computation/source_elimination/L12432_whole_excursion_inverse_limits/_index|L12432]]
remain true at their stated cuts and languages. The merger here lies at
post-exit cut 1165, outside L11641's range s<=1024.

## Roadmap

The [complete proof](_proof.md) has author standing, tier 0, with no open
obligation inside its statement. The declaration named in the `lean:` field,
`Collatz.L12433.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); no
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. The universal
supplier, its barriers and the two-track normal form used to find this merger
are developed in
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_coalescence|the exit-coalescence account]].
No independent verification is claimed.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence/main.py
```

The checker recomputes the source path, both 1165-letter words from the
actual residues and the exact affine identity. It also checks the price, the
guard representative j*+2^1161, the complete center panel showing no earlier
merger and the control cycles. It reads the shared fixed-source asset and
checks the literal-word/common-endpoint witness in `evidence/assets/`.
