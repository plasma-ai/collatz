---
name: theory/g0_cycles/L10337_window_repeat_energy_supplier
desc: "A primitive rational unit cycle passes every prescribed window, every repeated-block size cost and all local three-ascent energies, while every record is steep."
tags: []
sources: []
id: L10337
statement: |
  Let W be a primitive positive exponent word of length K>=2 with
  literal-unit rational cycle 2^e_i*y_(i+1)=3*y_i+1, all y_i>1.
  Set E=sum_i e_i, rho=3^K/2^E<1, H=K/[3(1-rho)] and t=ceil(log_2 H)+1.
  Assume every actual source exceeds the least positive odd source of
  its cyclic t-window. Assume also (A-B)*x+N>=2*B^j for every expanding
  repetition pi^j, j>=2, of total length at most K, where A=3^length(pi),
  B=2^sum(pi), N is its unit affine numerator and x its actual source.
  For every cyclic prefix 1^a,e,1^b,f,1^c with a,b,c>=1 and e,f>=2,
  use its actual cofactors v=(x+1)/2^(a+1), v', w satisfying
  3^(a+1)*v+2^(e-1)-1=2^(b+e)*v' and
  3^(b+1)*v'+2^(f-1)-1=2^(c+f)*w, and assume
  R=(3/2)^(b+c-2a)/v^2<=1 and J=R^5*w^3<=1.
  Assume every full ascent cofactor and every such terminal w is >=1,
  and J<=1 at c0=max(1,2a-b+1) whenever the third run reaches c0.
  Then W has a flat homogeneous record in the sense of L2626.
status: refuted
tier: 0
depends_on: [L2626, L10336]
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:40:27Z
---

# theory/g0_cycles/L10337_window_repeat_energy_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10337_window_repeat_energy_supplier/_refutation|_refutation]]: A primitive rational unit cycle passes every prescribed window, every repeated-block size cost and all local three-ascent energies, while every record is steep.

***

**Standing.** Refuted as stated at author tier 0. No independent verification
or formal verification is claimed.

[[theory/g0_cycles/L10337_window_repeat_energy_supplier/_refutation|The argument]] supplies the exact hypotheses, derivation
and limitations.

**Dependency roles.** [[theory/g0_cycles/L2626_exact_row_zones/_index|L2626 defines the records and forcing criterion]].
[[theory/g0_cycles/L10336_repeated_block_lattice/_index|L10336 derives the repeated-block necessary size bounds]].
The input and the complete certificate belong to the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/_index|coupled source construction]].

## Roadmap

The rational supplier is refuted. Any repair retaining actual integer
vertices must use an additional arithmetic consequence; the constructed
cycle has no injective integer assignment. The ordinary claims remain open.

## How to verify

The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/repeated_blocks/evidence/_index|shared exact evidence]] states the default-full
command, explicit inputs, complete finite domains and compression arguments.
Finite checks do not replace the symbolic proofs or establish the open
ordinary-cycle assertions.
