---
name: theory/g0_cycles/L2345_cyclic_quotient_correction
desc: "Cyclic residue quotients retain both full plane denominators, order and the ordinary inverse grid."
tags: []
sources: []
id: L2345
statement: |
  For a complete positive rational paired forcing-one return of L2339,
  cut at each reversal, put N_i=3^m_i, q_i=2^A_i and R_i=rho(block i).
  Let D=product(q_i)-product(N_i)>0, M=product(q_i)+product(N_i),
  and write the ordered cyclic kernels S_i=P_+(i)/D, W_i=P_-(i)/M.
  For L=2^u*3^v with u>=H+2, v>=0, define residues
   e_i^+=P_+(i)*D^(-1) mod L, e_i^-=P_-(i)*M^(-1) mod L in [0,L).
  Then C_i^+=((B+1)R_i+N_i e_i^+-q_i e_(i+1)^+)/L and
  C_i^-=((B-1)R_i-N_i e_i^--q_i e_(i+1)^-)/L are signed integers.
  The quotients Z_i^+=(S_i-e_i^+)/L, Z_i^-=(W_i-e_i^-)/L obey
   q_i Z_(i+1)^+=N_i Z_i^++C_i^+,
   q_i Z_(i+1)^-=-N_i Z_i^-+C_i^-.
  Their reduced denominators equal those of S_i and W_i, respectively.
  Their residues satisfy e_i^++e_i^-=2 mod 4 and
   e_i^+-e_i^-=2B mod 4B, preserving both ordinary inverse phases.
  A negative Z_i^+ excludes integral positive S_i. Such negativity and
  an ordinary-source transformation are not asserted to occur uniformly.
status: proved
tier: 0
depends_on: ["L2339"]
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T11:57:28Z
---

# theory/g0_cycles/L2345_cyclic_quotient_correction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2345_cyclic_quotient_correction/_proof|_proof]]: Ordered cyclic residues, exact signed corrections, complete denominators and inverse-grid reconstruction.

***

**Significance.** The unequal block denominators remain in an executable cyclic correction. The construction supplies an arithmetic object for a bound; it supplies no such bound by itself.

**Dependency roles.** [[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|L2339 supplies the complete paired return, its two plane denominators and propagated odd grid]].

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md) states the source domain and the limits of the conclusion. No independent verification or solution of the constant-height residual is asserted.

**How to verify.** Run from the repository root:
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/evidence/_index|The evidence contract]] distinguishes exact certificates from finite source diagnostics and identifies every held premise.

## Roadmap

The stated result is established at author standing. [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|The remaining full-source sketch]] retains actual difference-conditioned sum cancellation and the unbounded repeated-sum branch as open links. [[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] supplies a stronger uniform necessary count, while its two-copy exchange leaves a mixed-core arithmetic gap.
