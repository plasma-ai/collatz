---
name: theory/g0_cycles/L10339_three_run_positive_size
desc: "Keeping both positive descent contributions gives an elementary upper bound on the terminal valuation and a necessary failure region."
tags: []
sources: []
id: L10339
statement: |
  Let a,b>=1 and e,f>=2 be integers, let r,v' be positive odd
  integers and W a positive even integer satisfying
  3^(a+1)*r+2^(e-1)-1=2^(b+e)*v' and
  3^(b+1)*v'+2^(f-1)-1=2^f*W. Put ell=nu_2(W), L=log_2(3).
  Then W<16*3^(a+b)*r/2^(b+e+f) and
  ell<L*a+(L-1)*b+log_2(r)-e-f+4.
  If (3/2)^(b+ell-2a)>r^2, necessarily
  b>((2-L)/L)*a+((3-L)/(L*(L-1)))*log_2(r)+(e+f)/L-4/L.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:40:27Z
---

# theory/g0_cycles/L10339_three_run_positive_size

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10339_three_run_positive_size/_proof|_proof]]: Keeping both positive descent contributions gives an elementary upper bound on the terminal valuation and a necessary failure region.

***

**Standing.** Proof recorded at author tier 0. No independent verification
or formal verification is claimed.

[[theory/g0_cycles/L10339_three_run_positive_size/_proof|The argument]] supplies the exact hypotheses, derivation
and limitations.

## Roadmap

Use the positive integer equations to control the terminal valuation
jointly with the canonical source size. The
[[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|existing reduction to that open inequality]]
is context, not a premise of this direct estimate.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/_index|shared exact evidence]] states the default-full
command, explicit inputs, complete finite domains and compression arguments.
Finite checks do not replace the symbolic proofs or establish the open
ordinary-cycle assertions.
